---
title: Théorie des jeux — Les mariages stables
title_zh: 博弈论 — 稳定婚姻
date: 2026-12-05T20:01:00-05:00
kind: theorie-des-jeux
---

## L'accroche

Chaque hiver, des milliers d'étudiants en médecine au Canada classent les programmes de résidence où ils aimeraient aller, les programmes classent les candidats, et un jour de mars un ordinateur rend son verdict. Personne ne négocie, personne ne fait d'offre, personne ne répond « je vous rappelle ». Une liste de chaque côté, un résultat. L'idée derrière cette machine a été publiée en 1962 dans l'American Mathematical Monthly, une revue de mathématiques grand public, sous un titre presque comique : « College Admissions and the Stability of Marriage ».

## L'idée en mots simples

Deux groupes doivent être appariés : médecins et hôpitaux, élèves et écoles, et dans la version d'origine, des hommes et des femmes à marier. Chacun classe l'autre côté. Un appariement est dit stable s'il n'existe aucune paire bloquante, c'est-à-dire aucun couple qui, n'étant pas ensemble, se préférerait mutuellement à ce qu'on lui a attribué. Une paire bloquante, c'est une fugue en puissance : si la médecin A préfère l'hôpital X et que X la préfère à l'interne qu'on lui a donné, rien ne les empêche de s'arranger en douce.

Petit croquis. Deux médecins, A et B ; deux hôpitaux, X et Y. A et B préfèrent tous les deux X. L'hôpital X préfère B. Si l'on envoie A à X et B à Y, alors B et X se préfèrent mutuellement : c'est instable. La seule issue stable est B à X et A à Y. A est déçu, mais ne peut pas se plaindre de façon crédible : X ne voulait pas de A plus que de B.

L'algorithme de Gale et Shapley, dit d'acceptation différée, fonctionne ainsi. Un côté propose : chaque médecin postule à son premier choix. Chaque hôpital garde provisoirement le meilleur candidat reçu et rejette les autres. Les rejetés postulent à leur choix suivant, et l'on recommence jusqu'à ce que plus personne ne soit rejeté. Le mot clé est « provisoirement » : aucun oui n'est définitif avant la fin. Gale et Shapley ont montré que l'algorithme s'arrête toujours et que son résultat est toujours stable. Autrement dit, un appariement stable existe toujours.

## D'où ça vient

David Gale et Lloyd Shapley appartenaient à la génération de mathématiciens formés à Princeton après la guerre, dans le milieu où l'on inventait la théorie des jeux, en partie pour la RAND et la guerre froide. Leur article de 1962 est volontairement léger : des preuves de quelques lignes, un ton de récréation. La question ressemblait à une devinette : peut-on toujours marier tout le monde de sorte que personne n'ait envie de divorcer ?

La surprise est venue plus tard. En 1984, l'économiste Alvin Roth découvre que le système américain d'affectation des internes en médecine, créé au début des années 1950, utilisait déjà un algorithme équivalent, sans que ses concepteurs aient lu Gale et Shapley. Pourquoi l'avait-on créé ? Parce que le marché libre s'était effondré. En concurrence pour les meilleurs étudiants, les hôpitaux faisaient des offres de plus en plus tôt, jusqu'à recruter des étudiants deux ans avant leur diplôme, parfois avec des offres « explosives » à accepter sur-le-champ. Les économistes appellent cela le dénouement d'un marché. La centralisation est née de ce chaos, pas d'une théorie.

Roth a ensuite fait de cette idée une discipline, le design de marché, et a partagé en 2012 le prix d'économie de la Banque de Suède avec Shapley. Gale était mort en 2008.

## Le mécanisme comportemental

Ce qui rend la stabilité si puissante, ce n'est pas l'équité, c'est l'absence de recours. Un résultat stable est un résultat que personne ne peut renverser par ses propres moyens. Roth l'a montré grâce à une expérience naturelle au Royaume-Uni. À partir de la fin des années 1960, plusieurs régions ont créé leurs propres systèmes centralisés d'affectation des jeunes médecins. Ceux qui produisaient des résultats stables, comme à Édimbourg et à Cardiff, ont survécu. Ceux qui ne l'étaient pas, comme à Birmingham et à Newcastle, ont été abandonnés, parce que les participants concluaient des accords en dehors du système. La stabilité n'est pas une vertu morale, c'est une condition de survie.

Deuxième mécanisme : l'honnêteté stratégique. Avec l'acceptation différée, le côté qui propose n'a jamais intérêt à mentir sur ses préférences : classer sincèrement est une stratégie dominante. C'est précieux, parce qu'un système où mentir ne paie pas est un système où les gens naïfs ne sont pas punis. Mais il y a un prix, établi par Roth en 1982 : aucun mécanisme stable ne protège les deux côtés à la fois contre la manipulation. Le côté qui reçoit les propositions peut parfois gagner à raccourcir sa liste.

Troisième mécanisme, le plus politique. Il existe en général plusieurs appariements stables, et l'algorithme choisit, parmi eux, le meilleur pour le côté qui propose et le pire pour l'autre côté. Qui propose n'est donc pas un détail technique. Jusqu'à la fin des années 1990, le système américain faisait proposer les hôpitaux ; la refonte conduite par Roth et Elliott Peranson a fait proposer les étudiants. En pratique, l'écart s'est révélé faible, mais le principe demeure : l'algorithme a un camp.

## La philosophie sociale implicite

L'hypothèse de fond est libérale au sens classique : chacun connaît ses préférences, les classe de façon cohérente, et la légitimité d'un résultat vient de ce que personne ne peut l'améliorer par un accord volontaire. On ne demande pas si l'affectation est juste ; on demande si elle est inattaquable. C'est l'esprit du contrat social appliqué à une liste de classement : la paix plutôt que la vertu.

Il y a aussi une idée plus subtile : un marché n'est pas un état de nature, c'est une institution qu'on construit. Roth comparait l'économiste à un ingénieur, voire à un plombier. Le marché libre des internes, qui s'était dénoué, montre que laisser faire peut produire de la panique plutôt que de l'efficacité. Une règle bien conçue rend la liberté de choisir praticable.

## Là où ça marche

La médecine d'abord : le système américain et, au Canada, CaRMS, qui affectent les résidents avec des algorithmes de cette famille. Les écoles ensuite : New York a adopté l'acceptation différée pour l'entrée dans ses lycées publics en 2003, et Boston en 2005, après que des économistes ont montré que l'ancien système punissait les familles qui classaient sincèrement leurs choix. Les organes enfin : les échanges de reins entre paires donneur-receveur incompatibles reposent sur une idée voisine, les cycles d'échange de Shapley et Scarf, et ont rendu possibles des greffes qui n'auraient jamais eu lieu.

Le point commun : l'argent ne peut pas, ou ne doit pas, fixer le prix. On ne vend pas une place au lycée, ni un rein. Là où les prix sont interdits, l'appariement remplace l'enchère. Roth appelait ces interdits la répugnance : des échanges que la société refuse, même quand les deux parties sont d'accord.

## Contre-exemples et échecs

Les couples. Quand deux médecins en couple veulent des postes dans la même ville, la belle théorie se brise : un appariement stable peut ne pas exister du tout. Les systèmes réels ont dû être adaptés avec des méthodes qui marchent bien en pratique, mais sans garantie mathématique.

Les colocataires. S'il n'y a qu'un seul groupe au lieu de deux côtés, par exemple des étudiants à répartir en chambres doubles, il peut n'exister aucun appariement stable. Gale et Shapley le montraient déjà avec quatre personnes. La structure à deux côtés n'est pas un détail : c'est elle qui fait marcher la magie.

Le refus de jouer. Le marché américain des postes de spécialisation en gastro-entérologie a quitté le système centralisé vers 2000 ; les offres précoces et explosives sont revenues presque aussitôt, et la profession est revenue au système quelques années plus tard. Les postes d'assistants des juges fédéraux américains offrent un autre exemple : les tentatives répétées de fixer une date commune d'embauche ont échoué, parce que chaque juge avait intérêt à tricher un peu. La stabilité de l'algorithme ne garantit pas la stabilité de la participation.

Les applications de rencontre sont l'anti-Gale-Shapley : pas de classement complet, pas d'acceptation différée, des propositions illimitées et gratuites. Résultat : la congestion. Les profils les plus demandés sont submergés, les autres n'ont pas de réponse, et personne ne peut faire de promesse crédible. Limiter le nombre de « super likes » est une tentative maladroite de rendre les signaux rares, donc lisibles.

Enfin, il y a les cas où la stabilité n'est pas souhaitable. Un appariement stable reproduit fidèlement les préférences des institutions : si des écoles préfèrent les enfants de certains quartiers, le résultat stable sera ségrégué, proprement et sans recours. Plusieurs villes ont ajouté des quotas ou des priorités, en acceptant de violer la stabilité pure au nom d'un autre objectif.

## Mon avis

Le manuel présente souvent la stabilité comme une forme d'équité. Je pense que c'est une confusion utile, mais une confusion. La stabilité dit : personne ne peut se plaindre d'une façon qui compte. C'est un critère de paix sociale, pas de justice. Il est excellent quand le problème est d'empêcher un marché de s'effondrer, comme en médecine ; il devient dangereux quand il donne une aura de neutralité à des préférences qu'on n'a jamais discutées.

Ce qui me frappe le plus, c'est que le choix politique se cache dans un paramètre : qui propose. On présente l'algorithme comme neutre, alors qu'il est mathématiquement partisan. Ce n'est pas un scandale, c'est une raison de rendre ce paramètre visible. Toute institution qui utilise un appariement devrait dire en une phrase quel côté elle favorise, et pourquoi.

La leçon la plus profonde n'est d'ailleurs pas l'algorithme, c'est l'histoire du marché dénoué. Des acteurs rationnels, chacun cherchant un petit avantage en avançant d'une semaine, ont détruit un marché que tout le monde préférait sous sa forme ordonnée. On aime opposer marché et planification. L'acceptation différée montre que les meilleurs marchés sont souvent planifiés : quelqu'un a décidé quand les offres sont permises et dans quel ordre on dit oui. Ici, la liberté de choisir est un produit d'ingénierie.

<!-- zh -->

## 引子

每年冬天，加拿大成千上万的医学生给自己想去的住院医师项目排序，项目也给申请人排序，到了三月的某一天，一台电脑给出结果。没有人讨价还价，没有人发录用通知，也没有人说“我再考虑一下”。每边一张清单，出来一个结果。这台机器背后的想法，1962 年发表在面向大众的数学刊物《美国数学月刊》上，题目几乎有点滑稽：《大学录取与婚姻的稳定性》。

## 用大白话说

有两群人需要配对：医生和医院、学生和学校，在最初的版本里，是要结婚的男人和女人。每个人都给另一边排序。如果不存在“阻塞对”，这个配对就叫稳定：所谓阻塞对，就是两个没被分在一起的人，彼此都更想要对方，而不是自己分到的那个。阻塞对就是潜在的私奔：如果医生 A 更想去医院 X，而 X 也更想要 A 而不是分给它的实习生，那没有什么能阻止他们私下达成交易。

举个小例子。两位医生 A 和 B，两家医院 X 和 Y。A 和 B 都更想去 X。X 更想要 B。如果把 A 分到 X、B 分到 Y，那么 B 和 X 彼此更想要对方：不稳定。唯一稳定的结果是 B 去 X、A 去 Y。A 会失望，但没有站得住的理由抱怨：X 本来就更想要 B，而不是 A。

盖尔和沙普利的算法叫“延迟接受”，过程是这样的。由一方提出申请：每位医生先申请自己的第一志愿。每家医院暂时留下收到的最好人选，拒绝其他人。被拒的人再申请下一个志愿，如此反复，直到没有人再被拒绝。关键词是“暂时”：在结束之前，任何“好”都不是最终的。盖尔和沙普利证明了这个算法一定会停下来，而且结果一定稳定。换句话说，稳定配对总是存在。

## 它从哪里来

大卫·盖尔和劳埃德·沙普利属于战后在普林斯顿受训的那代数学家，那个圈子正在发明博弈论，其中一部分是为兰德公司和冷战服务。他们 1962 年的论文故意写得很轻松：几行字的证明，课间游戏般的语气。问题本身像个谜语：能不能总是把所有人都配成对，让谁都不想离婚？

惊喜来得更晚。1984 年，经济学家阿尔文·罗斯发现，美国 1950 年代初建立的医学实习生分配系统，早就在用一个等价的算法，而设计者根本没读过盖尔和沙普利。为什么要建这个系统？因为自由市场崩溃了。医院为了抢最好的学生，录用通知发得越来越早，最后提前两年就招人，有时还附带“爆炸式”的限时通知，要当场答复。经济学家把这叫做市场“提前瓦解”。集中化是从这种混乱里长出来的，不是从理论里。

罗斯后来把这个想法发展成一门学问，叫市场设计，并在 2012 年和沙普利一起获得了瑞典央行经济学奖。盖尔已于 2008 年去世。

## 行为机制

稳定性之所以强大，不在于公平，而在于没有翻盘的余地。稳定的结果，就是谁也没法靠自己推翻的结果。罗斯用英国的一个自然实验证明了这一点。从 1960 年代末开始，英国好几个地区各自建立了集中分配年轻医生的系统。能产生稳定结果的，比如爱丁堡和卡迪夫，都活了下来；不稳定的，比如伯明翰和纽卡斯尔，都被放弃了，因为参与者绕开系统私下成交。稳定不是道德美德，而是生存条件。

第二个机制：策略上的诚实。在延迟接受算法里，提出申请的一方永远没有动机谎报偏好：如实排序是占优策略。这很宝贵，因为在一个说谎不划算的系统里，老实人不会吃亏。但这有代价，罗斯 1982 年证明：没有任何稳定机制能同时让双方都无法操纵。接受申请的一方有时可以通过缩短自己的清单得到好处。

第三个机制，最具政治性。稳定配对通常不止一个，而算法会在其中挑出对提出申请的一方最好、对另一方最差的那一个。所以谁来提出申请，绝不是技术细节。直到 1990 年代末，美国的系统都是医院提出；罗斯和埃利奥特·佩兰森主导的改版改成了学生提出。实际差别不大，但原则不变：算法是有立场的。

## 背后的社会哲学

最底层的假设是古典意义上的自由主义：每个人都清楚自己的偏好，能前后一致地排序；一个结果的正当性，来自没有人能通过自愿交易改进它。我们不问分配是否公正，只问它是否无懈可击。这是把社会契约的精神用在一张排序表上：要和平，而不是要美德。

还有一个更微妙的想法：市场不是自然状态，而是可以建造的制度。罗斯把经济学家比作工程师，甚至水管工。实习生的自由市场提前瓦解，说明放任可能带来恐慌，而不是效率。设计得好的规则，才让“自由选择”真正可行。

## 适用的地方

首先是医学：美国的系统，以及加拿大的 CaRMS，都用这一类算法分配住院医师。其次是学校：纽约在 2003 年把延迟接受用于公立高中入学，波士顿在 2005 年跟进，此前经济学家证明旧系统会惩罚如实填报志愿的家庭。还有器官：不相容的供者与受者配对之间的肾脏交换，用的是相近的思路，即沙普利和斯卡夫的交换循环，让许多原本不可能的移植得以实现。

共同点是：价格不能、或者不应该由钱来定。高中学位不能卖，肾也不能卖。在禁止定价的地方，配对取代了拍卖。罗斯把这些禁区叫做“反感”：即使双方都愿意，社会也拒绝的交易。

## 反例与失败

夫妻。如果两位医生是一对，想在同一个城市找到职位，漂亮的理论就碎了：稳定配对可能根本不存在。现实中的系统只好改造，用实践中效果不错、但没有数学保证的方法。

室友。如果只有一群人，而不是两方，比如要把学生分进双人间，就可能不存在任何稳定配对。盖尔和沙普利当年就用四个人举过例子。两方结构不是细节，魔法正是靠它运转的。

拒绝参与。美国消化科专科培训的市场在 2000 年前后退出了集中系统；提前发放、限时作答的通知几乎立刻卷土重来，几年后这个行业又回到了系统里。美国联邦法官招聘助理是另一个例子：反复尝试统一招聘日期都失败了，因为每位法官都有动机稍微作弊。算法稳定，不等于参与稳定。

约会软件是反盖尔—沙普利的：没有完整排序，没有延迟接受，申请无限且免费。结果就是拥堵。最受欢迎的人被淹没，其他人得不到回复，谁也给不出可信的承诺。限制“超级喜欢”的次数，是想让信号变得稀缺、从而可读的一种笨办法。

最后，还有不希望稳定的情况。稳定配对会忠实地复制机构的偏好：如果有的学校偏爱某些街区的孩子，稳定的结果就会是隔离的，干净利落，无从申诉。好几个城市加入了配额或优先权，宁可违反纯粹的稳定性，去追求另一个目标。

## 我的看法

教科书常把稳定性讲成一种公平。我认为这是一种有用的混淆，但终究是混淆。稳定性说的是：没有人能以有分量的方式抱怨。这是社会和平的标准，不是正义的标准。当问题是防止市场崩溃时，比如医学，它非常好；当它给从未被讨论过的偏好披上中立的外衣时，它就变得危险。

最让我在意的是，政治选择藏在一个参数里：谁来提出申请。算法被说成是中立的，可它在数学上就是偏向一方的。这不是丑闻，而是应该把这个参数公开的理由。任何使用配对算法的机构，都应该用一句话说明自己偏向哪一方、为什么。

其实最深的教训不是算法，而是那个提前瓦解的市场的故事。一群理性的人，各自为了一点小优势把时间提前一周，最终毁掉了一个大家都更喜欢有秩序的市场。我们喜欢把市场和计划对立起来。延迟接受告诉我们，最好的市场往往是被规划出来的：有人决定了什么时候可以发录用通知，以及按什么顺序说“好”。在这里，选择的自由本身就是工程的产物。
