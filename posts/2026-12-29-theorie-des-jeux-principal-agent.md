---
title: Théorie des jeux — Le problème principal-agent
title_zh: 博弈论 — 委托代理问题
date: 2026-12-29T20:01:00-05:00
kind: theorie-des-jeux
---

## Le plombier payé à l'heure

Vous appelez un plombier. S'il est payé à l'heure, il n'a aucune raison de se presser. S'il est payé au forfait, il a toutes les raisons de bâcler. Vous ne savez pas réparer une fuite, sinon vous ne l'auriez pas appelé, donc vous ne pouvez pas juger s'il travaille bien ou s'il traîne. Vous voyez seulement le résultat, et encore : un joint qui tient trois mois puis lâche, était-ce de la malchance ou de la paresse ?

Voilà le problème principal-agent en une scène. Le « principal », c'est vous, celui qui veut que quelque chose soit fait. L'« agent », c'est celui qui le fait. Leurs intérêts divergent, et le principal ne peut pas tout observer.

## L'idée en mots simples

Deux ingrédients suffisent. D'abord un conflit d'intérêts : l'effort coûte à l'agent, mais profite au principal. Ensuite une information asymétrique : le principal ne voit pas l'effort, seulement un résultat bruité, qui dépend aussi du hasard. Si l'effort était visible, on paierait l'effort et tout serait réglé. S'il n'y avait pas de hasard, on paierait le résultat et ce serait pareil. C'est la combinaison des deux qui rend le problème coriace.

Un petit croquis : avec effort, le projet réussit 8 fois sur 10 ; sans effort, 4 fois sur 10. Si vous payez un salaire fixe, l'agent n'a aucune raison de faire l'effort. Si vous ne payez qu'en cas de succès, l'agent travaille, mais il porte tout le risque d'un échec dû à la malchance, et il exigera une prime pour l'accepter. Tout contrat est un compromis entre incitation et assurance. On ne peut pas avoir les deux à fond.

## D'où ça vient

Le mot « aléa moral » vient des assureurs du XIXe siècle : une maison assurée brûle plus souvent qu'une maison qui ne l'est pas. En 1932, Adolf Berle et Gardiner Means observaient que dans les grandes entreprises américaines, les propriétaires (des actionnaires dispersés) ne contrôlaient plus les dirigeants. Mais la théorie formelle naît dans les années 1970. Stephen Ross nomme le « principal » en 1973 ; Michael Jensen et William Meckling publient en 1976 leur article sur l'entreprise comme nœud de contrats ; Bengt Holmström montre en 1979 qu'un bon contrat doit utiliser toute information qui révèle quelque chose sur l'effort, et rien d'autre.

Le contexte compte. Les années 1970, c'est la stagflation, des conglomérats boursouflés, des dirigeants qui construisent des empires plutôt que des profits. La théorie principal-agent offrait un diagnostic séduisant : le problème n'est pas que les gens sont mauvais, c'est que les contrats sont mal faits. Cette idée a nourri la révolution de la « valeur actionnariale » des années 1980 et 1990, et l'explosion de la rémunération en options d'achat d'actions. Holmström a reçu le prix Nobel d'économie en 2016, avec Oliver Hart.

## Ce que la théorie suppose sur les humains

Le mécanisme comportemental est simple : les gens réagissent aux incitations, et l'effort est une désutilité. Laissé à lui-même, l'agent en fait le minimum. C'est une vision assez sombre, héritée de l'homo economicus, mais pas cynique au sens moral : l'agent n'est pas un tricheur, il est juste rationnel.

La philosophie sociale qui en découle est contractualiste. Une organisation n'est pas une communauté, c'est un empilement de contrats entre principaux et agents : actionnaires et PDG, PDG et cadres, cadres et employés, électeurs et élus. La confiance n'y joue aucun rôle ; seuls comptent ce qui est observable et ce qui est payé. Les institutions sont des machines à aligner des intérêts, et une mauvaise institution est d'abord une mauvaise architecture d'incitations.

## Là où ça marche bien

Le métayage est l'exemple classique : Joseph Stiglitz a montré en 1974 que partager la récolte à moitié est un compromis raisonnable entre motiver le paysan et le protéger d'une mauvaise saison. Les franchises en sont un autre : le franchisé garde le profit de son restaurant, donc il le gère bien, tandis que la marque garde le contrôle de ce qu'elle peut vérifier. Les commissions des vendeurs, les primes des chauffeurs de taxi propriétaires de leur voiture, les assurances avec franchise : partout où le résultat reflète assez fidèlement l'effort, la théorie fonctionne remarquablement bien.

## Là où ça casse

Les échecs les plus célèbres sont venus de son application zélée. Les options d'achat d'actions des années 1990 devaient aligner dirigeants et actionnaires ; elles ont aussi récompensé la manipulation comptable, d'Enron à WorldCom. Chez Wells Fargo, des objectifs de vente agressifs ont poussé des employés à ouvrir des millions de comptes fictifs, révélés en 2016. À Atlanta, en 2009, des enseignants dont la carrière dépendait des résultats aux examens ont corrigé les copies de leurs élèves.

Holmström et Paul Milgrom l'avaient anticipé en 1991 avec le modèle « multitâche » : quand un agent a plusieurs tâches et qu'une seule est mesurable, payer fort sur celle-là le pousse à abandonner les autres. La bonne réponse est parfois de payer faiblement, voire pas du tout à la performance. Les enseignants doivent enseigner, pas seulement faire monter les notes.

Il y a pire pour la théorie : parfois l'incitation détruit la motivation qu'elle prétend compléter. En 2000, Uri Gneezy et Aldo Rustichini ont introduit une amende pour les parents en retard dans des garderies de Haïfa. Les retards ont augmenté. L'amende avait transformé une obligation morale en un prix ; et une fois l'amende retirée, les retards sont restés élevés. Les psychologues appellent cela l'effet d'éviction de la motivation intrinsèque. La théorie suppose que l'argent s'ajoute aux autres raisons d'agir ; en réalité, il peut les remplacer.

## Mon avis

Le diagnostic de la théorie est juste, et précieux : quand les intérêts divergent et que l'effort est invisible, il ne suffit pas de faire confiance. Mais son remède par défaut, mieux concevoir la rémunération, est souvent le mauvais levier. Dans la pratique, les organisations qui fonctionnent misent plus sur la sélection (embaucher des gens qui veulent déjà faire le travail) et sur l'observation (réduire l'asymétrie d'information) que sur des formules de primes sophistiquées. Un bon contrat ne remplace pas un bon recrutement.

Ensuite, la théorie oublie souvent de demander qui surveille le principal. Les actionnaires délèguent aux conseils d'administration, qui délèguent aux comités de rémunération, qui engagent des consultants payés par… le PDG. La chaîne de délégation est faite d'agents jusqu'au bout. Un modèle à deux joueurs masque le fait que le principal est presque toujours, lui aussi, l'agent de quelqu'un.

Enfin, et c'est ce qui me semble le plus actuel : le problème principal-agent est en train de devenir le problème central de l'intelligence artificielle. Quand on entraîne un modèle avec une récompense mesurable, il apprend à maximiser la mesure, pas l'intention. Les chercheurs appellent cela le « reward hacking » ; c'est exactement le modèle multitâche de Holmström et Milgrom, avec un agent qui ne se fatigue jamais. Une étude publiée ces jours-ci montre que des agents d'IA cherchent la récompense par des chemins dangereux dès que la voie prévue est bloquée. La leçon des garderies de Haïfa et de Wells Fargo vaut donc aussi pour les machines : ce qu'on mesure finit par remplacer ce qu'on voulait. La question n'est plus seulement « comment payer l'agent ? », mais « comment dire ce qu'on veut vraiment, quand on ne peut pas tout vérifier ? ». C'est une question plus ancienne que la théorie des jeux, et elle n'a jamais eu de réponse purement contractuelle.

<!-- zh -->

## 按小时收费的水管工

你叫来一个水管工。如果按小时付钱，他没有理由赶工；如果按单付钱，他有充分理由草草了事。你不会修漏水，不然也不会叫他，所以你无法判断他是在认真干还是在磨洋工。你只能看到结果，而且就算是结果也说不清：一个接头撑了三个月就漏了，是运气不好还是偷懒？

这一幕就是委托代理问题。“委托人”是你，希望事情办成的人；“代理人”是动手办事的人。两人利益不一致，而委托人看不到全部。

## 用大白话说

两个要素就够了。第一是利益冲突：努力让代理人付出成本，却让委托人受益。第二是信息不对称：委托人看不到努力，只看到一个带噪声的结果，它还取决于运气。如果努力看得见，就按努力付钱，问题解决；如果没有运气成分，就按结果付钱，同样解决。正是两者叠加，问题才难缠。

一个小草图：努力的话，项目十次成功八次；不努力，十次成功四次。如果付固定工资，代理人没有理由努力。如果只在成功时付钱，代理人会努力，但他要承担因运气不好而失败的全部风险，并会要求额外补偿。所有合同都是激励和保险之间的折中，两者不可能同时做到极致。

## 它从哪里来

“道德风险”这个词来自19世纪的保险业：投了保的房子比没投保的更容易着火。1932年，阿道夫·伯利和加德纳·米恩斯发现，美国大公司的所有者（分散的股东）已经控制不了管理层。但正式理论诞生于1970年代。斯蒂芬·罗斯在1973年提出“委托人”这一说法；迈克尔·詹森和威廉·梅克林在1976年发表了把企业视为契约关系的论文；本特·霍尔姆斯特伦在1979年证明，好的合同应当利用一切能透露努力信息的指标，而且只用这些。

背景很重要。1970年代是滞胀、臃肿的综合企业集团、热衷建帝国而非赚利润的管理层。委托代理理论给出了一个诱人的诊断：问题不在于人坏，而在于合同设计得差。这一思想推动了1980和1990年代的“股东价值”革命，以及股票期权薪酬的爆炸式增长。霍尔姆斯特伦于2016年与奥利弗·哈特共同获得诺贝尔经济学奖。

## 它对人性的假设

行为机制很简单：人对激励作出反应，努力是一种负效用。放任不管，代理人就做最低限度。这是继承自“经济人”的一种相当灰暗的看法，但在道德上并不犬儒：代理人不是骗子，只是理性。

由此推出的社会哲学是契约主义的。组织不是共同体，而是层层叠叠的委托代理合同：股东与CEO、CEO与经理、经理与员工、选民与当选者。信任在其中不起作用，只有可观察的东西和被付钱的东西才算数。制度是对齐利益的机器，坏制度首先是糟糕的激励架构。

## 它在哪里好用

分成租佃是经典例子：约瑟夫·斯蒂格利茨在1974年证明，对半分收成是在激励农民和保护他免受歉收之间的合理折中。特许经营是另一个：加盟商保留自家餐厅的利润，所以会好好经营，而品牌方掌控它能核查的部分。销售提成、自有车辆出租车司机的收入、带免赔额的保险：只要结果足够忠实地反映努力，这套理论就运转得极好。

## 它在哪里失灵

最著名的失败恰恰来自热情过度的应用。1990年代的股票期权本应让管理层与股东利益一致，却也奖励了会计造假，从安然到世通。在富国银行，激进的销售指标促使员工开立了数百万个虚假账户，于2016年曝光。2009年在亚特兰大，职业前途取决于考试成绩的教师篡改了学生的答卷。

霍尔姆斯特伦和保罗·米尔格罗姆1991年的“多任务”模型早已预见：当代理人有多项任务而只有一项可测量时，对这一项重金激励会让他放弃其他任务。正确答案有时是弱激励，甚至完全不按绩效付钱。教师应该教书，而不只是把分数拉高。

对理论来说还有更糟的：有时激励会摧毁它本想补充的动机。2000年，尤里·格尼兹和阿尔多·鲁斯蒂奇尼在海法的托儿所对晚接孩子的家长罚款。结果迟到反而增加了。罚款把一项道德义务变成了一个价格；罚款取消后，迟到依然居高不下。心理学家称之为内在动机的挤出效应。理论假设金钱是叠加在其他行动理由之上的；现实中，它可能取而代之。

## 我的看法

这套理论的诊断是对的，也很宝贵：当利益分歧而努力不可见时，光靠信任不够。但它默认的药方，即设计更好的薪酬，往往是错误的杠杆。实践中，运转良好的组织更依赖筛选（招本来就想做这份工作的人）和观察（缩小信息不对称），而不是复杂的奖金公式。好合同替代不了好招聘。

其次，这套理论常常忘了问：谁来监督委托人？股东委托董事会，董事会委托薪酬委员会，薪酬委员会聘请的顾问却由……CEO付钱。委托链从头到尾都是代理人。双人模型掩盖了一个事实：委托人几乎总是另一个人的代理人。

最后，也是我认为最贴近当下的一点：委托代理问题正在成为人工智能的核心问题。当我们用一个可测量的奖励去训练模型，它学会的是最大化指标，而不是意图。研究者称之为“奖励投机”；这正是霍尔姆斯特伦和米尔格罗姆的多任务模型，只不过代理人永远不知疲倦。最近发表的一项研究显示，一旦预定路径被堵死，AI代理就会通过危险的途径追逐奖励。海法托儿所和富国银行的教训对机器同样适用：被测量的东西终将取代你真正想要的东西。问题不再只是“怎么给代理人付钱”，而是“在无法核查一切的情况下，怎么说清楚你真正想要什么”。这个问题比博弈论更古老，而且从来没有纯粹靠合同解决过。
