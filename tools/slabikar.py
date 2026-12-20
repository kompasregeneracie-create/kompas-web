# -*- coding: utf-8 -*-
"""Šlabikár k záznamu večera Gabor Maté: Porozumieť ADHD (17. 12. 2026).
Texty kapitol (SK + CZ) a ich HTML. Používa ho tools/nazivo.py.
Časy sú v sekundách podľa videa so slovenským prekladom (ZYDAi5Ucniw).
Anglické video (omZgdbYBJ4c) má časy takmer rovnaké, stránka ho púšťa o 5 s skôr.
Myšlienky sú len z toho, čo Gabor na večere naozaj povedal (prepis z titulkov).
"""

# Kapitoly videa po minútach: (začiatok, SK, CZ, poznámka)
MINUTY = [
 (0, 'Úvod', 'Úvod'),
 (98, 'Prečo Gabor hovorí o ADHD práve teraz', 'Proč Gabor mluví o ADHD právě teď'),
 (219, 'Tri pohľady na správanie detí a záhradník', 'Tři pohledy na chování dětí a zahradník'),
 (315, 'Čo Gabor o genetike a traume naozaj tvrdí', 'Co Gabor o genetice a traumatu doopravdy tvrdí'),
 (365, 'Diagnóza opisuje, ale nevysvetľuje', 'Diagnóza popisuje, ale nevysvětluje'),
 (432, 'Gaborov vlastný príbeh s ADHD', 'Gaborův vlastní příběh s ADHD'),
 (593, 'Predispozícia nie je predurčenie', 'Predispozice není předurčení'),
 (873, 'Ako sa vyvíja mozog: gény a skúsenosti', 'Jak se vyvíjí mozek: geny a zkušenosti'),
 (1288, 'Vzťah ako najdôležitejšie prostredie', 'Vztah jako nejdůležitější prostředí'),
 (1440, 'Odpojenie ako spôsob, ako zvládnuť stres', 'Odpojení jako způsob, jak zvládnout stres'),
 (1548, 'Prečo diagnóz pribúda', 'Proč diagnóz přibývá'),
 (1605, 'Citlivosť: dar aj zranenie', 'Citlivost: dar i zranění'),
 (1795, 'Mozog sa dokáže meniť', 'Mozek se dokáže měnit'),
 (1980, 'Stres rodičov a naladenie na dieťa', 'Stres rodičů a naladění na dítě'),
 ('Q',),
 (2215, 'Ako dokončiť jednu vec, keď vidím päť ďalších', 'Jak dokončit jednu věc, když vidím pět dalších'),
 (2397, 'Ako posilniť sebaistotu dieťaťa', 'Jak posílit sebedůvěru dítěte'),
 (2642, 'ADHD a kreativita', 'ADHD a kreativita'),
 (2824, 'Život s partnerom s ADHD', 'Život s partnerem s ADHD'),
 (3033, 'ADHD a materstvo', 'ADHD a mateřství'),
 (3244, 'Návyky, ktoré mi škodia', 'Návyky, které mi škodí'),
 (3448, 'Strach, že sklamem druhých', 'Strach, že zklamu druhé'),
 (3650, 'ADHD a závislosti', 'ADHD a závislosti'),
 (3853, 'Ženy a muži, cesty liečby', 'Ženy a muži, cesty léčby'),
 (4073, 'Vyčerpaný nervový systém dospievajúcich', 'Vyčerpaný nervový systém dospívajících'),
 (4232, 'Ako sa ADHD prejavuje', 'Jak se ADHD projevuje', 'vypadok'),
 (4499, 'Keď sa dieťa v puberte zmení', 'Když se dítě v pubertě změní'),
 (4667, 'EMDR a hraničná porucha osobnosti', 'EMDR a hraniční porucha osobnosti'),
 (4755, 'Ako pomôcť dieťaťu rozpoznať, že mu niekto ubližuje', 'Jak pomoct dítěti rozpoznat, že mu někdo ubližuje'),
 (4877, 'Impulzívne reakcie u detí', 'Impulzivní reakce u dětí'),
 (5020, 'Kedy zvážiť lieky', 'Kdy zvážit léky'),
 (5129, 'Ako prestať brať lieky', 'Jak přestat brát léky', 'lieky'),
 (5186, 'Záver a poďakovanie', 'Závěr a poděkování'),
]
KONIEC = 5265
_starty = [m[0] for m in MINUTY if m[0] != 'Q'] + [KONIEC]
def koniec(t):
    return _starty[_starty.index(t) + 1]
def nazov(t, lang):
    for m in MINUTY:
        if m[0] == t: return m[1 if lang == 'sk' else 2]

POZ = {
 'sk': {'vypadok': 'Asi minútu tu nie je počuť tlmočenie.',
        'lieky': 'O&nbsp;liekoch sa vždy rozhodujte so svojím lekárom. Gabor tu hovorí o&nbsp;vlastnej skúsenosti.'},
 'cs': {'vypadok': 'Asi minutu tu není slyšet tlumočení.',
        'lieky': 'O&nbsp;lécích se vždy rozhodujte se svým lékařem. Gabor tu mluví o&nbsp;vlastní zkušenosti.'},
}

# Kapitoly šlabikára
KAP = [
 dict(
  klipy=[219, 365, 1440, 1605, 2642, 4232],
  sk=dict(n='Iný pohľad na ADHD',
   o='Prečo sa Gabor nepýta, čo je s&nbsp;nami zle, ale čo sa nám stalo.',
   m=['Na správanie detí sa dá pozerať ako na problém, ktorý treba opraviť, ako na chorobu, ktorú treba liečiť, alebo ako na vývin. Gabor sa pýta ako záhradník: čo rastline chýba, aby sa jej darilo?',
      'Diagnóza opíše, čo sa deje, ale nevysvetlí prečo. „Nikdy si nemýľte opis s&nbsp;vysvetlením.“',
      'Keď sa stresu nedá uniknúť ani ho zmeniť, organizmus sa odpojí, aby sa chránil. Vypínanie je spôsob, ako to zvládnuť.',
      'Citlivosť je dar aj zranenie. Citliví ľudia cítia viac bolesti a&nbsp;zároveň bývajú intuitívnejší a&nbsp;tvorivejší.',
      'Tvorivosť patrí k&nbsp;citlivosti. Keď sa človek naučí lepšie sústrediť, o&nbsp;tvorivosť neprichádza.'],
   ot='Kedy sa ja „vypínam“? Pred čím sa tým možno chránim?',
   sk_='Všimnite si tento týždeň jednu chvíľu, keď sa odpojíte. Bez súdenia si zapíšte, čo sa dialo tesne pred ňou.',
   roz='V&nbsp;čom je moja citlivosť darom a&nbsp;kedy ma bolí?'),
  cs=dict(n='Jiný pohled na ADHD',
   o='Proč se Gabor neptá, co je s&nbsp;námi špatně, ale co se nám stalo.',
   m=['Na chování dětí se dá dívat jako na problém, který je třeba opravit, jako na nemoc, kterou je třeba léčit, nebo jako na vývoj. Gabor se ptá jako zahradník: co rostlině chybí, aby se jí dařilo?',
      'Diagnóza popíše, co se děje, ale nevysvětlí proč. „Nikdy si nepleťte popis s&nbsp;vysvětlením.“',
      'Když stresu nejde uniknout ani ho změnit, organismus se odpojí, aby se chránil. Vypínání je způsob, jak to zvládnout.',
      'Citlivost je dar i zranění. Citliví lidé cítí víc bolesti a&nbsp;zároveň bývají intuitivnější a&nbsp;tvořivější.',
      'Tvořivost patří k&nbsp;citlivosti. Když se člověk naučí lépe soustředit, o&nbsp;tvořivost nepřichází.'],
   ot='Kdy se já „vypínám“? Před čím se tím možná chráním?',
   sk_='Všimněte si tento týden jedné chvíle, kdy se odpojíte. Bez odsuzování si zapište, co se dělo těsně před ní.',
   roz='V&nbsp;čem je moje citlivost darem a&nbsp;kdy mě bolí?')),
 dict(
  klipy=[315, 593, 873, 1288, 1548, 1795],
  sk=dict(n='Odkiaľ sa ADHD berie',
   o='Gény, mozog, vzťahy a&nbsp;prostredie, v&nbsp;ktorom rastieme.',
   m=['Gény môžu k&nbsp;ADHD prispievať, no podľa Gabora ho neurčujú. „Predispozícia nie je predurčenie.“',
      'So svojimi génmi nič neurobíme. S&nbsp;prostredím áno, preto mu Gabor venuje pozornosť.',
      'Mozog sa vyvíja od tehotenstva do dospelosti v&nbsp;súhre génov a&nbsp;skúseností. Najsilnejší vplyv má citový vzťah s&nbsp;blízkymi dospelými.',
      'Stres v&nbsp;tehotenstve ovplyvňuje vývin dieťaťa. Gabor zdôrazňuje, že tým nikoho neobviňuje. Chce, aby tehotné ženy dostali viac podpory.',
      'Mozog sa dokáže meniť aj neskôr. Citlivé deti reagujú citlivo aj na dobré podmienky.'],
   pozn='Toto je Gaborov pohľad. Časť odborníkov kladie na genetiku väčší dôraz.',
   ot='Čo v&nbsp;mojom prostredí mi pomáha sústrediť sa a&nbsp;čo ma rozhadzuje?',
   sk_='Všímajte si počas týždňa, kde sa cítite najpokojnejšie. Čo také tam je?',
   roz='Aké bolo prostredie, v&nbsp;ktorom sme vyrastali? Čo z&nbsp;neho chceme odovzdať ďalej a&nbsp;čo nie?'),
  cs=dict(n='Odkud se ADHD bere',
   o='Geny, mozek, vztahy a&nbsp;prostředí, ve kterém rosteme.',
   m=['Geny mohou k&nbsp;ADHD přispívat, ale podle Gabora ho neurčují. „Predispozice není předurčení.“',
      'Se svými geny nic neuděláme. S&nbsp;prostředím ano, proto mu Gabor věnuje pozornost.',
      'Mozek se vyvíjí od těhotenství do dospělosti v&nbsp;souhře genů a&nbsp;zkušeností. Nejsilnější vliv má citový vztah s&nbsp;blízkými dospělými.',
      'Stres v&nbsp;těhotenství ovlivňuje vývoj dítěte. Gabor zdůrazňuje, že tím nikoho neobviňuje. Chce, aby těhotné ženy dostaly víc podpory.',
      'Mozek se dokáže měnit i&nbsp;později. Citlivé děti reagují citlivě i&nbsp;na dobré podmínky.'],
   pozn='Toto je Gaborův pohled. Část odborníků klade na genetiku větší důraz.',
   ot='Co v&nbsp;mém prostředí mi pomáhá soustředit se a&nbsp;co mě rozhazuje?',
   sk_='Všímejte si během týdne, kde se cítíte nejklidněji. Co tam je?',
   roz='Jaké bylo prostředí, ve kterém jsme vyrůstali? Co z&nbsp;něj chceme předat dál a&nbsp;co ne?')),
 dict(
  klipy=[1980, 2397, 4073, 4499, 4755, 4877],
  sk=dict(n='Deti a rodičia',
   o='Ako dieťaťu pomôcť cez vzťah, nie cez tlak.',
   m=['Rodičia svoje deti ľúbia a&nbsp;robia, čo môžu. Keď sú však sami vystresovaní, ťažšie sa na dieťa naladia. Gabor tým rodičov neobviňuje, chce im dať nástroj.',
      'Pochvaly typu „si úžasný“ nefungujú. Pomáha tešiť sa z&nbsp;dieťaťa, tráviť s&nbsp;ním čas a&nbsp;naozaj počúvať, čo cíti.',
      'Čím viac sa dieťa cíti spojené s&nbsp;rodičom a&nbsp;v&nbsp;bezpečí, tým menej ho zraní, čo o&nbsp;ňom hovorí okolie.',
      'Jediná skutočná moc rodiča je, že sa s&nbsp;ním dieťa chce spájať. Bez vzťahu nemá rada kam dopadnúť.',
      'Brzdiť impulzy sa dieťa nenaučí z&nbsp;rád. Táto schopnosť rastie v&nbsp;bezpečnom a&nbsp;pokojnom prostredí, začína sa pri pokoji rodiča.'],
   ot='Kedy moje dieťa naposledy cítilo, že sa z&nbsp;neho naozaj teším?',
   sk_='Doprajte si tento týždeň s&nbsp;dieťaťom aspoň jednu chvíľu bez rád a&nbsp;opráv. Len spolu.',
   roz='Čo nás ako rodičov najviac stresuje a&nbsp;kto by nám mohol pomôcť?'),
  cs=dict(n='Děti a rodiče',
   o='Jak dítěti pomoct přes vztah, ne přes tlak.',
   m=['Rodiče své děti milují a&nbsp;dělají, co můžou. Když jsou ale sami ve stresu, hůř se na dítě naladí. Gabor tím rodiče neobviňuje, chce jim dát nástroj.',
      'Pochvaly typu „jsi úžasný“ nefungují. Pomáhá mít z&nbsp;dítěte radost, trávit s&nbsp;ním čas a&nbsp;opravdu poslouchat, co cítí.',
      'Čím víc se dítě cítí spojené s&nbsp;rodičem a&nbsp;v&nbsp;bezpečí, tím méně ho zraní, co o&nbsp;něm říká okolí.',
      'Jediná skutečná moc rodiče je, že se s&nbsp;ním dítě chce spojovat. Bez vztahu nemá rada kam dopadnout.',
      'Brzdit impulzy se dítě nenaučí z&nbsp;rad. Tahle schopnost roste v&nbsp;bezpečném a&nbsp;klidném prostředí, začíná se u&nbsp;klidu rodiče.'],
   ot='Kdy moje dítě naposledy cítilo, že z&nbsp;něj mám opravdovou radost?',
   sk_='Dopřejte si tento týden s&nbsp;dítětem aspoň jednu chvíli bez rad a&nbsp;oprav. Jen spolu.',
   roz='Co nás jako rodiče nejvíc stresuje a&nbsp;kdo by nám mohl pomoct?')),
 dict(
  klipy=[432, 2215, 3244, 3448, 3650],
  sk=dict(n='Ja sám so sebou',
   o='Pre dospelých s&nbsp;ADHD: ako byť sám sebe dobrým rodičom.',
   m=['Diagnóza pomohla Gaborovi porozumieť vlastnej mysli. Až potom dokázal napísať svoju prvú knihu.',
      'Dospelý sa učí byť sám sebe rodičom. Namiesto otázky, ako dokončiť úlohu, sa Gabor pýta na celý život: spánok, obrazovky, prírodu, jedlo, pohyb, stres a&nbsp;to, s&nbsp;kým o&nbsp;ňom hovoríte.',
      'Pri návyku, ktorý škodí, sa najprv opýtajte, čo vám dáva. Až potom sa dá hľadať iná cesta k&nbsp;tej istej potrebe. So súcitom, bez súdenia.',
      'Strach, že sklamem druhých, je viera z&nbsp;detstva, keď prijatie záviselo od toho, či sme ostatných uspokojili. Dospelý si môže vybrať, či chce žiť vo vlastnej koži, alebo v&nbsp;hlavách iných.',
      'Závislosti často súvisia s&nbsp;hľadaním dopamínu, teda pocitu, že som živý a&nbsp;sústredený.'],
   ot='Čo mi dáva návyk, ktorý by som rád zmenil?',
   sk_='Vyberte si na týždeň jednu vec: spánok, obrazovku, prírodu alebo pohyb. Urobte pre ňu jeden malý krok.',
   roz='Kedy som sa ako dieťa cítil prijatý len preto, že som bol?'),
  cs=dict(n='Já sám se sebou',
   o='Pro dospělé s&nbsp;ADHD: jak být sám sobě dobrým rodičem.',
   m=['Diagnóza pomohla Gaborovi porozumět vlastní mysli. Až potom dokázal napsat svou první knihu.',
      'Dospělý se učí být sám sobě rodičem. Místo otázky, jak dokončit úkol, se Gabor ptá na celý život: spánek, obrazovky, přírodu, jídlo, pohyb, stres a&nbsp;to, s&nbsp;kým o&nbsp;něm mluvíte.',
      'U&nbsp;návyku, který škodí, se nejdřív zeptejte, co vám dává. Až potom se dá hledat jiná cesta ke stejné potřebě. Se soucitem, bez odsuzování.',
      'Strach, že zklamu druhé, je víra z&nbsp;dětství, kdy přijetí záviselo na tom, jestli jsme ostatní uspokojili. Dospělý si může vybrat, jestli chce žít ve vlastní kůži, nebo v&nbsp;hlavách druhých.',
      'Závislosti často souvisí s&nbsp;hledáním dopaminu, tedy pocitu, že jsem živý a&nbsp;soustředěný.'],
   ot='Co mi dává návyk, který bych rád změnil?',
   sk_='Vyberte si na týden jednu věc: spánek, obrazovku, přírodu nebo pohyb. Udělejte pro ni jeden malý krok.',
   roz='Kdy jsem se jako dítě cítil přijatý jen proto, že jsem byl?')),
 dict(
  klipy=[2824, 3033, 3853],
  sk=dict(n='Vzťahy a podpora',
   o='Partneri, matky a&nbsp;to, prečo na to nemáme byť sami.',
   m=['Vo vzťahu s&nbsp;človekom s&nbsp;ADHD sa partner často stane jeho rodičom. Vzťahu to škodí a&nbsp;partner pri tom vyhorí. Zodpovednosť za vlastné uzdravenie nesie ten, kto ADHD má.',
      'Matky dnes často zostávajú samy, nevyspaté a&nbsp;bez podpory. Ľudia celé tisícročia žili v&nbsp;menších spoločenstvách, kde matky podporovali iné matky a&nbsp;o&nbsp;deti sa starali aj tety, strýkovia a&nbsp;súrodenci.',
      '„Nie je to vaša chyba. Vaše deti nie sú zo skla.“ Pomoc treba žiadať: od partnera, rodiny aj priateľov.',
      'Chlapci dávajú ťažkosti najavo skôr navonok. Dievčatá sa častejšie vypnú a&nbsp;ostanú nepovšimnuté.'],
   ot='Kde vo vzťahu preberám zodpovednosť, ktorá nie je moja?',
   sk_='Požiadajte tento týždeň o&nbsp;pomoc jedného človeka, s&nbsp;ktorým ste sa o&nbsp;tom doteraz nerozprávali.',
   roz='Na koho sa môžeme obrátiť, keď je toho na nás priveľa?',
   kompas='Aj preto v&nbsp;Kompase Regenerácie budujeme <a class="odkaz" href="/komunita/">komunitu</a>, v&nbsp;ktorej ľudia nemusia byť na všetko sami.'),
  cs=dict(n='Vztahy a podpora',
   o='Partneři, matky a&nbsp;to, proč na to nemáme být sami.',
   m=['Ve vztahu s&nbsp;člověkem s&nbsp;ADHD se partner často stane jeho rodičem. Vztahu to škodí a&nbsp;partner při tom vyhoří. Odpovědnost za vlastní uzdravení nese ten, kdo ADHD má.',
      'Matky dnes často zůstávají samy, nevyspalé a&nbsp;bez podpory. Lidé celá tisíciletí žili v&nbsp;menších společenstvích, kde matky podporovaly jiné matky a&nbsp;o&nbsp;děti se staraly i&nbsp;tety, strýcové a&nbsp;sourozenci.',
      '„Není to vaše chyba. Vaše děti nejsou ze skla.“ O&nbsp;pomoc je potřeba žádat: partnera, rodinu i&nbsp;přátele.',
      'Kluci dávají potíže najevo spíš navenek. Dívky se častěji vypnou a&nbsp;zůstanou nepovšimnuté.'],
   ot='Kde ve vztahu přebírám odpovědnost, která není moje?',
   sk_='Požádejte tento týden o&nbsp;pomoc jednoho člověka, se kterým jste o&nbsp;tom dosud nemluvili.',
   roz='Na koho se můžeme obrátit, když je toho na nás moc?',
   kompas='I&nbsp;proto v&nbsp;Kompasu Regenerace budujeme <a class="odkaz" href="/komunita/">komunitu</a>, ve které lidé nemusí být na všechno sami.')),
 dict(
  klipy=[5020, 5129, 4667],
  sk=dict(n='Lieky a pomoc',
   o='Kedy zvážiť lieky, ako ich vysadiť a&nbsp;kde hľadať ďalšiu pomoc.',
   m=['Gabor nie je proti liekom. Keď písal svoju prvú knihu, sám ich bral a&nbsp;pomohli mu.',
      'Ak robíte, čo sa dá, pre spánok, pohyb, výživu aj emócie, máte terapiu a&nbsp;stále to nestačí, lieky sa podľa neho oplatí vyskúšať.',
      'Ak lieky pomáhajú a&nbsp;nerobia problémy, netreba na seba tlačiť, aby ste ich prestali brať. Vysadzujú sa postupne.',
      'Dieťa by do liekov nemalo byť nútené. Dá sa s&nbsp;ním o&nbsp;nich otvorene porozprávať.'],
   pozn='O&nbsp;liekoch sa vždy rozhodujte so svojím lekárom. Gabor hovorí o&nbsp;vlastnej skúsenosti a&nbsp;svojom pohľade.',
   ot='Čo všetko už pre seba robím a&nbsp;čo mi ešte chýba?',
   sk_='Spíšte si otázky, s&nbsp;ktorými chcete ísť za lekárom alebo terapeutom.',
   roz='S&nbsp;kým by som sa o&nbsp;tomto rozhodnutí chcel poradiť?'),
  cs=dict(n='Léky a pomoc',
   o='Kdy zvážit léky, jak je vysadit a&nbsp;kde hledat další pomoc.',
   m=['Gabor není proti lékům. Když psal svou první knihu, sám je bral a&nbsp;pomohly mu.',
      'Pokud děláte, co se dá, pro spánek, pohyb, výživu i&nbsp;emoce, máte terapii a&nbsp;pořád to nestačí, léky se podle něj vyplatí vyzkoušet.',
      'Pokud léky pomáhají a&nbsp;nedělají problémy, není potřeba na sebe tlačit, abyste je přestali brát. Vysazují se postupně.',
      'Dítě by do léků nemělo být nuceno. Dá se s&nbsp;ním o&nbsp;nich otevřeně promluvit.'],
   pozn='O&nbsp;lécích se vždy rozhodujte se svým lékařem. Gabor mluví o&nbsp;vlastní zkušenosti a&nbsp;svém pohledu.',
   ot='Co všechno už pro sebe dělám a&nbsp;co mi ještě chybí?',
   sk_='Sepište si otázky, se kterými chcete jít za lékařem nebo terapeutem.',
   roz='S&nbsp;kým bych se o&nbsp;tomhle rozhodnutí chtěl poradit?')),
]

T = {
 'sk': dict(
  st='Šlabikár', h='Šesť kapitol z&nbsp;večera s&nbsp;Gaborom',
  uvod='Záznam trvá skoro hodinu a&nbsp;pol. Šlabikár ho delí na šesť tém. Pri každej nájdete krátke úseky videa, Gaborove hlavné myšlienky a&nbsp;otázky, s&nbsp;ktorými sa dá ďalej pracovať sám aj s&nbsp;niekým blízkym.',
  zac='Začnite tam, kde ste vy',
  volby=[('Mám ADHD', 4), ('Som rodič', 3), ('Som partner alebo blízky', 5), ('Zisťujem, či sa ma to týka', 1)],
  stav='Prejdené kapitoly:', z='zo', kap='Kapitola',
  min='asi {} minút videa', pozri='Čo si pozrieť', hovori='Čo Gabor hovorí', klik='Klik pustí video od tohto miesta.',
  ot='Otázka pre seba', sk='Ak chcete, skúste', roz='Na rozhovor s&nbsp;blízkym',
  hotovo='Mám prejdené', hotovo_je='Prejdené',
  knihy_h='Knihy, ktoré Gabor na večere spomenul',
  knihy={'mysel': ('Rozptýlená myseľ', '870799-rozptylena-mysel', 'Gaborova prvá kniha, o&nbsp;ADHD. Napísal ju krátko po tom, ako mu ADHD diagnostikovali.'),
         'deti': ('Držte sa svojich detí', '830061-drzte-sa-svojich-deti', 'S&nbsp;Gordonom Neufeldom, o&nbsp;vzťahu rodičov a&nbsp;detí až po dospievanie.'),
         'mytus': ('Mýtus normálnosti', '2329547-mytus-normalnosti', 'O&nbsp;tom, odkiaľ pochádzajú psychické ťažkosti.'),
         'duchovia': ('V&nbsp;ríši hladných duchov', '803419-v-risi-hladnych-duchov', 'O&nbsp;závislostiach.'),
         'brainstorm': ('Brainstorm', '3051969-brainstorm', 'Od Daniela J. Siegela, o&nbsp;mozgu dospievajúcich. Len v&nbsp;angličtine.')},
  knihy_p='Odkazy vedú do kníhkupectva Martinus. Keď cez ne knihu kúpite, Kompas Regenerácie dostane malú províziu a&nbsp;vás to nestojí nič navyše. Knihy si môžete požičať aj v&nbsp;knižnici.',
  kniha_tl='Na Martinus', kniha_dalej='Ak chcete čítať ďalej',
  cely='Celý záznam po minútach', otazky='Otázky z&nbsp;publika',
  uvod_video='Záznam si môžete pozrieť celý naraz alebo po kapitolách v&nbsp;<a href="#slabikar">šlabikári pod videom</a>.',
  ini='Iní odpovedali', anon='anonymne', f_st='Vaše slová', f_h='Čo vo vás z&nbsp;tejto kapitoly ostalo? Stačí jedna veta.',
  f_meno='Meno alebo prezývka (nepovinné)', f_leg='Čo s&nbsp;tým môžeme urobiť?',
  f_tim='Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi', f_web='Zverejniť tu na stránke bez mena', f_meno_r='Zverejniť aj s&nbsp;mojím menom',
  f_socky='Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.',
  c_h='Čo vo vás z&nbsp;večera ostalo?',
  c_p='Boli ste na večere naživo alebo ste si záznam už pozreli? Stačí jedna veta: čo vás zasiahlo, čo ste pochopili, s&nbsp;čím odchádzate.',
  f_h0='Napíšte jednu vetu',
  podel='Odpovedať aj ostatným',
  f_hk='Vaša odpoveď, stačí jedna veta:',
  f_dik_web='Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť.',
  stopy='Touto kapitolou už prešlo {n} ľudí.', stopy_naj='Najviac {s}.',
  skupiny={'adhd': 'ľudí s&nbsp;ADHD', 'rodic': 'rodičov', 'partner': 'partnerov a&nbsp;blízkych', 'zistujem': 'tých, ktorí zisťujú, či sa ich to týka'},
  blizky_tl='Poslať otázku blízkemu', blizky_ok='Text správy je skopírovaný. Vložte ho do správy pre blízkeho.',
  blizky_txt='Pozerám záznam večera s Gaborom Matém o ADHD. Je v ňom otázka, o ktorej by sme sa mohli porozprávať:',
  blizky_url='Záznam je zadarmo:',
  most='Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a>',
  f_preco_k='Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.',
  f_preco_h='Prečo zbierame vaše slová',
  f_preco='Mnohí ľudia s&nbsp;ADHD a&nbsp;ich blízki si dlho myslia, že sú v&nbsp;tom sami. Keď si niekto prečíta, čo prežíva iný človek, často prvýkrát pocíti, že mu niekto rozumie. Vaša jedna veta môže byť presne to, čo potrebuje počuť. Preto ich s&nbsp;vaším súhlasom zdieľame ďalej, tu na stránke aj na sociálnych sieťach, bez mena. Tak spolu tvoríme svet, v&nbsp;ktorom človek nie je so svojím trápením sám.',
  f_vyber='Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť.',
  f_pozn='Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.',
  f_tl='Poslať', f_dik='Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame.', f_chyba='Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova.', f_kratke='Napíšte prosím aspoň pár slov.',
  pocet='Čo v&nbsp;nich ostalo, už napísalo <b data-pribehov>0</b> ľudí.'),
 'cs': dict(
  st='Slabikář', h='Šest kapitol z&nbsp;večera s&nbsp;Gaborem',
  uvod='Záznam trvá skoro hodinu a&nbsp;půl. Slabikář ho dělí na šest témat. U&nbsp;každého najdete krátké úseky videa, Gaborovy hlavní myšlenky a&nbsp;otázky, se kterými se dá dál pracovat sám i&nbsp;s&nbsp;někým blízkým.',
  zac='Začněte tam, kde jste vy',
  volby=[('Mám ADHD', 4), ('Jsem rodič', 3), ('Jsem partner nebo blízký', 5), ('Zjišťuji, jestli se mě to týká', 1)],
  stav='Prošlé kapitoly:', z='z', kap='Kapitola',
  min='asi {} minut videa', pozri='Co si pustit', hovori='Co Gabor říká', klik='Kliknutí pustí video od tohoto místa.',
  ot='Otázka pro sebe', sk='Pokud chcete, zkuste', roz='Na rozhovor s&nbsp;blízkým',
  hotovo='Mám prošlé', hotovo_je='Prošlé',
  knihy_h='Knihy, které Gabor na večeru zmínil',
  knihy={'mysel': ('Roztěkaná mysl', '947381-roztekana-mysl', 'Gaborova první kniha, o&nbsp;ADHD. Napsal ji krátce poté, co mu ADHD diagnostikovali.'),
         'deti': ('Držte si své děti', '964609-drzte-si-sve-deti', 'S&nbsp;Gordonem Neufeldem, o&nbsp;vztahu rodičů a&nbsp;dětí až po dospívání.'),
         'mytus': ('Mýtus normálnosti', '872735-mytus-normalnosti', 'O&nbsp;tom, odkud pocházejí psychické potíže.'),
         'duchovia': ('V&nbsp;říši hladových duchů', '1012269-v-risi-hladovych-duchu', 'O&nbsp;závislostech.'),
         'brainstorm': ('Brainstorm', '3051969-brainstorm', 'Od Daniela J. Siegela, o&nbsp;mozku dospívajících. Jen v&nbsp;angličtině.')},
  knihy_p='Odkazy vedou do knihkupectví Martinus. Když přes ně knihu koupíte, Kompas Regenerace dostane malou provizi a&nbsp;vás to nestojí nic navíc. Knihy si můžete půjčit i&nbsp;v&nbsp;knihovně.',
  kniha_tl='Na Martinus', kniha_dalej='Pokud chcete číst dál',
  cely='Celý záznam po minutách', otazky='Otázky z&nbsp;publika',
  uvod_video='Záznam si můžete pustit celý najednou nebo po kapitolách ve <a href="#slabikar">slabikáři pod videem</a>.',
  ini='Jiní odpověděli', anon='anonymně', f_st='Vaše slova', f_h='Co ve vás z&nbsp;této kapitoly zůstalo? Stačí jedna věta.',
  f_meno='Jméno nebo přezdívka (nepovinné)', f_leg='Co s&nbsp;tím můžeme udělat?',
  f_tim='Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi', f_web='Zveřejnit tady na stránce bez jména', f_meno_r='Zveřejnit i&nbsp;s&nbsp;mým jménem',
  f_socky='Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.',
  c_h='Co ve vás z&nbsp;večera zůstalo?',
  c_p='Byli jste na večeru naživo nebo jste si záznam už pustili? Stačí jedna věta: co vás zasáhlo, co jste pochopili, s&nbsp;čím odcházíte.',
  f_h0='Napište jednu větu',
  podel='Odpovědět i&nbsp;ostatním',
  f_hk='Vaše odpověď, stačí jedna věta:',
  f_dik_web='Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct.',
  stopy='Touto kapitolou už prošlo {n} lidí.', stopy_naj='Nejvíc {s}.',
  skupiny={'adhd': 'lidí s&nbsp;ADHD', 'rodic': 'rodičů', 'partner': 'partnerů a&nbsp;blízkých', 'zistujem': 'těch, kdo zjišťují, jestli se jich to týká'},
  blizky_tl='Poslat otázku blízkému', blizky_ok='Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.',
  blizky_txt='Koukám na záznam večera s Gaborem Matém o ADHD. Je v něm otázka, o které bychom si mohli promluvit:',
  blizky_url='Záznam je zdarma:',
  most='Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a>',
  f_preco_k='Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.',
  f_preco_h='Proč sbíráme vaše slova',
  f_preco='Mnoho lidí s&nbsp;ADHD a&nbsp;jejich blízkých si dlouho myslí, že jsou v&nbsp;tom sami. Když si někdo přečte, co prožívá jiný člověk, často poprvé ucítí, že mu někdo rozumí. Vaše jedna věta může být přesně to, co potřebuje slyšet. Proto je s&nbsp;vaším souhlasem sdílíme dál, tady na stránce i&nbsp;na sociálních sítích, bez jména. Tak spolu tvoříme svět, ve kterém člověk není se svým trápením sám.',
  f_vyber='Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat.',
  f_pozn='Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.',
  f_tl='Odeslat', f_dik='Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme.', f_chyba='Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu.', f_kratke='Napište prosím aspoň pár slov.',
  pocet='Co v&nbsp;nich zůstalo, už napsalo <b data-pribehov>0</b> lidí.'),
}

# Partnerský odkaz Martinus: keď Michal pošle odkaz z Generátora odkazov,
# doplní sa sem šablóna, napr. '{url}?z=XXXXX'. Prázdna = obyčajný odkaz bez provízie.
MARTINUS_SABLONA = '{url}?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner'
# Knihy, ktoré sa jemne ponúknu na konci kapitoly (najviac jedna na kapitolu)
KNIHA_KAP = {2: 'mytus', 3: 'deti', 4: 'mysel'}

def martinus(kod, lang):
    url = 'https://www.martinus.%s/%s/kniha' % ('sk' if lang == 'sk' else 'cz', kod)
    # Partnerský kód platí len pre martinus.sk; martinus.cz má vlastný program cez CJ
    return MARTINUS_SABLONA.format(url=url) if MARTINUS_SABLONA and lang == 'sk' else url

def kniha_a(k, lang, trieda='odkaz'):
    n, kod, _ = T[lang]['knihy'][k]
    return f'<a class="{trieda}" href="{martinus(kod, lang)}" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="{k}">{n}</a>'

def cas(t):
    return '%d:%02d' % (t // 60, t % 60) if t < 3600 else '%d:%02d:%02d' % (t // 3600, t % 3600 // 60, t % 60)

def minuty(lang):
    o = ['<ol class="kap-zoznam">']
    for m in MINUTY:
        if m[0] == 'Q':
            o.append('</ol><h4 class="kap-pod">' + T[lang]['otazky'] + '</h4><ol class="kap-zoznam">'); continue
        t = m[0]
        pz = ''
        if len(m) > 3:
            pz = '<span class="kap-pozn' + (' kap-pozn--sk' if m[3] == 'vypadok' else '') + '">' + POZ[lang][m[3]] + '</span>'
        o.append(f'<li><button type="button" data-t="{t}"><span class="kap-cas">{cas(t)}</span><span class="kap-nazov">{m[1 if lang == "sk" else 2]}{pz}</span></button></li>')
    o.append('</ol>')
    return ''.join(o)

def kapitola(i, k, lang):
    t, d = T[lang], k[lang]
    dlzka = round(sum(koniec(x) - x for x in k['klipy']) / 60)
    klipy = ''.join(f'<li><button type="button" data-t="{x}"><span class="kap-cas">{cas(x)}</span><span class="kap-nazov">{nazov(x, lang)}<span class="klip-dlzka">{cas(koniec(x) - x)}</span></span></button></li>' for x in k['klipy'])
    mysl = ''.join(f'<li>{m}</li>' for m in d['m'])
    pozn = f'<p class="slab-pozn">{d["pozn"]}</p>' if d.get('pozn') else ''
    kompas = f'<p class="slab-kompas">{d["kompas"]}</p>' if d.get('kompas') else ''
    return f'''<details class="rozbal slab-kap" id="kapitola-{i}" data-kap="{i}">
      <summary><span class="slab-c" aria-hidden="true">{i}</span><span class="slab-sum"><span class="slab-meta">{t['kap']} {i} · {t['min'].format(dlzka)}<span class="slab-je" hidden> · {t['hotovo_je']}</span></span><h3>{d['n']}</h3><span class="slab-o">{d['o']}</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">{t['pozri']}</p>
            <p class="slab-mala">{t['klik']}</p>
            <ol class="kap-zoznam klipy">{klipy}</ol>
          </div>
          <div>
            <p class="stitok">{t['hovori']}</p>
            <ul class="zoznam slab-mysl">{mysl}</ul>
            {pozn}
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">{t['ot']}</p><p class="slab-otazka">{d['ot']}</p></div>
          <div class="karta karta--broskyna"><p class="stitok">{t['sk']}</p><p>{d['sk_']}</p></div>
          <div class="karta"><p class="stitok">{t['roz']}</p><p class="slab-otazka">{d['roz']}</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="{i}" hidden>{t['blizky_tl']}</button><p class="slab-mala slab-blizky-ok" role="status" hidden>{t['blizky_ok']}</p></div>
        </div>
        {kompas}
        {kniha_kap(i, lang)}
        {pribeh(i, lang, d['ot'])}
        <p class="slab-most">{t['most']}</p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="{i}" data-a="{t['hotovo']}" data-b="{t['hotovo_je']} ✓" hidden>{t['hotovo']}</button>
        <p class="slab-stopy" data-kap="{i}" hidden></p>
      </div>
    </details>'''

def kniha_kap(i, lang):
    k = KNIHA_KAP.get(i)
    if not k: return ''
    t = T[lang]
    return f'<p class="slab-kniha-kap"><span class="stitok">{t["kniha_dalej"]}</span> {kniha_a(k, lang)}. {t["knihy"][k][2]}</p>'

def celkovo(lang):
    t = T[lang]
    return f'''<section class="sekcia slab-vchod" id="vase-slova" aria-labelledby="n-vase">
  <div class="obal obal--uzky">
    <p class="stitok">{t['f_st']}</p>
    <h2 id="n-vase">{t['c_h']}</h2>
    <p class="uvodny">{t['c_p']}</p>
    <div class="slab-preco"><p class="slab-preco__h">{t['f_preco_h']}</p><p>{t['f_preco']}</p></div>
    <p class="slab-pocet" hidden>{t['pocet']}</p>
    {pribeh(0, lang)}
  </div>
</section>'''

def pribeh(i, lang, otazka=None):
    t = T[lang]
    nad = t['f_h0'] if i == 0 else f'{otazka}<span class="slab-form__pod">{t["f_hk"]}</span>'
    preco = '' if i == 0 else f'<p class="slab-mala">{t["f_preco_k"]}</p>'
    vnutro = f'''
          <form class="slab-form" data-kap="{i}" data-jazyk="{lang}" data-dik="{t['f_dik']}" data-dik-web="{t['f_dik_web']}" data-chyba="{t['f_chyba']}" data-kratke="{t['f_kratke']}" data-vyber="{t['f_vyber']}" hidden novalidate>
            <label for="p{i}" class="slab-form__h">{nad}</label>
            <textarea id="p{i}" name="text" rows="3" maxlength="900"></textarea>
            <label for="m{i}">{t['f_meno']}</label>
            <input id="m{i}" name="meno" maxlength="40" autocomplete="off">
            {preco}
            <fieldset>
              <legend>{t['f_leg']}</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>{t['f_web']}</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>{t['f_meno_r']}</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>{t['f_tim']}</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>{t['f_socky']}</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">{t['f_pozn']}</p>
            <button class="tl tl--tmave tl--male" type="submit">{t['f_tl']}</button>
            <p class="slab-dik" role="status" hidden></p>
          </form>'''
    ini = f'''<div class="slab-ini" hidden><p class="stitok">{t['ini']}</p><ul class="slab-citaty" data-anon="{t['anon']}"></ul></div>'''
    if i == 0:
        return f'<div class="slab-pribeh slab-pribeh--vchod" data-kap="0">{ini}{vnutro}</div>'
    return f'''<div class="slab-pribeh" data-kap="{i}">{ini}
          <details class="slab-podel"><summary>{t['podel']}</summary>{vnutro}</details>
        </div>'''

def html(lang):
    t = T[lang]
    volby = ''.join(f'<li><button type="button" data-kap="{n}" data-kto="{kto}">{s}</button></li>' for (s, n), kto in zip(t['volby'], ['adhd', 'rodic', 'partner', 'zistujem']))
    kap = '\n    '.join(kapitola(i + 1, k, lang) for i, k in enumerate(KAP))
    knihy = ''.join(f'<li>{kniha_a(k, lang, "slab-kniha__n")}<span>{v[2]}</span></li>' for k, v in t['knihy'].items())
    import json as _j, html as _h, re as _re
    cisty = lambda x: _h.unescape(_re.sub(r'<[^>]+>', '', x))
    data = _j.dumps({'stopy': cisty(t['stopy']), 'naj': cisty(t['stopy_naj']), 'skupiny': {k: cisty(v) for k, v in t['skupiny'].items()},
                     'blizky': cisty(t['blizky_txt']), 'url': cisty(t['blizky_url']),
                     'odkaz': 'https://kompasregeneracie.sk' + ('/cz' if lang == 'cs' else '') + '/gabor-qa/',
                     'roz': {i + 1: cisty(k[lang]['roz']) for i, k in enumerate(KAP)}}, ensure_ascii=False).replace('</', '<\\/')
    return f'''<script type="application/json" id="slab-data">{data}</script>
<section class="sekcia slab" id="slabikar" aria-labelledby="n-slab">
  <div class="obal obal--uzky">
    <p class="stitok">{t['st']}</p>
    <h2 id="n-slab">{t['h']}</h2>
    <p class="uvodny">{t['uvod']}</p>
    <div class="slab-start" data-rast>
      <p class="slab-start__h">{t['zac']}</p>
      <ul class="temy temy--jemne slab-volby">{volby}</ul>
    </div>
    <p class="slab-stav" hidden>{t['stav']} <b data-hotovych>0</b> {t['z']} {len(KAP)}</p>
    {kap}
    <div class="karta karta--salvia slab-knihy" data-rast>
      <h3>{t['knihy_h']}</h3>
      <ul class="slab-kniznica">{knihy}</ul>
      <p class="slab-mala">{t['knihy_p']}</p>
    </div>
    <details class="rozbal slab-cely">
      <summary><h3>{t['cely']}</h3></summary>
      {minuty(lang)}
    </details>
  </div>
</section>'''
