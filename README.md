# Lectures du jour · 每日阅读

Daily articles (Effet du jour, Nouvelles du soir, Théorie des jeux), French first, then Chinese.

- RSS feed: https://quoituparle.github.io/reading/feed.xml
- Site: https://quoituparle.github.io/reading/

## Adding an article

1. Create `posts/YYYY-MM-DD-slug.md` (lowercase ASCII slug, words joined by `-`):

   ```markdown
   ---
   title: Effet du jour — La diversification naïve
   title_zh: 每日效应 — 天真分散化
   date: 2026-12-04T07:30:00-05:00
   kind: effet
   ---

   French text. One paragraph per line, blank line between blocks.

   ## A section heading

   More French text.

   <!-- zh -->

   中文正文，同样一段一行。

   ## 小标题
   ```

   - `kind` is one of `effet`, `nouvelles`, `theorie-des-jeux`, `autre`.
   - `date` is ISO 8601 with the UTC offset, and its day must match the file name.
   - Exactly one `<!-- zh -->` line separates the French part from the Chinese part.
   - Supported markdown: `##`/`###` headings, paragraphs, `-` and `1.` lists, `> ` quotes,
     `**bold**`, `*italic*`, `` `code` ``, `[text](https://…)`, `---`. No raw HTML.
   - Don't repeat the title as a `#` heading in the body; it comes from the front matter.

2. Check it: `python3 scripts/build.py --check`
3. Commit and push to `main`. The workflow `pages.yml` rebuilds `feed.xml` (newest 30) and deploys Pages.
   If pushing to `main` is refused, push to a `claude/...` branch instead: `ingest.yml` copies the new
   files under `posts/` onto `main` and starts the Pages build.

Preview locally: `python3 scripts/build.py --out _site` and open `_site/index.html`.
