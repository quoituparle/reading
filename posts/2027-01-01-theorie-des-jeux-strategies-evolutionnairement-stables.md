---
title: Théorie des jeux — Les stratégies évolutionnairement stables
title_zh: 博弈论 — 演化稳定策略
date: 2027-01-01T20:01:00-05:00
kind: theorie-des-jeux
---

Deux chats de gouttière se retrouvent devant la même poubelle. Ils gonflent le poil, crachent, se regardent longtemps. Et presque toujours, l'un des deux finit par partir sans qu'aucun coup de griffe n'ait été donné. Pourquoi ? Un chat ne calcule rien. Il n'a lu ni Nash ni von Neumann. Pourtant, tout se passe comme si les deux bêtes avaient négocié un accord raisonnable. C'est exactement cette énigme qui a donné naissance à l'idée de stratégie évolutionnairement stable.

## L'idée en mots simples

Oubliez les joueurs rationnels. Imaginez une population où chaque individu est programmé pour une façon de se comporter, une stratégie, et où les stratégies qui rapportent plus se reproduisent plus. Une stratégie est dite évolutionnairement stable si, une fois adoptée par presque tout le monde, aucun petit groupe de mutants jouant autrement ne peut prospérer et l'envahir.

L'exemple canonique est le jeu faucon-colombe. Deux animaux se disputent une ressource de valeur V. Le faucon attaque toujours, la colombe menace puis recule. Faucon contre colombe : le faucon prend tout. Colombe contre colombe : on partage. Faucon contre faucon : on se bat, et le perdant paie une blessure de coût C. Si la blessure coûte plus cher que le butin (C plus grand que V), ni « tout faucon » ni « tout colombe » n'est stable. Dans un monde de colombes, un faucon fait fortune ; dans un monde de faucons, une colombe s'en tire mieux parce qu'elle ne se fait jamais blesser. La population se stabilise sur un mélange, avec une proportion de faucons égale à V divisé par C. Plus la bagarre est dangereuse, moins il y a de bagarreurs. Aucune morale là-dedans : seulement de l'arithmétique sur plusieurs générations.

## D'où vient l'idée

Au milieu du XXe siècle, la biologie avait un problème gênant. Les combats entre animaux d'une même espèce sont souvent ritualisés : des cerfs qui s'affrontent en poussant avec les bois plutôt qu'en s'éventrant, des serpents qui luttent sans mordre. L'explication à la mode était le « bien de l'espèce » : les animaux se retiendraient pour que l'espèce survive. Or la théorie de l'évolution, prise au sérieux, rend cette explication fragile : un individu qui triche et frappe pour de vrai devrait laisser plus de descendants que ses voisins polis.

En 1973, le biologiste britannique John Maynard Smith et le chercheur américain George Price publient dans Nature un article intitulé « The Logic of Animal Conflict ». Ils empruntent les outils de la théorie des jeux, née pour les économistes et les stratèges de la guerre froide, et en retirent la pièce centrale : la rationalité. Le « calcul » est fait par la sélection naturelle, pas par l'animal. Il y avait eu des précurseurs, notamment Ronald Fisher, qui expliquait dès 1930 pourquoi il naît à peu près autant de mâles que de femelles par un raisonnement du même type : si un sexe devient rare, avoir des enfants de ce sexe rapporte davantage, et l'équilibre se rétablit.

L'histoire de George Price ajoute une ombre au tableau. Ingénieur chimiste autodidacte en génétique, il a aussi donné une équation fondamentale de la sélection. Obsédé par l'idée que même l'altruisme pouvait s'expliquer par des mécanismes froids, il s'est converti, a donné tous ses biens aux sans-abri de Londres et est mort dans la misère en 1975. On cite souvent cette vie comme une réponse personnelle à sa propre théorie : refuser que la gentillesse ne soit qu'un calcul.

## Le mécanisme et la philosophie implicite

Le concept fait deux paris forts. Le premier : on n'a pas besoin que les agents comprennent le jeu pour que le résultat ressemble à une décision intelligente. Le succès reproductif suffit, et chez les humains, l'imitation de ce qui marche joue le même rôle. Le deuxième : ce qui dure n'est pas ce qui est optimal, c'est ce qui résiste à l'invasion. Une stratégie stable peut être collectivement médiocre ; elle a seulement le mérite de ne pas pouvoir être délogée par une déviation isolée.

Socialement, cela donne une vision sobre des normes. Une coutume n'a pas besoin d'être juste ou même comprise pour survivre ; il suffit que quiconque s'en écarte seul y perde. Le « premier arrivé, premier servi » en est un bel exemple. Maynard Smith ajoute au jeu une troisième stratégie, le « bourgeois » : faucon quand on est propriétaire, colombe quand on est intrus. Elle est stable, et elle évite presque tous les combats sans que personne ne pense à la propriété comme à un droit. La propriété apparaît alors comme une convention arbitraire qui tient parce qu'elle économise les blessures.

## Là où l'idée marche bien

Le concept fonctionne le mieux quand trois conditions sont réunies : des interactions répétées à grande échelle, des comportements assez simples pour être hérités ou copiés, et un environnement stable pendant longtemps. La biologie du comportement en regorge : les proportions de sexes, les combats ritualisés, les stratégies de reproduction alternatives chez certains poissons où des mâles « satellites » se faufilent au lieu de défendre un territoire.

Chez les humains, on retrouve la même logique dans les conventions de circulation (rouler à droite est stable au Canada, à gauche en Grande-Bretagne), dans les normes de pourboire ou dans les langues : aucun choix n'est meilleur en soi, mais une fois installé, il se défend tout seul.

## Contre-exemples et échecs

Premier échec : parfois, il n'existe aucune stratégie stable. Le biologiste Barry Sinervo et Curt Lively ont décrit en 1996 des lézards de Californie dont les mâles existent sous trois formes, repérables à la couleur de leur gorge. Les orange, agressifs, battent les bleus, gardiens fidèles. Les bleus battent les jaunes, qui se faufilent auprès des femelles. Les jaunes battent les orange, trop occupés à se battre. C'est un pierre-feuille-ciseaux vivant : les proportions tournent en cycle sur plusieurs années, sans jamais se fixer.

Deuxième échec : l'exemple du « bourgeois » a été vérifié puis remis en question. Une étude célèbre de 1978 sur le papillon tircis montrait que le résident gagne toujours les disputes de tache de soleil, comme si une convention jouait. Des travaux plus tardifs ont suggéré que les résidents gagnaient surtout parce qu'ils étaient déjà en meilleure forme ou plus motivés. La belle convention arbitraire était peut-être, en partie, une simple différence de force.

Troisième échec : la stabilité ne protège que contre des mutants isolés. Dans les tournois de Robert Axelrod, « donnant-donnant » semblait inattaquable. Mais une population de donnant-donnant peut être envahie lentement par des gentils inconditionnels, qui font exactement aussi bien tant que personne ne triche ; une fois qu'ils sont nombreux, les tricheurs prospèrent. La stabilité statique ne dit rien de cette dérive en plusieurs étapes.

## Mon avis

La grande leçon du concept est précieuse et sous-estimée : stable ne veut pas dire bon. Beaucoup de débats publics confondent « ça existe depuis toujours » avec « ça doit être efficace » ou « c'est dans la nature humaine ». La stratégie évolutionnairement stable montre au contraire qu'une pratique peut durer simplement parce qu'il coûte trop cher d'être le seul à changer. C'est un argument pour la réforme coordonnée, pas pour la résignation.

Là où je me méfie, c'est de l'usage inverse : prendre un modèle de faucons et de colombes et en tirer des conclusions sur les hommes, les femmes ou « l'agressivité naturelle ». Les humains changent de stratégie en une soirée, pas en mille générations, et ils discutent des règles du jeu elles-mêmes, ce qu'aucun lézard ne fait. Le concept éclaire les endroits où les gens imitent sans réfléchir ; il éclaire mal ceux où ils délibèrent.

Enfin, je pense que le manuel met l'accent au mauvais endroit. Il présente la stabilité comme l'aboutissement, alors que les cas les plus intéressants sont ceux où elle manque : les cycles des lézards, les modes qui reviennent, les bulles qui gonflent et éclatent. La question utile n'est pas « quel est l'équilibre ? » mais « à quelle vitesse la population y va, et qu'est-ce qui la fait tourner autour ? ». Les deux chats devant la poubelle ne nous disent pas que la nature est sage ; ils nous disent qu'elle a trouvé une façon pas trop coûteuse de ne pas se battre, et que cette façon peut changer dès que la poubelle devient plus précieuse.

<!-- zh -->

两只流浪猫在同一个垃圾桶前碰上了。它们炸毛、哈气、对视很久。几乎每次，总有一只最后走开，一爪子都没挥。为什么？猫什么都不算，它没读过纳什，也没读过冯·诺依曼。可结果却像两只猫谈好了一个合情合理的协议。正是这个谜题，催生了“演化稳定策略”这个概念。

## 用大白话讲

先忘掉理性的玩家。想象一个群体，每个个体都被设定成一种行为方式，也就是一种策略；收益越高的策略，繁殖得越多。如果一种策略被几乎所有人采用之后，没有任何一小撮玩法不同的突变者能兴旺起来并入侵，这种策略就叫演化稳定策略。

经典例子是鹰鸽博弈。两只动物争夺价值为V的资源。鹰总是进攻，鸽子先吓唬、再退让。鹰对鸽：鹰全拿。鸽对鸽：平分。鹰对鹰：开打，输家付出受伤代价C。如果受伤比战利品更贵（C大于V），“全是鹰”和“全是鸽”都不稳定。在鸽子的世界里，一只鹰能发大财；在鹰的世界里，鸽子反而过得更好，因为它从不受伤。群体最终稳定在一个混合比例上，鹰的比例等于V除以C。打架越危险，打架的就越少。这里没有任何道德，只有跨越许多代的算术。

## 这个想法从哪来

二十世纪中叶，生物学有个尴尬的问题。同一物种内部的打斗往往是仪式化的：鹿用角顶推而不是把对方开膛，蛇扭打却不咬。当时流行的解释是“为了物种的利益”：动物克制自己，好让物种存续。可如果认真对待进化论，这个解释就站不住：一个作弊、真下狠手的个体，应该比讲礼貌的邻居留下更多后代。

1973年，英国生物学家约翰·梅纳德·史密斯和美国研究者乔治·普莱斯在《自然》上发表了《动物冲突的逻辑》。他们借来为经济学家和冷战战略家发明的博弈论工具，却拿掉了其中最核心的零件：理性。“计算”由自然选择完成，而不是由动物完成。此前也有先驱，尤其是罗纳德·费希尔，他早在1930年就用同类推理解释了为什么雄性和雌性出生数量大致相等：某个性别一旦变少，生这个性别的孩子就更划算，平衡于是自动恢复。

乔治·普莱斯的经历给这幅画添了一道阴影。他是化学工程师出身、自学遗传学，还提出了一个关于选择的基本方程。他着迷于连利他主义都能用冷冰冰的机制解释这个想法，后来皈依宗教，把全部家当送给伦敦的流浪汉，1975年在贫困中去世。人们常把他这一生看作对自己理论的私人回应：不肯承认善良只是一笔计算。

## 机制与背后的社会哲学

这个概念下了两个大赌注。第一，个体不需要懂这个博弈，结果照样可以看起来像聪明的决策。繁殖成功就够了；放在人身上，模仿有效做法起的是同样的作用。第二，能留下来的不是最优的，而是抗入侵的。一个稳定策略可能对集体来说很平庸，它唯一的优点是：单个偏离者赶不走它。

放到社会上，这带来一种冷静的规范观。一个习俗不必公正，甚至不必被理解，也能存活；只要谁单独偏离谁吃亏就够了。“先到先得”就是个好例子。梅纳德·史密斯给博弈加了第三种策略“资产阶级”：当主人时做鹰，当闯入者时做鸽。它是稳定的，几乎避免了所有打斗，而且没有谁把财产当成一种权利来想。财产于是显得像一种任意的约定，它之所以站得住，是因为它省下了伤口。

## 它在哪里好用

这个概念在三个条件同时满足时最好用：大规模的重复互动，行为简单到可以遗传或模仿，环境长期稳定。行为生物学里例子很多：性别比例、仪式化打斗，还有某些鱼类的替代繁殖策略，一些“卫星”雄鱼偷偷溜进去，而不是守一块地盘。

在人类身上，同样的逻辑出现在交通惯例里（加拿大靠右行驶是稳定的，英国靠左也是），出现在小费规范和语言里：没有哪个选择本身更好，但一旦站稳，它就会自己守住自己。

## 反例与失败

第一个失败：有时根本不存在稳定策略。生物学家巴里·西内尔沃和柯特·莱弗利1996年描述了加州的一种蜥蜴，雄性有三种类型，看喉咙颜色就能分辨。橙色的好斗，打败忠心守护的蓝色；蓝色打败偷偷接近雌性的黄色；黄色又打败忙着打架的橙色。这是活生生的石头剪刀布：比例在几年里循环转动，从不固定。

第二个失败：“资产阶级”的例子先被证实，后又被质疑。1978年一项著名研究发现，斑木蝶争夺阳光斑点时，占据者总是赢，好像有某种约定在起作用。后来的研究则提出，占据者赢主要是因为它们本来状态更好或者更有动力。那个漂亮的任意约定，可能有一部分只是单纯的实力差距。

第三个失败：稳定只防得住零星的突变者。在罗伯特·阿克塞尔罗德的锦标赛里，“以牙还牙”看起来无懈可击。但一群以牙还牙者可以被无条件好人慢慢渗透，只要没人作弊，好人的表现完全一样；等好人多了，作弊者就兴旺起来。静态的稳定性对这种分几步走的漂移一无所知。

## 我的看法

这个概念最大的教训很宝贵，也被低估了：稳定不等于好。很多公共讨论把“一直都是这样”混同于“肯定有效率”或者“这是人性”。演化稳定策略恰恰说明，一种做法能延续，可能只是因为独自改变的代价太高。这是支持协同改革的论据，而不是支持认命的论据。

我警惕的是反方向的用法：拿一个鹰和鸽子的模型，去推出关于男人、女人或“天生攻击性”的结论。人一个晚上就能换策略，不用一千代；人还会争论游戏规则本身，这是蜥蜴做不到的。这个概念能照亮人们不假思索地模仿的地方，却照不清人们深思熟虑的地方。

最后，我认为教科书把重点放错了。它把稳定当作终点，可最有意思的恰恰是缺乏稳定的情况：蜥蜴的循环、卷土重来的潮流、胀大又破裂的泡沫。有用的问题不是“均衡在哪里？”，而是“群体以多快的速度走向它，又是什么让它绕着均衡打转？”。垃圾桶前的两只猫并没有告诉我们自然很有智慧；它们告诉我们的是，自然找到了一种代价不太高的不打架方式，而垃圾桶一旦变得更值钱，这种方式随时会变。
