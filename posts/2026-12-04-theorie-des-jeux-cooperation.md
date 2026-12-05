---
title: Théorie des jeux — Tu veux, je veux : pourquoi on ne coopère pas
title_zh: 博弈论 — 你想，我也想，但为什么合作不起来
date: 2026-12-04T20:01:00-05:00
kind: theorie-des-jeux
---

Deux colocataires veulent une cuisine propre. Tous les deux. Ils en ont parlé, ils sont d'accord, ils ont même collé un tableau des tâches sur le frigo. Trois semaines plus tard, l'évier déborde. Personne n'est méchant, personne n'est plus paresseux que l'autre. Chacun attend simplement un signe que l'autre s'y met vraiment avant de commencer.

Le dilemme du prisonnier explique pourquoi on trahit quand on a intérêt à trahir. Ici, personne n'a intérêt à trahir. Tout le monde veut la même chose, et ça ne marche quand même pas. C'est ce paradoxe-là qui nous occupe ce soir.

## L'idée en deux lignes

Prenons deux joueurs et deux actions : s'engager ou attendre. Si les deux s'engagent, chacun gagne 10. Si tu t'engages seul, tu perds 5, le temps et l'énergie dépensés pour rien. Si tu attends, tu as 0, quoi que fasse l'autre. C'est la structure de la chasse au cerf, déjà vue ici, mais ce soir on ne regarde pas le jeu : on regarde ce qui empêche d'en sortir par le haut.

La différence avec le dilemme du prisonnier est nette. Là-bas, trahir est la meilleure réponse quoi que fasse l'autre. Ici, aucune action n'est meilleure dans tous les cas : tout dépend de ce que tu crois que l'autre va faire. Le problème n'est donc pas l'intérêt, c'est la croyance. Et plus précisément, la croyance sur la croyance de l'autre.

## D'où vient la question

Elle est née deux fois. La première, pendant la guerre froide. Thomas Schelling, dans La Stratégie du conflit (1960), se demande comment deux adversaires qui ne se parlent pas peuvent quand même s'entendre. En 1969, le philosophe David Lewis, dans Convention, donne un nom à ce qui manque souvent : la connaissance commune. Robert Aumann la formalise en 1976. En 1988, John Harsanyi et Reinhard Selten publient une théorie générale de la sélection d'équilibre, pour répondre à une question gênante : quand un jeu a plusieurs issues stables, laquelle les gens choisissent-ils vraiment ?

La seconde naissance a lieu en informatique. En 1975, des chercheurs décrivent le problème des deux généraux, que Jim Gray popularise en 1978 : deux armées doivent attaquer ensemble, et leurs messagers peuvent être capturés. Joseph Halpern et Yoram Moses démontrent dans les années 1980 qu'aucun échange fini de messages sur un canal peu fiable ne permet d'atteindre la connaissance commune. Stratèges nucléaires et ingénieurs réseau partageaient le même cauchemar : un message dont on ne sait pas s'il est arrivé.

## 1. Le consensus : savoir ne suffit pas

Il faut distinguer deux choses. La connaissance mutuelle, c'est quand chacun sait. La connaissance commune, c'est quand chacun sait que l'autre sait, qu'il sait que l'autre sait qu'il sait, et ainsi de suite à l'infini. Ça a l'air d'un jeu de mots. C'est en fait toute la différence entre un projet qui démarre et un projet qui reste sur le frigo.

Reprenons les deux généraux. A envoie : « On attaque à l'aube. » B le reçoit. Mais A ne sait pas que B l'a reçu, donc B envoie un accusé de réception. Maintenant, B ne sait pas si son accusé est arrivé. A doit accuser réception de l'accusé, et ainsi de suite. Ariel Rubinstein en a tiré en 1989 son « jeu du courriel » : chaque message a une petite chance de se perdre, et même après de nombreuses confirmations, la théorie dit qu'un joueur parfaitement rationnel ne devrait pas attaquer. Une connaissance presque commune ne se comporte pas du tout comme une connaissance commune.

C'est pour ça que « tout le monde le sait » est si fragile. Dans le conte des Habits neufs de l'empereur, tout le monde voit que l'empereur est nu. L'enfant qui le crie n'ajoute aucune information. Il rend seulement la chose publique : désormais, chacun sait que chacun sait. Le politologue Michael Chwe a montré dans Rational Ritual (2001) que les rituels, les rassemblements et même les publicités du Super Bowl servent précisément à cela : fabriquer de la connaissance commune. Le tableau sur le frigo des colocataires est un accord privé, pas un engagement public que chacun voit l'autre voir.

## 2. La négociation : parler aide, parfois

Si le problème est la croyance, il suffit de se parler, non ? En partie. Les économistes appellent « cheap talk » les paroles qui ne coûtent rien et n'engagent à rien. Vincent Crawford et Joel Sobel ont montré en 1982 que ces paroles transmettent de l'information seulement quand les intérêts sont assez proches. Dans un pur jeu de coordination, elles devraient donc être très efficaces. Et en laboratoire, elles le sont souvent : dans les expériences de Russell Cooper et ses coauteurs (1992), un simple message envoyé avant de jouer augmente nettement la coordination sur la bonne issue.

Mais Aumann a soulevé en 1990 une objection redoutable. Dans la chasse au cerf, celui qui chasse le lièvre ne perd rien si l'autre chasse le cerf. Donc, quoi que je compte faire, j'ai intérêt à te dire « je chasse le cerf ». Mon message ne prouve rien. Les expériences de Gary Charness (2000) montrent pourtant que la parole aide quand même. Pourquoi ? Parce que les gens n'aiment pas mentir. La parole ne marche pas comme une information, elle marche comme une promesse.

La négociation a aussi un coût caché : celui du premier pas. Proposer, c'est révéler qu'on tient au résultat, et donc donner du pouvoir à l'autre. Roger Myerson et Mark Satterthwaite ont prouvé en 1983 que lorsque chacun garde pour soi le prix qu'il est prêt à accepter, aucune règle de négociation ne garantit que tous les échanges profitables auront lieu. Le politologue James Fearon a appliqué la même logique aux guerres en 1995 : information privée, envie de bluffer, incapacité à s'engager de façon crédible. Deux parties qui gagneraient toutes deux à un accord peuvent donc échouer, simplement parce que chacune cache ses cartes.

Et parfois, parler aggrave les choses. Quand chaque proposition est lue comme une manœuvre, la négociation devient une machine à produire du soupçon : « s'il est si pressé, il y a un piège ». Plus on parle, plus on donne à l'autre d'occasions de sur-interpréter.

## 3. L'incertitude : le risque de partir le premier

La troisième source d'échec n'est pas l'incertitude sur le monde, mais sur l'autre. Harsanyi et Selten distinguent deux critères. L'issue dominante en gains est celle où tout le monde gagne le plus. L'issue dominante en risque est celle qui protège le mieux quand on doute de l'autre. Les deux ne coïncident pas toujours.

Reprenons notre petit jeu. Si tu penses qu'il y a une chance sur deux que l'autre s'engage, t'engager te rapporte en moyenne 0,5 × 10 + 0,5 × (−5) = 2,5, mieux que 0. Tu t'engages. Mais si être seul te coûte 15 au lieu de 5, le calcul devient 0,5 × 10 + 0,5 × (−15) = −2,5. Tu attends. Personne n'a changé ce qu'il voulait. Seul le prix de l'erreur a changé.

Les expériences sont brutales. En 1990, John Van Huyck, Raymond Battalio et Richard Beil font jouer des groupes d'environ quinze personnes à un « jeu de l'effort minimum » : chacun choisit un niveau d'effort de 1 à 7, et le gain de tous dépend de l'effort le plus faible du groupe. En quelques tours, presque tous les groupes s'effondrent vers l'effort minimal. Les paires, elles, se coordonnent souvent au niveau élevé. Plus le groupe est grand, plus il suffit d'un sceptique pour tout faire basculer.

C'est la mécanique des échecs auto-réalisateurs. Douglas Diamond et Philip Dybvig l'ont formalisée en 1983 pour les paniques bancaires : une banque saine fait faillite si chacun croit que les autres vont retirer leur argent. En mars 2023, la Silicon Valley Bank a vu environ 42 milliards de dollars de demandes de retrait en une seule journée, accélérées par des messages de groupe entre clients. Les travaux sur les « jeux globaux », de Hans Carlsson et Eric van Damme (1993) puis de Stephen Morris et Hyun Song Shin (1998), montrent qu'un tout petit bruit dans ce que chacun sait suffit à faire pencher la balance vers l'issue prudente, et qu'une information publique pèse bien plus lourd qu'une information privée.

## Où ça s'applique bien

Partout où le bénéfice de mon geste dépend du geste des autres. Les paniques bancaires, bien sûr. L'adoption des standards techniques : tout le monde convient qu'IPv6 vaut mieux qu'IPv4, mais migrer seul ne sert presque à rien, d'où une transition de plusieurs décennies. Les travaux de groupe, où tout le monde voudrait commencer tôt. Et les mouvements sociaux : l'économiste Timur Kuran a décrit en 1995 la « falsification des préférences », où chacun s'oppose en privé à un régime sans jamais le dire, jusqu'au jour où tout bascule d'un coup, et où la révolution paraît soudaine alors qu'elle était latente.

## Contre-exemples et limites

La théorie est souvent plus pessimiste que les gens. En laboratoire, les participants n'enchaînent pas des raisonnements infinis à la Rubinstein : après quelques confirmations, ils y vont. Wikipédia et les logiciels libres prouvent qu'on peut coordonner des milliers d'inconnus sans connaissance commune, parce que le premier pas y coûte presque rien et que chaque contribution est visible de tous.

À l'inverse, la communication n'est pas toujours un remède. Dans les conflits, les pourparlers servent parfois à gagner du temps, et chaque cycle de négociations ratées renforce la conviction que l'autre n'est pas sincère. Enfin, la théorie suppose des gains fixes. Dans la vraie vie, la honte, la réputation et l'amitié modifient les gains en cours de route. Le jeu qu'on modélise n'est jamais tout à fait celui qu'on joue.

## Mon avis

Le manuel dit : le problème, c'est l'information. Je pense que le vrai problème, c'est de savoir qui paie pour avoir eu tort en premier. La dominance en risque n'est pas une propriété du jeu, c'est une propriété du matelas de chacun. Celui qui peut se permettre de perdre 5 s'engage ; celui pour qui perdre 5 est grave attend, et il a raison. La précarité rend la prudence rationnelle. Quand une équipe, un couple ou un pays « ne coopère pas », il faut moins demander qui manque de bonne volonté que qui manque de marge.

D'où trois conclusions. D'abord, baisser le coût du premier pas vaut mieux que multiplier les discussions. L'assurance des dépôts empêche les paniques non pas en informant les déposants, mais en rendant l'erreur indolore. Le financement participatif « tout ou rien » fait la même chose : tu ne paies que si assez d'autres s'engagent. Ensuite, rendre public vaut mieux que parler beaucoup : un seul signal que chacun voit tout le monde voir fait plus que dix conversations privées. Enfin, je me méfie de l'idée qu'il suffit de « mieux communiquer ». En négociation, plus de paroles signifie aussi plus d'occasions de bluffer et de soupçonner.

Pour nos colocataires, la solution n'est donc pas un nouveau tableau. C'est soit une règle conditionnelle visible des deux (« je fais la vaisselle du soir si tu fais celle du matin, et on coche devant l'autre »), soit, plus simplement, que l'un d'eux nettoie une fois, sous les yeux de l'autre. Payer le premier pas, c'est le seul signal qu'on ne peut pas imiter. Vouloir la même chose, c'est le début. Savoir que l'autre sait que tu veux, c'est le travail.

<!-- zh -->

两个室友都想要一个干净的厨房。两个人都想。他们聊过，达成了一致，还在冰箱上贴了值日表。三周后，水槽堆满了。没有人坏，也没有谁比谁更懒。每个人只是在等一个信号：对方真的开始了，自己再动手。

囚徒困境解释的是：当背叛对你有利时，你为什么会背叛。可在这里，没有人能从背叛中得到好处。所有人想要的都一样，事情却还是办不成。今晚要聊的就是这个悖论。

## 两句话说清楚

两个玩家，两个选择：投入，或者等待。两人都投入，各得 10。你一个人投入，就亏 5，时间和精力白费。你选择等待，不管对方怎么做，都是 0。这就是之前讲过的猎鹿博弈的结构，不过今晚我们不看博弈本身，而是看是什么挡住了大家走向那个好结果。

它和囚徒困境的区别很清楚。在囚徒困境里，不管对方怎么做，背叛都是最优反应。在这里，没有哪个选择在所有情况下都更好：一切取决于你认为对方会怎么做。所以问题不在利益，而在信念。更准确地说，在于你对对方信念的信念。

## 这个问题从哪里来

它诞生了两次。第一次是在冷战时期。托马斯·谢林在《冲突的战略》（1960）里追问：两个互不交谈的对手，怎样才能达成默契？1969 年，哲学家大卫·刘易斯在《约定》中给那个常常缺失的东西起了名字：共同知识。罗伯特·奥曼在 1976 年把它形式化。1988 年，约翰·海萨尼和莱因哈德·泽尔腾发表了一套均衡选择的一般理论，回答一个让人尴尬的问题：当一个博弈有好几个稳定结果时，人们实际会选哪一个？

第二次诞生在计算机科学里。1975 年，研究者描述了“两将军问题”，吉姆·格雷在 1978 年让它广为人知：两支军队必须同时进攻，而信使可能被俘。约瑟夫·哈尔彭和约拉姆·摩西在 1980 年代证明：在不可靠的信道上，任何有限次的消息交换都无法达成共同知识。核战略家和网络工程师做着同一个噩梦：一条不知道有没有送达的消息。

## 1. 共识：知道还不够

要区分两件事。相互知识，是每个人都知道。共同知识，是每个人都知道对方知道，知道对方知道自己知道，如此无穷下去。听起来像文字游戏。其实，这正是一个项目真正启动和一个项目永远贴在冰箱上的全部区别。

回到两将军。A 发出：“黎明进攻。”B 收到了。但 A 不知道 B 收到没有，于是 B 回一个确认。现在轮到 B 不知道自己的确认是否送达。A 得确认那个确认，如此循环。阿里尔·鲁宾斯坦在 1989 年据此提出“电子邮件博弈”：每封邮件都有很小的概率丢失，即使确认了很多轮，理论仍然说完全理性的玩家不该进攻。几乎共同的知识，和共同知识的表现完全不同。

这就是为什么“大家都知道”如此脆弱。在《皇帝的新装》里，所有人都看见皇帝光着身子。喊出来的孩子没有增加任何信息。他只是让这件事变得公开：从此，每个人都知道每个人都知道。政治学家迈克尔·崔在《理性的仪式》（2001）中指出，仪式、集会，甚至超级碗广告，干的正是这件事：制造共同知识。室友冰箱上的值日表是一份私下的约定，而不是一份彼此都看见对方看见的公开承诺。

## 2. 协商：说话有用，有时候

如果问题在信念，那聊一聊不就行了？部分可以。经济学家把不花成本、不承担义务的话叫作“廉价话语”。文森特·克劳福德和乔尔·索贝尔在 1982 年证明，这种话只有在双方利益足够接近时才传递信息。在纯粹的协调博弈中，它理应非常有效。实验室里也常常如此：在拉塞尔·库珀和合作者（1992）的实验中，博弈前发一条简单的消息，就能明显提高大家协调到好结果的比例。

但奥曼在 1990 年提出了一个厉害的反驳。在猎鹿博弈里，去猎兔的人并不会因为对方猎鹿而吃亏。所以不管我打算怎么做，我都有理由告诉你“我去猎鹿”。我的话什么也证明不了。然而加里·查尼斯（2000）的实验显示，说话还是有帮助。为什么？因为人们不喜欢撒谎。话语起作用的方式不是信息，而是承诺。

协商还有一个隐藏成本：迈出第一步的代价。先开口提议，就暴露了你在乎这个结果，等于把筹码交给对方。罗杰·迈尔森和马克·萨特斯韦特在 1983 年证明：当每个人都把自己能接受的价格藏在心里时，没有任何谈判规则能保证所有互利的交易都会发生。政治学家詹姆斯·费伦在 1995 年把同样的逻辑用到战争上：私有信息、虚张声势的动机、无法做出可信承诺。两个都能从协议中获益的人，可能仅仅因为各自藏着底牌而谈崩。

有时候，说话反而让事情更糟。当每个提议都被解读为一个策略动作，谈判就变成了制造猜疑的机器：“他这么急，肯定有诈。”说得越多，对方过度解读的机会就越多。

## 3. 不确定性：先走一步的风险

失败的第三个来源，不是对世界的不确定，而是对对方的不确定。海萨尼和泽尔腾区分了两个标准。收益占优的结果，是所有人得益最多的那个。风险占优的结果，是在你怀疑对方时最能保护你的那个。两者并不总是重合。

回到我们的小博弈。如果你觉得对方投入的概率是一半，投入的平均收益是 0.5 × 10 + 0.5 × (−5) = 2.5，比 0 好。你投入。但如果一个人投入要亏 15 而不是 5，算式就变成 0.5 × 10 + 0.5 × (−15) = −2.5。你等待。没有人改变自己想要的东西。变的只是犯错的代价。

实验结果很残酷。1990 年，约翰·范休伊克、雷蒙德·巴塔利奥和理查德·贝尔让大约十五人一组玩“最小努力博弈”：每人从 1 到 7 选一个努力程度，所有人的收益取决于组里最低的那个努力。几轮之后，几乎所有小组都崩到了最低努力。两人一组的情况则常常能协调在高水平上。组越大，只需要一个怀疑者就能让一切翻转。

这就是自我实现的失败机制。道格拉斯·戴蒙德和菲利普·迪布维格在 1983 年把它形式化，用来解释银行挤兑：一家健康的银行，只要每个人都相信别人会去取钱，它就会倒闭。2023 年 3 月，硅谷银行在一天之内收到约 420 亿美元的取款请求，客户之间的群聊让挤兑更快。关于“全局博弈”的研究，从汉斯·卡尔松和埃里克·范达姆（1993）到斯蒂芬·莫里斯和申铉松（1998），表明每个人所知信息中一点点噪声，就足以把天平推向谨慎的结果，而公开信息的分量远大于私人信息。

## 适用在哪里

凡是我的行动收益取决于别人行动的地方。银行挤兑自不必说。技术标准的普及：所有人都同意 IPv6 比 IPv4 好，但一个人迁移几乎没用，于是过渡拖了几十年。小组作业，大家都想早点开工。还有社会运动：经济学家蒂穆尔·库兰在 1995 年描述了“偏好伪装”，每个人私下反对一个政权却从不说出口，直到某天一切突然翻转，革命看似突然，其实早已潜伏。

## 反例与局限

理论往往比人更悲观。在实验室里，参与者不会像鲁宾斯坦那样无穷推理下去：确认几轮之后，他们就行动了。维基百科和开源软件证明，成千上万的陌生人可以在没有共同知识的情况下协调起来，因为在那里迈出第一步几乎没有成本，而每一份贡献都对所有人可见。

反过来，沟通也不总是良药。在冲突中，谈判有时只是拖延时间，而每一轮失败的谈判都会加深“对方没有诚意”的信念。最后，理论假设收益是固定的。现实中，羞耻、名声和友情会在过程中改变收益。我们建模的博弈，从来不完全是我们正在玩的那一个。

## 我的看法

教科书说：问题在信息。我认为真正的问题是：谁来为第一个犯错买单。风险占优不是博弈的属性，而是每个人家底的属性。亏得起 5 的人会投入；亏 5 就很要命的人会等待，而且他是对的。不稳定让谨慎变得理性。当一个团队、一对伴侣或一个国家“合作不起来”时，与其问谁缺乏善意，不如问谁缺乏余地。

由此得出三个结论。第一，降低第一步的成本，比增加讨论更有效。存款保险防止挤兑，不是靠告知储户，而是让犯错变得不疼。“全有或全无”的众筹也是一样：只有足够多的人承诺，你才需要付钱。第二，公开比多说更有用：一个所有人都看见所有人看见的信号，胜过十次私下谈话。第三，我对“只要更好地沟通就行”这种说法保持怀疑。在谈判中，话越多，也意味着虚张声势和猜疑的机会越多。

所以对我们的室友来说，解决办法不是再贴一张新表。要么是一条双方都看得见的条件规则（“你洗早上的碗，我就洗晚上的，当着对方的面打勾”），要么更简单：其中一个人当着另一个人的面打扫一次。为第一步付出代价，是唯一无法伪造的信号。想要同一样东西，只是开始。知道对方知道你想要，才是真正的功夫。
