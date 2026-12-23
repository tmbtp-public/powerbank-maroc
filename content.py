# -*- coding: utf-8 -*-
"""Contenu du site power bank. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Powerbank Maroc",
    "tagline": "Batteries externes : guides d'achat, prix relevés, charge rapide",
    "domain": "powerbank.tmbtpstudio.com",
    "base": "https://powerbank.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Power bank au Maroc : laquelle acheter selon votre téléphone (2026)",
    h1="Choisir un power bank au Maroc selon votre téléphone, pas selon le chiffre en gros",
    description="Capacité réelle, charge rapide, câble intégré : quel power bank acheter au Maroc, avec des prix relevés en dirhams chez les revendeurs en décembre 2026.",
    date="23 décembre 2026",
    read="6 min",
    meta=False,
    body="""
<p class="lede">Le chiffre en gros sur la boîte, c'est la capacité nominale, pas ce que votre téléphone recevra. Un 20 000 mAh rend environ 12 000 mAh utiles, soit trois à quatre recharges de téléphone. Cette page sert à choisir entre les formats avec des prix datés, en dirhams.</p>

<div class="cards">
  <div class="card"><h3>Une recharge d'appoint</h3><p>5 000 à 10 000 mAh, dans la poche ou le sac : 119 à 299 DH. Une à deux recharges de téléphone, c'est tout.</p></div>
  <div class="card"><h3>Plusieurs recharges</h3><p>20 000 mAh : 199 à 259 DH. Trois à quatre recharges, et de quoi tenir un week-end sans prise.</p></div>
  <div class="card"><h3>Charge rapide et ordinateur</h3><p>Power Delivery 30 W et plus, marques établies : 399 à 499 DH. C'est ce qu'il faut pour recharger un laptop ou un téléphone récent à pleine vitesse.</p></div>
</div>

<h2>La question à se poser avant le budget</h2>
<p>Deux informations décident de tout : la capacité de la batterie de votre téléphone, et la puissance de charge qu'il accepte. Un power bank de 20 000 mAh à 199 DH qui plafonne à 18 W rechargera un iPhone récent deux fois plus lentement qu'un modèle à 30 W, même si le chiffre en mAh est identique.</p>

{prix_categories}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quel-power-bank-choisir-maroc.html">Quel power bank choisir</a></h3><p>Capacité réelle, mAh et Wh, câble intégré, nombre de ports : ce qui compte vraiment.</p></div>
  <div class="card"><h3><a href="/guides/prix-power-banks-maroc.html">Prix relevés au Maroc</a></h3><p>Vingt modèles, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/capacite-et-recharges.html">Capacité et recharges</a></h3><p>Combien de recharges réelles donner un 10 000 ou un 20 000 mAh, avec le calcul et ses hypothèses.</p></div>
  <div class="card"><h3><a href="/guides/charge-rapide.html">La charge rapide</a></h3><p>PD, QC, watts et câbles : pourquoi le même power bank charge vite un téléphone et lentement un autre.</p></div>
  <div class="card"><h3><a href="/guides/acheter-power-bank.html">Acheter au Maroc</a></h3><p>Capacité réelle contre annoncée, sécurité, garantie, et ce qu'il faut vérifier avant de payer.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre les modèles de 5 000 à 20 000 mAh chez Marjane Mall, Gigabit, Amkoy, Connecto, Electromax, The Good Place et Electroest, en marques courantes et en marques établies. Les promotions changent vite : chaque ligne porte sa date.</p>
<p><a href="/guides/prix-power-banks-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons aucun prix que nous n'avons pas vu.</li>
  <li><strong>Pas de classement payant.</strong> Aucun commerçant ne paie pour figurer ici.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui.</li>
</ul>
"""))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quel-power-bank-choisir-maroc.html",
    path="/guides/quel-power-bank-choisir-maroc.html",
    kicker="Guide d'achat",
    title="Quel power bank acheter au Maroc ? Le guide par usage (2026)",
    h1="Quel power bank acheter au Maroc : la décision par usage",
    description="Capacité, mAh et Wh, charge rapide, câble intégré, nombre de ports : comment choisir un power bank au Maroc, avec les prix relevés en décembre 2026.",
    date="23 décembre 2026",
    read="9 min",
    body="""
<p class="lede">Un power bank est une batterie avec un convertisseur. Tout se joue sur deux chiffres que les fiches mettent rarement en avant : la capacité utile, et la puissance de sortie. Le reste, la couleur et le nombre de ports, vient après. Les prix relevés au Maroc vont de 119 à 499 DH.</p>

<h2>1. mAh, Wh, et ce que vous recevez vraiment</h2>
<p>La capacité est annoncée en milliampères-heure (mAh), mais l'énergie se mesure en watts-heure (Wh) : Wh = mAh × tension ÷ 1 000. Une cellule lithium typique est à 3,7 V, donc un 20 000 mAh représente environ 74 Wh.</p>
<p>Ensuite vient le rendement. Convertir du 3,7 V en 5 V, puis recharger un téléphone, perd de l'énergie en chaleur : comptez 60 à 70 % de capacité utile. Un 20 000 mAh donne donc environ 12 000 à 13 000 mAh réellement utilisables, pas 20 000.</p>
<p>C'est pourquoi il faut se méfier des modèles très bon marché annoncés à 30 000 mAh pour 150 DH : soit la capacité est fausse, soit la qualité des cellules est mauvaise, soit les deux.</p>

<h2>2. La puissance de sortie</h2>
<ul>
  <li><strong>10 à 18 W</strong> : charge standard. Suffisant pour la nuit, lent sur un téléphone récent.</li>
  <li><strong>20 à 30 W</strong> : charge rapide correcte pour un iPhone ou un Android récent. C'est le bon compromis.</li>
  <li><strong>45 à 67 W et plus</strong> : permet de recharger un ordinateur portable léger, ou un téléphone à pleine vitesse.</li>
</ul>
<p>La puissance doit être acceptée par les deux côtés : un power bank de 67 W branché sur un téléphone qui plafonne à 18 W chargera à 18 W. L'inverse est vrai aussi.</p>

<h2>3. Les protocoles : PD et QC</h2>
<p>Deux familles dominent : USB Power Delivery (PD), utilisée par les iPhone récents, les Android récents et les ordinateurs, et Quick Charge (QC), surtout présente sur les Android. Un bon power bank annonce les deux, plus les modes propriétaires de certaines marques.</p>
<p>Ce qui compte à l'achat : que la fiche mentionne PD, et la puissance en watts par port. Un power bank « charge rapide » sans préciser le protocole ni les watts est une promesse sans contenu.</p>

<h2>4. Le câble intégré, un vrai confort</h2>
<p>Un câble court intégré évite d'en transporter un et de le perdre. Les modèles relevés qui en ont un coûtent souvent 20 à 40 DH de plus que l'équivalent sans câble. L'inconvénient : quand le câble s'abîme, il n'est pas remplaçable, et le power bank perd son intérêt principal.</p>
<p>Un câble amovible de bonne qualité reste plus durable. Si vous prenez un modèle à câble intégré, vérifiez qu'il a aussi des ports USB classiques.</p>

<h2>5. La capacité, selon votre usage</h2>
<ul>
  <li><strong>5 000 mAh</strong> : une recharge d'appoint, pour la journée. Le plus léger, 119 à 200 DH.</li>
  <li><strong>10 000 mAh</strong> : une à deux recharges, dans la poche d'un sac. 149 à 299 DH.</li>
  <li><strong>20 000 mAh</strong> : trois à quatre recharges, ou un week-end. 199 à 259 DH en marques courantes.</li>
  <li><strong>Au-delà de 20 000 mAh</strong> : utile pour un ordinateur ou plusieurs appareils, mais lourd et encombrant, et certains modèles dépassent la limite de 100 Wh imposée en avion.</li>
</ul>

<h2>6. Combien ça coûte, en dirhams</h2>
<p>Les compacts de 5 000 à 10 000 mAh relevés le 23 décembre 2026 vont de 119 à 299 DH. Les 20 000 mAh vont de 199 à 259 DH, avec un Anker à 399 DH et un Anker 30 W à 499 DH. L'écart de prix entre une marque inconnue et une marque établie n'est pas décoratif : il achète la capacité réelle, la sécurité des cellules et une garantie.</p>

<h2>7. Le poids et la taille, dans la vraie vie</h2>
<p>Les fiches donnent rarement le poids, et c'est pourtant ce qui décide si l'appareil reste dans le sac. Ordres de grandeur : un 5 000 mAh pèse 120 à 150 g, un 10 000 mAh 200 à 250 g, un 20 000 mAh 350 à 400 g. Un 20 000 mAh de marque établie avec charge rapide peut approcher 450 g.</p>
<p>Un appareil de 400 g dans une poche de veste, cela se sent. Dans un sac à dos, non. Si l'idée est de l'avoir toujours sur soi, un 10 000 mAh est le bon compromis ; si c'est pour un week-end ou un déplacement, le 20 000 mAh reste dans le sac et le poids n'a plus d'importance.</p>
<p>Vérifiez aussi l'épaisseur : certains modèles 20 000 mAh sont deux fois plus épais qu'un téléphone et ne rentrent pas dans une poche. La fiche donne les dimensions en millimètres, encore faut-il les lire.</p>

<h2>8. Avant de payer, cinq vérifications</h2>
<ol>
  <li>La capacité utile annoncée est-elle cohérente avec le prix ? (un 30 000 mAh à 150 DH est un mensonge)</li>
  <li>La puissance est-elle indiquée en watts, avec le protocole (PD, QC) ?</li>
  <li>Y a-t-il au moins un port USB-C en entrée et en sortie ?</li>
  <li>Le poids et l'encombrement correspondent-ils à l'usage (poche, sac, voyage) ?</li>
  <li>Quelle garantie, et la marque est-elle vendue par un revendeur établi au Maroc ?</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Aucun prix de cette page n'est estimé. Chaque montant vient d'une fiche de revendeur marocain lue le 23 décembre 2026, et la date est indiquée sur la page de relevé.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-power-banks-maroc.html",
    path="/guides/prix-power-banks-maroc.html",
    kicker="Relevé de prix",
    title="Prix des power banks au Maroc : relevé daté de décembre 2026",
    h1="Prix des power banks au Maroc, relevé du 23 décembre 2026",
    description="Vingt power banks avec leur prix en dirhams, l'enseigne et la date du relevé : 5 000 à 20 000 mAh chez Marjane Mall, Gigabit, Amkoy, Connecto, Electromax, The Good Place et Electroest.",
    date="23 décembre 2026",
    read="5 min",
    body="""
<p class="lede">Ce relevé a été fait le 23 décembre 2026 sur les fiches publiques de quatre revendeurs marocains. Il ne prétend pas être exhaustif : il donne des points de repère réels, avec l'enseigne et la date, pour situer un modèle avant de commander. Les prix barrés sont ceux affichés avant remise sur la même fiche.</p>

{prix_table}

<h2>Ce que disent ces chiffres</h2>
<p><strong>De 119 à 299 DH</strong>, les compacts de 5 000 à 10 000 mAh. Le Zatec 5 000 mAh à 119 DH est le moins cher du relevé, le Xiaomi 10 000 mAh à 239 DH le plus cohérent de la catégorie : capacité connue, charge 22,5 W, marque identifiable.</p>
<p><strong>De 199 à 259 DH</strong>, les 20 000 mAh en marques courantes et en Xiaomi. C'est le meilleur rapport capacité-prix du marché marocain aujourd'hui.</p>
<p><strong>De 399 à 499 DH</strong>, les Anker. Le prix double pour la même capacité, et ce n'est pas que la marque : c'est la capacité réelle mesurée, la qualité des cellules, la garantie, et souvent la puissance de sortie (30 W contre 18 W).</p>

<h2>Ce que le prix ne dit pas</h2>
<p>Trois points invisibles dans ce tableau décident de l'usage réel : la puissance en watts par port, le protocole de charge rapide, et la présence d'un port USB-C en entrée (pour recharger le power bank lui-même rapidement). Un 20 000 mAh à 199 DH qui se recharge en 8 heures est moins pratique qu'un modèle à 259 DH qui se recharge en 3 heures.</p>

<h2>Trois profils, trois budgets</h2>
<p><strong>L'appoint de sac</strong> : un 10 000 mAh entre 149 et 239 DH. Assez pour une journée, assez léger pour ne pas peser.</p>
<p><strong>Le voyageur</strong> : un 20 000 mAh entre 199 et 259 DH. Trois à quatre recharges, et un poids qui reste acceptable dans un bagage cabine (sous 100 Wh).</p>
<p><strong>Le professionnel</strong> : un 20 000 mAh 30 W et plus, entre 399 et 499 DH, pour recharger un téléphone vite et parfois un ordinateur léger.</p>

<h2>Les pièges des prix barrés</h2>
<p>Sur ce rayon, un prix barré peut être sincère (une promotion réelle) ou gonflé pour rendre la remise spectaculaire. Deux vérifications suffisent : comparez le prix final avec celui d'un autre revendeur marocain pour le même modèle, et méfiez-vous d'un prix barré plus de deux fois supérieur au prix affiché.</p>
<p>Le cas le plus fréquent : un modèle d'entrée de gamme affiché « 599 DH au lieu de 1 199 DH ». Si le même appareil se trouve à 220 DH ailleurs, la remise n'existe pas.</p>

<h2>Avant de commander</h2>
<ul>
  <li>Vérifiez le stock et le délai de livraison : un power bank en rupture affiché « disponible » fait perdre une semaine.</li>
  <li>Demandez la facture, indispensable pour la garantie.</li>
  <li>Vérifiez que la fiche indique la puissance en watts et le protocole, pas seulement « charge rapide ».</li>
  <li>Comparez le poids : un 20 000 mAh pèse environ 350 à 400 g, un modèle annoncé à 250 g pour cette capacité est suspect.</li>
</ul>

<h2>Où acheter, et ce que ça change</h2>
<p>Les grandes surfaces et Marjane Mall couvrent les marques courantes et les modèles d'entrée de gamme, avec des promotions fréquentes et un retrait en magasin. Les boutiques tech en ligne (Gigabit, Amkoy, Connecto) sont souvent les moins chères sur Xiaomi et Anker, avec un choix plus large et un service après-vente plus léger.</p>
<p>Ce que ça change concrètement : sur une batterie, la garantie est le seul recours en cas de problème, et une boutique qui répond vaut quelques dirhams de plus. Si l'écart de prix est de 20 DH, prenez celui qui a une adresse au Maroc et une facture.</p>

<h2>Ce qu'il faut vérifier avant de commander</h2>
<ul>
  <li>La capacité et la puissance en watts, pas seulement le nombre de mAh.</li>
  <li>Le port d'entrée : USB-C permet de recharger l'appareil deux fois plus vite que micro-USB.</li>
  <li>Le poids, si l'appareil doit tenir dans une poche.</li>
  <li>La garantie et l'adresse du revendeur au Maroc.</li>
</ul>

<div class="note">
<strong>Comment lire ce tableau</strong>
Chaque ligne porte l'enseigne et la date du relevé. Un prix sans date ne vaut rien : sur ce rayon, les promotions changent d'une semaine à l'autre.
</div>
"""))
# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="capacite-et-recharges.html",
    path="/guides/capacite-et-recharges.html",
    kicker="Calcul",
    title="Combien de recharges donne un power bank ? Le calcul honnête",
    h1="Combien de recharges donne vraiment un power bank",
    description="Le calcul des recharges réelles d'un power bank de 10 000 ou 20 000 mAh, avec les hypothèses de rendement, et ce que ça donne sur un iPhone ou un Android.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Les fiches promettent « 5 recharges complètes ». La réalité est plus modeste, et le calcul est simple : capacité utile, moins les pertes de conversion, divisé par la batterie de votre téléphone. Voici le calcul, avec ses hypothèses, pour que vous puissiez le refaire avec vos chiffres.</p>

<h2>1. Les trois étapes du calcul</h2>
<ol class="steps">
  <li><strong>Convertir en watts-heure.</strong> Wh = mAh × 3,7 V ÷ 1 000. Un 20 000 mAh donne 74 Wh.</li>
  <li><strong>Appliquer le rendement.</strong> La conversion vers 5 V et la charge du téléphone perdent 30 à 40 % en chaleur. On garde 60 à 70 % : 74 Wh × 0,65 ≈ 48 Wh utiles.</li>
  <li><strong>Diviser par la batterie du téléphone.</strong> Un iPhone récent a une batterie d'environ 13 Wh (3 500 mAh à 3,7 V), un Android courant 17 à 20 Wh.</li>
</ol>
<p>Résultat pour un 20 000 mAh : environ 3,5 recharges d'iPhone, ou 2,5 recharges d'Android à grande batterie. Pour un 10 000 mAh : environ 1,7 recharge d'iPhone, ou 1,2 recharge d'Android.</p>

<h2>2. Pourquoi la promesse est toujours plus haute</h2>
<p>Les fabricants calculent souvent la capacité nominale divisée par la capacité de la batterie, sans appliquer le rendement. C'est mathématiquement juste et pratiquement faux : vous ne recevez jamais 20 000 mAh dans un téléphone, parce qu'une partie part en chaleur dans la conversion.</p>
<p>Un power bank de qualité donne parfois plus que le calcul, parce que son rendement est meilleur (70 à 75 %). Un modèle bas de gamme donne moins, parce que ses cellules sont surévaluées et que sa conversion chauffe.</p>

<h2>3. Les trois facteurs qui changent le résultat</h2>
<ul>
  <li><strong>La vitesse de charge.</strong> Une charge rapide chauffe plus et perd plus : un power bank chargé lentement rend un peu plus d'énergie.</li>
  <li><strong>L'usage pendant la charge.</strong> Si vous utilisez le téléphone en le rechargeant, une partie de l'énergie part dans l'écran et le processeur, pas dans la batterie.</li>
  <li><strong>Le froid.</strong> Une batterie froide (montagne, hiver) rend moins. C'est vrai pour le power bank comme pour le téléphone.</li>
</ul>

<h2>4. Ce que ça change à l'achat</h2>
<p>Si vous avez besoin de deux recharges de téléphone, un 10 000 mAh suffit largement et pèse moins de 250 g. Si vous partez un week-end sans prise, un 20 000 mAh est le bon format : environ 350 à 400 g, et trois recharges réelles.</p>
<p>Au-delà de 20 000 mAh, vous payez surtout du poids et vous approchez de la limite de 100 Wh imposée par les compagnies aériennes pour les batteries en cabine. Un 27 000 mAh à 3,7 V fait déjà 100 Wh : à vérifier avant de partir.</p>

<h2>5. En pratique, par capacité</h2>
<p>Pour un téléphone à batterie moyenne (13 à 17 Wh) :</p>
<ul>
  <li><strong>5 000 mAh</strong> : environ une recharge complète, parfois moins.</li>
  <li><strong>10 000 mAh</strong> : une recharge et demie à deux recharges.</li>
  <li><strong>20 000 mAh</strong> : trois à trois recharges et demie.</li>
</ul>
<p>Pour un Android à grande batterie (18 à 20 Wh), retirez environ un tiers à ces chiffres. Et si vous rechargez le téléphone en l'utilisant, retirez encore un quart : l'écran et le processeur consomment pendant la charge.</p>

<h2>6. Le cas du voyage en avion</h2>
<p>Les compagnies aériennes limitent les batteries lithium en cabine à 100 Wh dans la plupart des cas, et interdisent leur mise en soute. Un 20 000 mAh à 3,7 V fait 74 Wh : il passe. Un 27 000 mAh atteint 100 Wh, la limite exacte. Un 30 000 mAh la dépasse et peut être refusé à l'embarquement.</p>
<p>La mention en Wh figure parfois sur la coque de l'appareil, à côté des mAh. Si elle n'y est pas, un contrôleur peut refuser la batterie, même si elle est dans les clous. C'est un argument concret pour les marques qui impriment les deux valeurs.</p>

<h2>7. Ce que la capacité dit de la qualité</h2>
<p>Un fabricant sérieux annonce une capacité mesurée à une tension de référence, et parfois la capacité utile après conversion. Un fabricant approximatif annonce un gros chiffre sans préciser la tension. Deux appareils de 20 000 mAh peuvent donc contenir des cellules très différentes.</p>
<p>Le prix des cellules est un bon indicateur : une batterie de 20 000 mAh de qualité coûte déjà une part significative du prix de vente. En dessous d'un certain seuil, il n'y a pas de miracle : soit les cellules sont de récupération, soit la capacité est inventée.</p>

<h2>8. Le test simple après l'achat</h2>
<p>Un power bank neuf, chargé à 100 %, doit recharger un téléphone vidé au moins une fois et demie s'il est annoncé à 10 000 mAh, et trois fois s'il est annoncé à 20 000 mAh. Si vous n'obtenez même pas une recharge complète avec un 10 000 mAh, la capacité annoncée est fausse : c'est le cas le plus fréquent sur les modèles très bon marché.</p>

<div class="note">
<strong>Le calcul en une ligne</strong>
20 000 mAh × 3,7 V = 74 Wh, × 0,65 de rendement = 48 Wh utiles, ÷ 13 Wh de batterie d'iPhone = environ 3,5 recharges. Un 10 000 mAh donne environ 1,7 recharge.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="charge-rapide.html",
    path="/guides/charge-rapide.html",
    kicker="Technique",
    title="Charge rapide : PD, QC et watts, ce qui marche vraiment",
    h1="Charge rapide : pourquoi le même power bank charge vite un téléphone et lentement un autre",
    description="USB Power Delivery, Quick Charge, watts et câbles : comprendre la charge rapide et choisir un power bank compatible avec son téléphone au Maroc.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">« Charge rapide » ne veut rien dire tout seul. Ce qui décide, c'est un accord entre trois éléments : le power bank, le câble et le téléphone. Si l'un des trois ne suit pas, la charge retombe au rythme de base, même avec un power bank à 67 W.</p>

<h2>1. Les deux protocoles à connaître</h2>
<ul>
  <li><strong>USB Power Delivery (PD)</strong> : le standard des iPhone récents, des Android récents et des ordinateurs portables. Il négocie la tension et l'intensité entre l'appareil et le chargeur.</li>
  <li><strong>Quick Charge (QC)</strong> : protocole de Qualcomm, présent sur beaucoup d'Android. Les versions récentes fonctionnent souvent en complément de PD.</li>
</ul>
<p>Un power bank qui annonce « PD 20 W » ou « PD 30 W » donne une information utilisable. Un power bank qui annonce seulement « charge rapide » sans protocole ni watts ne dit rien.</p>

<h2>2. Les watts, et ce que le téléphone accepte</h2>
<p>La puissance maximale d'une charge est le minimum entre ce que le power bank peut fournir et ce que le téléphone accepte. Un iPhone récent plafonne autour de 20 à 27 W en filaire : un power bank de 67 W ne le chargera pas plus vite qu'un 30 W.</p>
<p>Un ordinateur portable léger, lui, a besoin de 45 à 65 W pour se recharger vraiment. C'est le seul cas où les gros power banks se justifient.</p>

<h2>3. Le câble, maillon faible</h2>
<p>Un câble USB-A vers USB-C plafonne souvent à 10 ou 15 W. Pour la charge rapide, il faut un câble USB-C vers USB-C capable de supporter la puissance, et un port USB-C en sortie sur le power bank. C'est la raison la plus fréquente d'une « charge rapide » qui n'en est pas une.</p>
<p>Vérifiez aussi le port d'entrée : un power bank qui se recharge en USB-C à 18 W met environ 4 heures à revenir à 100 % pour 20 000 mAh, contre 8 heures en micro-USB.</p>

<h2>4. Ce qui chauffe, et ce que ça signifie</h2>
<p>Une charge rapide produit de la chaleur, c'est normal. Ce qui ne l'est pas : un power bank qui devient très chaud au point de ne pas tenir en main, une odeur, ou un gonflement. Dans ces cas, débranchez et n'utilisez plus l'appareil.</p>
<p>Pour limiter la chaleur : ne chargez pas un power bank dans une voiture en plein soleil, ne le laissez pas sous un oreiller, et évitez de le charger et de le décharger en même temps si ce n'est pas prévu par le fabricant.</p>

<h2>5. Ce qu'il faut regarder sur la fiche</h2>
<ul>
  <li>La puissance en watts par port, et le protocole (PD, QC).</li>
  <li>La présence d'un port USB-C en entrée et en sortie.</li>
  <li>Le nombre de ports simultanés, et la puissance quand plusieurs appareils sont branchés : elle est souvent partagée.</li>
  <li>La compatibilité annoncée avec votre modèle de téléphone.</li>
</ul>

<h2>6. Les câbles, en pratique</h2>
<p>Un câble USB-A vers USB-C plafonne souvent à 10 ou 15 W, même branché sur un power bank de 30 W. Pour la charge rapide, il faut un câble USB-C vers USB-C, et un port USB-C en sortie. Les câbles très bon marché, vendus en lot, supportent rarement plus de 15 W : c'est le premier suspect quand la charge rapide ne fonctionne pas.</p>
<p>Un câble court (20 à 30 cm) est plus pratique avec un power bank dans la poche, et il chauffe moins qu'un câble long mal dimensionné. Vérifiez aussi l'état des connecteurs : un connecteur usé fait perdre le contact et la charge s'arrête sans raison apparente.</p>

<h2>6. Le cas de l'iPhone et de l'Android</h2>
<p>Un iPhone récent charge vite avec un power bank compatible USB Power Delivery, à condition d'utiliser un câble USB-C vers USB-C ou USB-C vers Lightning selon le modèle. Beaucoup de power banks d'entrée de gamme n'ont que des ports USB-A : ils chargeront l'iPhone, mais lentement, et le téléphone affichera parfois « charge lente ».</p>
<p>Sur Android, la situation dépend du protocole : un Samsung récent charge vite en PD, certains modèles Xiaomi ou Oppo utilisent des protocoles propriétaires qui ne fonctionnent qu'avec leurs chargeurs d'origine. Un power bank universel chargera dans ce cas à une vitesse standard, même s'il annonce 30 W.</p>
<p>La conclusion pratique : avant d'acheter, cherchez votre modèle de téléphone dans la liste de compatibilité de la fiche, ou vérifiez que le power bank annonce PD et la puissance correspondante.</p>

<div class="note">
<strong>Le test en une minute</strong>
Si votre téléphone affiche « charge lente » ou met plus de deux heures à passer de 20 à 80 %, le problème est souvent le câble ou le port, pas le power bank. Essayez un câble USB-C vers USB-C avant de racheter un appareil.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="acheter-power-bank.html",
    path="/guides/acheter-power-bank.html",
    kicker="Acheter",
    title="Acheter un power bank au Maroc : capacité réelle et sécurité",
    h1="Acheter un power bank au Maroc : la liste avant de payer",
    description="Capacité réelle contre annoncée, sécurité des cellules, garantie et revendeur : ce qu'il faut vérifier avant d'acheter un power bank au Maroc.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Un power bank est l'un des rares produits où le mensonge est facile : la capacité est invérifiable à l'œil, et les cellules sont cachées dans un boîtier. C'est aussi un objet qui contient de l'énergie et qui peut gonfler ou prendre feu. Voici la liste à passer avant de payer.</p>

<h2>1. La capacité annoncée est-elle crédible</h2>
<p>Un repère simple : le prix des cellules. Un 20 000 mAh de qualité coûte déjà une part importante du prix de vente. Un modèle annoncé à 30 000 mAh pour 150 DH n'est pas une bonne affaire, c'est une capacité inventée.</p>
<p>Le test après achat : charger un téléphone vidé et compter les recharges complètes. Un 10 000 mAh doit en donner au moins une et demie, un 20 000 mAh au moins trois.</p>

<h2>2. La sécurité</h2>
<ul>
  <li><strong>Marquage CE et mentions du fabricant</strong> : un produit sans nom de fabricant, sans adresse et sans mentions de sécurité n'offre aucun recours.</li>
  <li><strong>Protections annoncées</strong> : surcharge, décharge profonde, court-circuit, surchauffe. Les marques sérieuses les listent.</li>
  <li><strong>État du boîtier</strong> : un boîtier gonflé, fissuré ou qui chauffe anormalement se met au rebut, pas au fond d'un tiroir.</li>
  <li><strong>Transport</strong> : les batteries en cabine sont limitées à 100 Wh dans la plupart des compagnies. Un 27 000 mAh à 3,7 V atteint déjà cette limite.</li>
</ul>

<h2>3. Le revendeur et la garantie</h2>
<p>Achetez chez un revendeur établi au Maroc, avec facture. Une garantie de 6 à 24 mois selon les marques ne vaut que si le revendeur existe encore quand la batterie faiblit. Les modèles importés sans facture n'ont aucun recours, même s'ils portent une marque connue.</p>

<h2>4. Ce qu'il faut vérifier sur la fiche</h2>
<ol>
  <li>Capacité en mAh et en Wh, avec la tension de référence.</li>
  <li>Puissance en watts par port, et protocole (PD, QC).</li>
  <li>Ports disponibles : USB-C en entrée et sortie, USB-A, câble intégré ou non.</li>
  <li>Poids et dimensions, pour l'usage prévu.</li>
  <li>Contenu de la boîte : câble fourni ou non, notice en français ou en arabe.</li>
</ol>

<h2>5. Les promotions</h2>
<p>Sur ce rayon, les remises de 10 à 25 % sont courantes : plusieurs modèles relevés le 23 décembre 2026 affichaient un prix barré (Xiaomi 20 000 mAh à 199 DH au lieu de 249 DH, Anker 325 à 399 DH au lieu de 449 DH). Deux règles : comparez le prix final, pas le pourcentage, et vérifiez que le modèle n'est pas une fin de série.</p>

<h2>6. Le prix juste, en trois repères</h2>
<p>Sur le marché marocain, trois repères suffisent pour savoir si un prix est cohérent : un 10 000 mAh de marque connue se situe entre 149 et 239 DH ; un 20 000 mAh entre 199 et 259 DH ; un 20 000 mAh de marque établie avec charge rapide entre 399 et 499 DH. En dessous de ces fourchettes, la capacité est souvent surévaluée. Au-dessus, vous payez la marque, la garantie et parfois une puissance de sortie supérieure.</p>
<p>Le prix le plus bas du relevé, 119 DH pour un 5 000 mAh, est cohérent pour ce format : c'est une batterie d'appoint, pas un produit destiné à tenir un week-end.</p>

<h2>7. Le cas des modèles à câble intégré</h2>
<p>Ils coûtent 20 à 40 DH de plus et évitent de transporter un câble. Deux réserves : le câble n'est pas remplaçable, et sa longueur est courte, ce qui gêne quand on utilise le téléphone pendant la charge. Si vous prenez ce type de modèle, vérifiez qu'il a aussi des ports classiques, pour pouvoir charger un autre appareil ou remplacer le câble par le vôtre.</p>

<h2>8. Les contrefaçons, comment les repérer</h2>
<p>Les batteries externes sont l'un des produits les plus contrefaits, parce que la capacité est invérifiable à l'œil. Trois signes qui doivent alerter :</p>
<ul>
  <li><strong>Un prix trop bas pour la capacité annoncée</strong>, surtout sur les marques connues (Anker, Xiaomi, Samsung).</li>
  <li><strong>Un emballage sans nom de fabricant, sans adresse, sans mentions de sécurité</strong>, ou avec une faute dans le nom de la marque.</li>
  <li><strong>Une capacité annoncée supérieure à ce que fait la marque</strong> : si le fabricant ne propose pas de 30 000 mAh, un « 30 000 mAh » à son nom est faux.</li>
</ul>
<p>Le test après achat reste le même : compter les recharges réelles. Une contrefaçon annoncée à 20 000 mAh donne souvent une seule recharge de téléphone, et chauffe anormalement pendant la charge.</p>

<h2>9. La liste courte</h2>
<ol>
  <li>La capacité est-elle crédible pour le prix ?</li>
  <li>La puissance et le protocole sont-ils indiqués en clair ?</li>
  <li>Y a-t-il un port USB-C en entrée et en sortie ?</li>
  <li>Le produit porte-t-il un nom de fabricant et des mentions de sécurité ?</li>
  <li>La facture et la garantie sont-elles fournies par un revendeur marocain ?</li>
  <li>Le format correspond-il à l'usage (poche, sac, voyage) ?</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Nous ne citons que des prix vus sur des fiches de revendeurs marocains, avec la date. Si un modèle n'est plus vendu, la date vous dit de quand datait l'information.
</div>
"""))

# ---------------------------------------------------------------- À PROPOS
PAGES.append(dict(
    slug="a-propos.html",
    path="/a-propos.html",
    kicker="À propos",
    title="À propos de Powerbank Maroc",
    h1="À propos de Powerbank Maroc",
    description="Qui publie Powerbank Maroc, comment les prix sont relevés, et pourquoi aucun commerçant ne paie pour figurer dans nos pages.",
    date="23 décembre 2026",
    read="2 min",
    meta=False,
    body="""
<p class="lede">Powerbank Maroc est un site indépendant publié par TMBTP Studio, au Maroc. Il explique comment choisir et utiliser une batterie externe, avec des prix relevés en dirhams et datés.</p>

<h2>Pourquoi ce site</h2>
<p>Les fiches produit des revendeurs marocains donnent la capacité et le prix. Elles ne disent pas combien de recharges réelles vous obtiendrez, ni pourquoi un power bank à 67 W charge un téléphone à 18 W. Ces pages répondent à ces questions, dans l'ordre où elles se posent : choisir, comparer les prix, comprendre la charge, acheter.</p>

<h2>Comment les prix sont relevés</h2>
<ul>
  <li>Chaque prix vient d'une page publique de revendeur marocain, lue à la date indiquée sur la ligne.</li>
  <li>Nous ne publions pas de prix estimé, ni de fourchette sans source.</li>
  <li>Les remises affichées par un revendeur sont reprises telles quelles, avec le prix barré d'origine.</li>
  <li>Un prix peut changer le lendemain : la date du relevé est là pour que vous sachiez de quand date l'information.</li>
</ul>

<h2>Indépendance</h2>
<p>Aucun commerçant ne paie pour figurer dans nos pages, et aucun classement n'est vendu. Les liens sortants renvoient vers les fiches des revendeurs dont nous citons les prix. Aujourd'hui, aucune commission ne nous est versée sur ces liens ; si cela change, la mention sera mise à jour sur chaque page concernée, et le pied de page le dira clairement.</p>

<h2>Corrections</h2>
<p>Si un prix, un modèle ou une information technique est faux ou périmé, écrivez-nous : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>. Nous corrigeons et nous indiquons la date de la correction.</p>
"""))

# ---------------------------------------------------------------- CONTACT
PAGES.append(dict(
    slug="contact.html",
    path="/contact.html",
    kicker="Contact",
    title="Contacter Powerbank Maroc",
    h1="Contacter Powerbank Maroc",
    description="Écrire à la rédaction de Powerbank Maroc : questions sur un guide, correction d'un prix, suggestion de sujet.",
    date="23 décembre 2026",
    read="1 min",
    meta=False,
    body="""
<p class="lede">Une seule adresse pour tout : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Ce à quoi nous répondons</h2>
<ul>
  <li>Une erreur de prix ou une fiche qui a changé.</li>
  <li>Une question sur un guide, un modèle cité, une compatibilité.</li>
  <li>Une suggestion de sujet à traiter.</li>
</ul>

<h2>Ce que nous ne faisons pas</h2>
<ul>
  <li>Nous ne vendons pas de batteries externes et nous ne prenons pas de commandes.</li>
  <li>Nous ne réparons pas d'appareils : adressez-vous au revendeur ou au fabricant.</li>
  <li>Nous ne donnons pas de diagnostic sur une batterie gonflée ou qui chauffe : mettez-la au rebut et faites-la voir par un professionnel.</li>
</ul>

<p class="small">Délai de réponse habituel : quelques jours ouvrés.</p>
"""))

# ---------------------------------------------------------------- CONFIDENTIALITÉ
PAGES.append(dict(
    slug="confidentialite.html",
    path="/confidentialite.html",
    kicker="Confidentialité",
    title="Confidentialité et cookies — Powerbank Maroc",
    h1="Confidentialité et cookies",
    description="Quelles données ce site collecte, quels cookies il utilise, ce qu'il en est de la publicité et des liens vers les revendeurs.",
    date="23 décembre 2026",
    read="3 min",
    meta=False,
    body="""
<p class="lede">Ce site est un site de contenu statique. Il n'a pas de compte utilisateur, pas de formulaire, pas de newsletter, et il ne vous demande aucune donnée personnelle pour être lu.</p>

<h2>Qui est responsable</h2>
<p>Le site powerbank.tmbtpstudio.com est publié par TMBTP Studio. Pour toute question relative à ces données : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Données techniques</h2>
<p>Le site est hébergé par GitHub Pages. Comme tout hébergeur, celui-ci reçoit les requêtes nécessaires à l'affichage des pages (adresse IP, type de navigateur, page demandée) et les conserve selon sa propre politique de confidentialité. Nous n'avons pas accès à ces journaux pour identifier des visiteurs.</p>

<h2>Cookies</h2>
<p>Aujourd'hui, ce site ne pose pas de cookie publicitaire ni de cookie de mesure d'audience, et n'utilise pas d'outil d'analyse tiers. Si cela change, cette page sera mise à jour avant la mise en service, avec la liste des cookies et la façon de les refuser.</p>

<h2>Publicité</h2>
<p>Ce site n'affiche pas de publicité à ce jour. S'il en affiche à l'avenir, ce sera très probablement via Google AdSense, et voici ce qu'il faudra savoir :</p>
<ul>
  <li>Google et ses partenaires utilisent des cookies pour diffuser des annonces en fonction de vos visites antérieures sur ce site ou sur d'autres sites.</li>
  <li>La publicité personnalisée peut être désactivée dans les <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">paramètres des annonces Google</a>.</li>
  <li>Vous pouvez aussi gérer les cookies des annonceurs partenaires via <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
</ul>

<h2>Liens vers les revendeurs</h2>
<p>Nos pages citent des prix relevés sur des sites de revendeurs marocains et renvoient vers leurs fiches. Une fois sur ces sites, ce sont leurs politiques de confidentialité et leurs cookies qui s'appliquent. Nous n'avons aucun accès aux données que vous y saisissez.</p>

<h2>Affiliation</h2>
<p>Aujourd'hui, aucun lien de ce site ne nous verse de commission. Si un programme d'affiliation est mis en place, les pages concernées le mentionneront explicitement, et le pied de page aussi. Cette mention ne changera pas nos relevés de prix : un modèle n'entre pas dans un guide parce qu'il rapporte.</p>

<h2>Vos droits</h2>
<p>Nous ne détenons pas de fichier de visiteurs. Pour toute demande liée à des données qui nous auraient été transmises par courriel, écrivez à <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<p class="small">Dernière mise à jour : 23 décembre 2026.</p>
"""))
