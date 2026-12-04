#!/usr/bin/env python3
"""Build the reading site and RSS feed from posts/*.md.

Standard library only, so it runs anywhere Python 3.9+ is installed.

Usage:
  python3 scripts/build.py --check            # validate posts, write nothing
  python3 scripts/build.py --out _site        # build index.html, posts/*.html, feed.xml

Post format (posts/YYYY-MM-DD-slug.md):

  ---
  title: Effet du jour — La diversification naïve
  title_zh: 每日效应 — 天真分散化
  date: 2026-12-04T07:30:00-05:00
  kind: effet
  ---
  French markdown...

  <!-- zh -->

  Chinese markdown...
"""
import argparse
import datetime as dt
import email.utils
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
DEFAULT_BASE_URL = "https://quoituparle.github.io/reading"
FEED_SIZE = 30
ZH_MARKER = "<!-- zh -->"
KINDS = {
    "effet": ("Effet du jour", "每日效应"),
    "nouvelles": ("Nouvelles du soir", "每日新闻"),
    "theorie-des-jeux": ("Théorie des jeux", "博弈论"),
    "autre": ("Lecture", "阅读"),
}
REQUIRED = ("title", "date", "kind")
FILENAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
CJK = r"　-〿㐀-鿿＀-￯"


class PostError(Exception):
    pass


# ---------------------------------------------------------------- markdown
def render_inline(text):
    out = html.escape(text, quote=False)
    codes = []

    def keep_code(m):
        codes.append("<code>%s</code>" % m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    out = re.sub(r"`([^`]+)`", keep_code, out)
    out = re.sub(
        r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
        lambda m: '<a href="%s">%s</a>' % (m.group(2).replace('"', "%22"), m.group(1)),
        out,
    )
    out = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![*\w])\*(\S(?:[^*]*?\S)?)\*(?![*\w])", r"<em>\1</em>", out)
    out = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], out)
    return out


def join_lines(lines):
    text = ""
    for line in lines:
        line = line.strip()
        if not text:
            text = line
        elif re.search("[%s]$" % CJK, text) and re.match("[%s]" % CJK, line):
            text += line
        else:
            text += " " + line
    return text


def render_markdown(src):
    blocks = re.split(r"\n\s*\n", src.strip())
    parts = []
    for block in blocks:
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        first = lines[0].strip()
        m = re.match(r"^(#{1,6})\s+(.*)$", first)
        if m and len(lines) == 1:
            level = len(m.group(1))
            parts.append("<h%d>%s</h%d>" % (level, render_inline(m.group(2).strip()), level))
            continue
        if re.fullmatch(r"-{3,}|\*{3,}", first) and len(lines) == 1:
            parts.append("<hr>")
            continue
        if all(re.match(r"^\s*[-*]\s+", l) for l in lines):
            items = [render_inline(re.sub(r"^\s*[-*]\s+", "", l).strip()) for l in lines]
            parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
            continue
        if all(re.match(r"^\s*\d+[.)]\s+", l) for l in lines) and len(lines) > 1:
            items = [render_inline(re.sub(r"^\s*\d+[.)]\s+", "", l).strip()) for l in lines]
            parts.append("<ol>%s</ol>" % "".join("<li>%s</li>" % i for i in items))
            continue
        if all(l.lstrip().startswith(">") for l in lines):
            inner = join_lines(re.sub(r"^\s*>\s?", "", l) for l in lines)
            parts.append("<blockquote><p>%s</p></blockquote>" % render_inline(inner))
            continue
        if m:  # heading followed by text without a blank line
            level = len(m.group(1))
            parts.append("<h%d>%s</h%d>" % (level, render_inline(m.group(2).strip()), level))
            lines = lines[1:]
        parts.append("<p>%s</p>" % render_inline(join_lines(lines)))
    return "\n".join(parts)


def plain_text(html_fragment):
    text = re.sub(r"<[^>]+>", "", html_fragment)
    return html.unescape(text).strip()


# ---------------------------------------------------------------- posts
def parse_front_matter(raw, name):
    if not raw.startswith("---\n"):
        raise PostError("%s: must start with a '---' front matter line" % name)
    end = raw.find("\n---\n", 4)
    if end < 0:
        raise PostError("%s: front matter is not closed by a '---' line" % name)
    meta = {}
    for line in raw[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise PostError("%s: bad front matter line: %r" % (name, line))
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip()] = value
    return meta, raw[end + 5:]


def load_post(path):
    name = path.name
    if not FILENAME_RE.match(name):
        raise PostError("%s: file name must look like YYYY-MM-DD-some-slug.md (lowercase ascii)" % name)
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    meta, body = parse_front_matter(raw, name)
    for key in REQUIRED:
        if not meta.get(key):
            raise PostError("%s: missing '%s' in front matter" % (name, key))
    if meta["kind"] not in KINDS:
        raise PostError("%s: kind must be one of %s" % (name, ", ".join(KINDS)))
    try:
        date = dt.datetime.fromisoformat(meta["date"])
    except ValueError:
        raise PostError("%s: date must be ISO 8601 like 2026-12-04T07:30:00-05:00" % name)
    if date.tzinfo is None:
        raise PostError("%s: date needs a UTC offset, e.g. -05:00" % name)
    if date.strftime("%Y-%m-%d") != name[:10]:
        raise PostError("%s: date %s does not match the file name" % (name, meta["date"]))
    if body.count(ZH_MARKER) != 1:
        raise PostError("%s: needs exactly one '%s' line between French and Chinese" % (name, ZH_MARKER))
    fr_md, zh_md = body.split(ZH_MARKER)
    if not fr_md.strip() or not zh_md.strip():
        raise PostError("%s: French or Chinese part is empty" % name)
    fr_html = render_markdown(fr_md)
    zh_html = render_markdown(zh_md)
    first_p = re.search(r"<p>(.*?)</p>", fr_html, re.S)
    excerpt = plain_text(first_p.group(1)) if first_p else plain_text(fr_html)
    if len(excerpt) > 300:
        excerpt = excerpt[:297].rsplit(" ", 1)[0] + "…"
    return {
        "slug": name[:-3],
        "title": meta["title"],
        "title_zh": meta.get("title_zh", ""),
        "date": date,
        "kind": meta["kind"],
        "fr": fr_html,
        "zh": zh_html,
        "excerpt": excerpt,
    }


def load_posts():
    posts, errors = [], []
    for path in sorted(POSTS_DIR.glob("*.md")):
        try:
            posts.append(load_post(path))
        except PostError as e:
            errors.append(str(e))
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts, errors


# ---------------------------------------------------------------- output
STYLE = """
:root{--bg:#fbfaf7;--fg:#222;--muted:#6b6b6b;--accent:#8a3b12;--line:#e4e0d8}
@media (prefers-color-scheme:dark){:root{--bg:#17171a;--fg:#e8e6e1;--muted:#9a978f;--accent:#e3a074;--line:#34343a}}
html,body{background:var(--bg);color:var(--fg);margin:0}
body{font-family:Georgia,"Noto Serif SC","Songti SC",serif;font-size:18px;line-height:1.75}
main{max-width:680px;margin:0 auto;padding:48px 18px 80px}
h1{font-size:1.55em;line-height:1.3;margin:0 0 .3em}
h2{font-size:1.2em;margin:1.8em 0 .4em;color:var(--accent)}
h3{font-size:1.02em;margin:1.4em 0 .3em}
p{margin:0 0 1em}
a{color:var(--accent)}
.meta{color:var(--muted);font-size:.85em;margin-bottom:1.6em}
hr{border:0;border-top:1px solid var(--line);margin:3em 0}
ul.posts{list-style:none;padding:0}
ul.posts li{margin:0 0 1.1em}
ul.posts .meta{display:block;margin:0}
"""


def page(title, body, lang="fr", base_url=""):
    return (
        "<!DOCTYPE html>\n<html lang=\"%s\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
        "<title>%s</title>"
        "<link rel=\"alternate\" type=\"application/rss+xml\" title=\"RSS\" href=\"%s/feed.xml\">"
        "<style>%s</style></head><body><main>\n%s\n</main></body></html>\n"
        % (lang, html.escape(title), base_url, STYLE, body)
    )


def kind_label(kind):
    fr, zh = KINDS[kind]
    return "%s · %s" % (fr, zh)


def post_body(p):
    date_txt = p["date"].strftime("%Y-%m-%d")
    parts = [
        '<p class="meta"><a href="../index.html">← Lectures</a></p>',
        '<article lang="fr"><h1>%s</h1><p class="meta">%s · %s</p>\n%s</article>'
        % (html.escape(p["title"]), date_txt, html.escape(KINDS[p["kind"]][0]), p["fr"]),
        "<hr>",
        '<article lang="zh-Hans"><h1>%s</h1><p class="meta">%s · %s</p>\n%s</article>'
        % (html.escape(p["title_zh"] or p["title"]), date_txt, html.escape(KINDS[p["kind"]][1]), p["zh"]),
    ]
    return "\n".join(parts)


def feed_html(p):
    zh_title = "<h1>%s</h1>" % html.escape(p["title_zh"]) if p["title_zh"] else ""
    return (
        '<div lang="fr">%s</div><hr><div lang="zh-Hans">%s%s</div>'
        % (p["fr"], zh_title, p["zh"])
    )


def cdata(text):
    return "<![CDATA[%s]]>" % text.replace("]]>", "]]]]><![CDATA[>")


def build_feed(posts, base_url):
    now = email.utils.format_datetime(dt.datetime.now(dt.timezone.utc))
    items = []
    for p in posts[:FEED_SIZE]:
        url = "%s/posts/%s.html" % (base_url, p["slug"])
        items.append(
            "<item>"
            "<title>%s</title>"
            "<link>%s</link>"
            '<guid isPermaLink="true">%s</guid>'
            "<pubDate>%s</pubDate>"
            "<category>%s</category>"
            "<description>%s</description>"
            "<content:encoded>%s</content:encoded>"
            "</item>"
            % (
                html.escape(p["title"]),
                url,
                url,
                email.utils.format_datetime(p["date"]),
                p["kind"],
                html.escape(p["excerpt"]),
                cdata(feed_html(p)),
            )
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" '
        'xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        "<title>Lectures du jour · 每日阅读</title>"
        "<link>%s/</link>"
        '<atom:link href="%s/feed.xml" rel="self" type="application/rss+xml"/>'
        "<description>Effet du jour, nouvelles du soir et théorie des jeux, en français puis en chinois.</description>"
        "<language>fr</language>"
        "<lastBuildDate>%s</lastBuildDate>"
        "\n%s\n</channel></rss>\n" % (base_url, base_url, now, "\n".join(items))
    )


def build(out, base_url):
    posts, errors = load_posts()
    if errors:
        raise SystemExit("Post errors:\n  " + "\n  ".join(errors))
    out = pathlib.Path(out)
    (out / "posts").mkdir(parents=True, exist_ok=True)
    for p in posts:
        (out / "posts" / (p["slug"] + ".html")).write_text(
            page(p["title"], post_body(p), base_url=base_url), encoding="utf-8"
        )
    rows = "\n".join(
        '<li><a href="posts/%s.html">%s</a><span class="meta">%s · %s</span></li>'
        % (p["slug"], html.escape(p["title"]), p["date"].strftime("%Y-%m-%d"), html.escape(kind_label(p["kind"])))
        for p in posts
    )
    index = (
        "<h1>Lectures du jour · 每日阅读</h1>"
        '<p class="meta">Flux RSS : <a href="feed.xml">%s/feed.xml</a></p>'
        '<ul class="posts">%s</ul>' % (base_url, rows)
    )
    (out / "index.html").write_text(page("Lectures du jour", index, base_url=base_url), encoding="utf-8")
    (out / "feed.xml").write_text(build_feed(posts, base_url), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print("Built %d posts into %s (feed: %d items)" % (len(posts), out, min(len(posts), FEED_SIZE)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="validate posts only")
    ap.add_argument("--out", default="_site")
    ap.add_argument("--base-url", default=DEFAULT_BASE_URL)
    args = ap.parse_args()
    base_url = args.base_url.rstrip("/")
    if args.check:
        posts, errors = load_posts()
        if errors:
            print("Post errors:\n  " + "\n  ".join(errors), file=sys.stderr)
            sys.exit(1)
        print("OK: %d posts" % len(posts))
        return
    build(args.out, base_url)


if __name__ == "__main__":
    main()
