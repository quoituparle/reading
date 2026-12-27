---
title: Théorie des jeux — Le paradoxe de Condorcet
title_zh: 博弈论 — 孔多塞悖论
date: 2026-12-26T20:01:00-05:00
kind: theorie-des-jeux
---

## Trois colocataires et un souper

Trois colocataires doivent choisir où souper. Alice préfère les sushis, puis le pho, puis la pizza. Bruno préfère le pho, puis la pizza, puis les sushis. Chloé préfère la pizza, puis les sushis, puis le pho. Chacun est parfaitement cohérent. On vote à la majorité, deux options à la fois. Sushis contre pho : les sushis gagnent, deux voix contre une. Pho contre pizza : le pho gagne. Pizza contre sushis : la pizza gagne. Le groupe préfère les sushis au pho, le pho à la pizza, et la pizza aux sushis. Il tourne en rond.

Conséquence pratique : celui qui choisit l'ordre des votes choisit le souper. Commencez par « sushis contre pho », faites affronter le gagnant à la pizza, et vous mangerez de la pizza. Changez l'ordre, et vous changez le menu. Personne n'a menti, personne n'a triché, et pourtant le résultat dépend entièrement de la procédure.

## L'idée en mots simples

Des individus aux préférences cohérentes peuvent produire, une fois additionnés par la règle de la majorité, une préférence collective incohérente. La transitivité, cette propriété banale qui dit que si je préfère A à B et B à C, je préfère A à C, ne survit pas toujours à l'agrégation. Il n'existe alors aucun « gagnant de Condorcet », c'est-à-dire aucune option qui bat toutes les autres en duel.

Le paradoxe n'est pas une curiosité de manuel. Il dit que l'expression « ce que veut le groupe » peut ne désigner rien du tout. Le groupe n'a pas de volonté qui préexiste au vote ; c'est la règle qui en fabrique une.

## D'où vient l'idée

Le marquis de Condorcet publie son Essai sur l'application de l'analyse à la probabilité des décisions rendues à la pluralité des voix en 1785, à Paris, quatre ans avant la Révolution. C'est un pur produit des Lumières : mathématicien, secrétaire de l'Académie des sciences, convaincu que le calcul peut éclairer la politique comme il a éclairé la mécanique. Il discute avec Jean-Charles de Borda, qui propose de classer les candidats par points, et il le critique : la méthode de Borda peut élire un candidat qu'une majorité juge inférieur à un autre.

Le paradoxe est la mauvaise nouvelle cachée dans sa bonne nouvelle. Le même livre contient son célèbre théorème du jury : si chaque votant a un peu plus d'une chance sur deux d'avoir raison, une grande assemblée a presque sûrement raison. La démocratie comme machine à vérité, donc, à condition qu'il y ait une vérité à trouver. Avec trois options, la machine peut s'enrayer. Ironie de l'histoire : Condorcet meurt en 1794 dans une prison de la Terreur, victime d'une majorité qui ne cherchait pas la vérité.

L'idée dort ensuite près d'un siècle. Charles Dodgson, mieux connu sous le nom de Lewis Carroll, la redécouvre dans les années 1870 en observant les comités de son collège d'Oxford. Puis, en 1951, Kenneth Arrow, jeune économiste lié à la RAND Corporation en pleine guerre froide, se demande s'il est possible de définir rigoureusement un « intérêt national » à partir des préférences des citoyens. Sa réponse devient un théorème.

Le théorème d'Arrow dit, en gros : dès qu'il y a au moins trois options, aucune règle de décision collective ne peut à la fois accepter toutes les préférences possibles, respecter l'unanimité, rester indifférente aux options sans rapport avec le choix en cause, et ne pas être une dictature. Le paradoxe de Condorcet n'était donc pas un défaut de la majorité : c'était un symptôme général. Arrow reçoit le prix Nobel en 1972. Gibbard et Satterthwaite ajoutent dans les années 1970 que toute règle non dictatoriale peut être manipulée par un vote stratégique.

## Le mécanisme : là où le jeu commence

Tant que tout le monde vote sincèrement, le paradoxe n'est qu'un problème d'arithmétique. La théorie des jeux entre en scène quand les gens comprennent la structure. Le président d'un comité qui fixe l'ordre du jour détient un pouvoir énorme sans jamais voter contre personne. Un élu peut proposer un amendement qu'il déteste, simplement pour rendre un projet de loi invotable : c'est l'« amendement tueur ».

Le politologue William Riker en a fait un cas célèbre : en 1956, au Congrès américain, un amendement interdisant les fonds fédéraux aux écoles ségréguées, soutenu par des progressistes sincères et par des conservateurs stratèges, a fait couler une loi de construction d'écoles qu'une majorité aurait autrement votée. Chacun a voté « logiquement », et le résultat n'était voulu par presque personne.

## La philosophie sociale cachée dedans

Riker en tire une conclusion radicale dans Liberalism against Populism, en 1982 : la « volonté générale » de Rousseau n'existe pas, puisque le résultat dépend de la procédure. La démocratie ne sert donc pas à découvrir ce que veut le peuple, mais seulement à pouvoir renvoyer les dirigeants. C'est un libéralisme minimal, méfiant envers toute institution qui prétend parler au nom de tous.

Mais le cadre d'Arrow repose sur des hypothèses précises. Les préférences sont fixées avant le vote, elles sont seulement ordinales, sans intensité, et on s'interdit de comparer le bien-être d'une personne avec celui d'une autre. C'est l'esprit positiviste de l'économie des années 1950 : on ne mesure pas ce qui n'est pas observable. Changez ces hypothèses, et une partie de l'impossibilité disparaît.

## Là où l'idée s'applique bien

Elle mord surtout dans les petits groupes qui décident sur plusieurs dimensions à la fois : comités, conseils d'administration, jurys. Plus un choix mélange de critères indépendants, plus les cycles deviennent probables. C'est aussi le cas hors politique : classer des universités en combinant plusieurs indicateurs, ou classer des modèles d'IA sur plusieurs bancs d'essai, revient à agréger des « votants » qui ne sont pas d'accord. Le modèle A bat B sur deux tests, B bat C, C bat A : aucun tableau de classement n'est alors neutre.

## Contre-exemples et limites

Premier contre-argument : dans la vraie vie, les cycles sont rares. Duncan Black a montré en 1948 que si les préférences s'alignent sur un seul axe, gauche-droite par exemple, et que chacun préfère ce qui est proche de sa position, l'électeur médian gagne et il n'y a pas de cycle. Les études empiriques sur des élections réelles trouvent presque toujours un gagnant de Condorcet. Le paradoxe est logiquement possible, mais statistiquement marginal dans les grandes élections.

Deuxième contre-argument : les règles réelles échouent souvent pour d'autres raisons que les cycles. À Burlington, au Vermont, en 2009, le vote préférentiel avec éliminations successives a écarté avant le duel final le candidat qu'une majorité préférait à chacun des autres ; la ville a abandonné ce système l'année suivante. Le problème n'était pas l'absence de gagnant de Condorcet, mais une règle incapable de le voir alors qu'il existait.

Troisième contre-argument : sortir du cadre d'Arrow est possible. Si l'on autorise les votants à noter les options plutôt qu'à les classer, ou à approuver autant d'options qu'ils veulent, certaines impossibilités tombent, au prix d'autres défauts. Et les théoriciens de la démocratie délibérative montrent qu'une discussion réelle tend à aligner les gens sur des dimensions communes, ce qui rend les cycles encore plus rares.

## Mon avis

Je trouve que la leçon habituelle, « la démocratie est mathématiquement impossible », est trop dramatique. Le paradoxe ne prouve pas que voter est absurde ; il prouve que voter ne peut pas toujours révéler un consensus qui n'existe pas. Quand un cycle apparaît, le message honnête est simplement : « nous ne sommes pas d'accord ». La règle sert alors à trancher, et trancher n'est pas découvrir.

Là où je rejoins Riker, c'est sur le pouvoir de l'ordre du jour. C'est lui le vrai acteur discret du paradoxe : celui qui décide quoi voter et dans quel ordre. Une bonne institution ne cherche pas la règle parfaite, qui n'existe pas ; elle rend ce pouvoir visible, contestable et tournant. Là où je m'éloigne de Riker, c'est sur la volonté générale : qu'elle ne soit pas toujours bien définie ne veut pas dire qu'elle n'existe jamais. Dans la plupart des grandes décisions, il y a un gagnant de Condorcet ; le travail sérieux est d'utiliser des règles qui ne l'écartent pas.

Et il y a une raison de reparler de Condorcet aujourd'hui. Quand on entraîne une IA à partir de préférences humaines, on agrège des millions de jugements qui ne s'accordent pas toujours. Arrow nous prévient que cette agrégation ne sera jamais neutre : quelqu'un choisit la procédure. Mieux vaut le savoir et le dire que croire qu'une moyenne de préférences représente « ce que veulent les humains ». Les trois colocataires, eux, ont fini par commander chacun de son côté. C'est peut-être la vraie solution d'Arrow : quand c'est possible, ne pas décider ensemble.

<!-- zh -->

## 三个室友和一顿晚饭

三个室友要决定去哪吃晚饭。阿丽丝最爱寿司，其次河粉，最后披萨。布鲁诺最爱河粉，其次披萨，最后寿司。克洛艾最爱披萨，其次寿司，最后河粉。每个人都完全自洽。大家两两投票、多数决。寿司对河粉：寿司二比一胜。河粉对披萨：河粉胜。披萨对寿司：披萨胜。于是这个群体认为寿司好过河粉，河粉好过披萨，披萨又好过寿司。它在原地打转。

实际后果是：谁决定投票顺序，谁就决定晚饭吃什么。先投“寿司对河粉”，再让胜者对披萨，最后吃的就是披萨。换个顺序，菜单就变了。没有人撒谎，没有人作弊，结果却完全取决于程序。

## 用大白话说

偏好各自自洽的个体，用多数决加总后，可能得出一个不自洽的集体偏好。传递性——如果我喜欢A胜过B、B胜过C，那我就喜欢A胜过C——这个再普通不过的性质，并不总能在加总后存活。这时就不存在“孔多塞赢家”，也就是一个在两两对决中击败所有对手的选项。

这个悖论不是教科书里的趣闻。它说的是：“群体想要什么”这句话，可能根本没有所指。群体并没有一个先于投票存在的意志；是规则制造了一个。

## 这个想法从哪里来

孔多塞侯爵于1785年在巴黎发表《论用分析方法计算多数决定的概率》，比大革命早四年。他是启蒙运动的纯正产物：数学家、法国科学院秘书，坚信计算能像照亮力学那样照亮政治。他与博尔达争论，后者主张按名次给候选人打分；孔多塞批评说，博尔达法可能选出一个被多数人认为不如另一人的候选人。

这个悖论是他好消息里藏着的坏消息。同一本书里有他著名的陪审团定理：如果每个投票者判断正确的概率略高于一半，那么一个大型议会几乎肯定是对的。民主于是成了真理机器——前提是确实有真理可找。选项一到三个，机器就可能卡住。历史的讽刺在于：孔多塞1794年死于恐怖统治的监狱，死于一个并不寻求真理的多数。

此后这个想法沉睡了近一个世纪。19世纪70年代，查尔斯·道奇森——更为人熟知的名字是刘易斯·卡罗尔——在观察牛津学院的委员会时重新发现了它。1951年，冷战正酣，与兰德公司有渊源的年轻经济学家肯尼斯·阿罗追问：能否从公民偏好出发，严格地定义一个“国家利益”？他的回答成了一条定理。

阿罗定理大意是：只要有至少三个选项，就没有任何集体决策规则能同时做到：接受所有可能的偏好、尊重全体一致、不受与当前选择无关的选项影响、并且不是独裁。所以孔多塞悖论并不是多数决的毛病，而是一个普遍症状。阿罗1972年获诺贝尔奖。20世纪70年代，吉伯德和萨特斯韦特又补上一刀：任何非独裁的规则都可以被策略性投票操纵。

## 机制：博弈从这里开始

只要大家都真诚投票，这个悖论不过是个算术问题。当人们看懂了其中结构，博弈论就登场了。决定议程顺序的委员会主席，不必投票反对任何人，就握有巨大权力。议员可以提出一个自己讨厌的修正案，只为让一项法案无法通过：这就是“毒丸修正案”。

政治学家威廉·赖克把一个案例讲成了经典：1956年美国国会，一项禁止联邦资金流向种族隔离学校的修正案，被真诚的进步派和精于算计的保守派共同支持，结果拖垮了一部原本会有多数票通过的学校建设法案。每个人都投得“合乎逻辑”，结果却几乎没人想要。

## 藏在里面的社会哲学

赖克在1982年的《自由主义对民粹主义》里得出一个激进结论：既然结果取决于程序，卢梭的“公意”就不存在。民主的用处不是发现人民想要什么，而只是让人民能把统治者赶下台。这是一种极简的自由主义，对任何自称代表全体发言的机构都心存戒备。

但阿罗的框架建立在明确的假设之上：偏好在投票前就固定了，只有排序、没有强度，而且禁止比较不同人的福利。这是20世纪50年代经济学的实证主义精神：不可观测的东西不去度量。换掉这些假设，一部分“不可能”就消失了。

## 这个想法在哪里管用

它在多维度同时决策的小群体里最有杀伤力：委员会、董事会、评审团。一个选择混合的独立标准越多，循环就越可能出现。政治之外也一样：用多个指标给大学排名，或者用多个基准测试给AI模型排名，本质上都是在汇总一群意见不合的“投票者”。模型A在两项测试上胜B，B胜C，C又胜A：这时任何排行榜都不是中立的。

## 反例与局限

第一个反驳：现实中循环很少见。邓肯·布莱克1948年证明，如果偏好沿着同一条轴排列（比如左右），且每个人都偏爱离自己立场近的选项，那么中位选民胜出，不会出现循环。对真实选举的实证研究几乎总能找到孔多塞赢家。这个悖论在逻辑上可能，在大型选举中却统计上边缘。

第二个反驳：现实中的规则失败，往往不是因为循环。2009年佛蒙特州伯灵顿，逐轮淘汰的排序复选制在决胜轮之前就淘汰了一位多数人认为胜过其他每个人的候选人；第二年该市就废除了这一制度。问题不在于没有孔多塞赢家，而在于规则明明有赢家却看不见他。

第三个反驳：跳出阿罗的框架是可能的。如果允许投票者给选项打分而不是排序，或者想赞成几个就赞成几个，某些“不可能”就会消失，代价是别的缺陷。审议民主的理论家还指出，真正的讨论往往会让人们在共同维度上对齐，从而让循环更加罕见。

## 我的看法

我认为常见的结论——“民主在数学上不可能”——太夸张了。这个悖论证明的不是投票荒谬，而是投票不能总是揭示一个本就不存在的共识。出现循环时，诚实的信息其实只是：“我们意见不一。”这时规则的作用是裁决，而裁决不等于发现。

我同意赖克的地方，在于议程的权力。它才是这个悖论里真正低调的主角：决定投什么、按什么顺序投的人。好的制度不去追求不存在的完美规则，而是让这种权力可见、可质疑、可轮换。我不同意赖克的地方，在于公意：它并不总是定义良好，不等于它从不存在。大多数重大决定里都有孔多塞赢家；认真的工作是使用不会把他淘汰掉的规则。

今天重提孔多塞还有一个理由。用人类偏好训练AI时，我们在汇总数以百万计、并不总是一致的判断。阿罗提醒我们，这种汇总永远不会是中立的：总有人选定了程序。与其相信偏好的平均值就代表“人类想要什么”，不如清楚地知道并说出这一点。至于那三个室友，最后各点各的外卖。这也许才是阿罗问题真正的解法：能不一起决定的时候，就别一起决定。
