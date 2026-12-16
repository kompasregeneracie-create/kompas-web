# -*- coding: utf-8 -*-
"""
Vyrobí českú uvítaciu stránku cz/gabor-qa/vitajte/ a český kalendár
zo slovenských súborov (spúšťať po tools/stranky_gabor.py a tools/preklad.py).

  python3 tools/vitajte_cz.py
"""
import os, re, sys, urllib.parse
KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def citaj(p): return open(os.path.join(KOREN, p), encoding='utf-8', newline='').read()
def zapis(p, s):
    os.makedirs(os.path.dirname(os.path.join(KOREN, p)), exist_ok=True)
    open(os.path.join(KOREN, p), 'w', encoding='utf-8', newline='').write(s)
    print('hotovo:', p)

s = citaj('gabor-qa/vitajte/index.html')

POZ_SK = ('Ahoj, vo štvrtok 17. 12. o 18:00 je online večer s Gaborom Matém o ADHD, zadarmo. '
          'Nepozrieme si ho spolu? Registrácia je tu: https://kompasregeneracie.sk/gabor-qa/')
POZ_CZ = ('Ahoj, ve čtvrtek 17. 12. v 18:00 je online večer s Gaborem Maté o ADHD, zdarma. '
          'Nepodíváme se na něj spolu? Registrace je tady: https://kompasregeneracie.sk/cz/gabor-qa/')
GOOGLE_CZ = 'https://calendar.google.com/calendar/render?' + urllib.parse.urlencode({
    'action': 'TEMPLATE',
    'text': 'Gabor Maté: Porozumět ADHD (online)',
    'dates': '20261217T170000Z/20261217T183000Z',
    'details': 'Online večer s Gaborem Maté o ADHD. Odkaz na připojení vám pošleme e-mailem v den večera. https://kompasregeneracie.sk/cz/gabor-qa/',
    'location': 'https://kompasregeneracie.sk/cz/gabor-qa/',
})
s = re.sub(r'https://calendar\.google\.com/calendar/render\?[^"]*', lambda m: GOOGLE_CZ, s)
s = s.replace(urllib.parse.quote(POZ_SK), urllib.parse.quote(POZ_CZ)).replace(POZ_SK, POZ_CZ)

T = [
('<html lang="sk">', '<html lang="cs">'),
('.sprava{background:var(--piesok);', '.sprava{overflow-wrap:anywhere;min-width:0;background:var(--piesok);'),
('<title>Ste prihlásení · Gabor Maté: Porozumieť ADHD · Kompas Regenerácie</title>', '<title>Jste přihlášení · Gabor Maté: Porozumět ADHD · Kompas Regenerace</title>'),
('Ste prihlásení na online večer s Gaborom Matém o ADHD, 17. 12. 2026 o 18:00.', 'Jste přihlášení na online večer s Gaborem Maté o ADHD, 17. 12. 2026 v 18:00.'),
('Späť na stránku večera', 'Zpět na stránku večera'),
('>Gabor Maté: Porozumieť ADHD</p>', '>Gabor Maté: Porozumět ADHD</p>'),
('>Ste prihlásení.</h1>', '>Jste přihlášení.</h1>'),
('Vo štvrtok 17. decembra o&nbsp;18:00 sa stretneme online. <a href="/gabor-qa/nazivo/" style="color:inherit">Živé vysielanie otvoríte tu.</a> Odkaz vám pošleme aj e-mailom.', 'Ve čtvrtek 17. prosince v&nbsp;18:00 se potkáme online. <a href="/cz/gabor-qa/nazivo/" style="color:inherit">Živé vysílání otevřete tady.</a> Odkaz vám pošleme i e-mailem.'),
('Každé svetielko je jeden človek, ktorý sa prihlásil na večer, zo Slovenska aj z&nbsp;Česka. To vaše svieti uprostred. Nie ste v&nbsp;tom sami.', 'Každé světýlko je jeden člověk, který se přihlásil na večer, z&nbsp;Česka i&nbsp;ze Slovenska. To vaše svítí uprostřed. Nejste v&nbsp;tom sami.'),
('Prvá z&nbsp;piatich Gaborových myšlienok pred večerom', 'Gaborova myšlenka před večerem'),
('Nie ste svoja diagnóza.</blockquote>', 'Nejste svoje diagnóza.</blockquote>'),
('Myšlienka z&nbsp;knihy Gabora Matého Rozptýlená myseľ', 'Myšlenka z&nbsp;knihy Gabora Maté Scattered Minds'),
('Gabor hovorí, že ADHD je niečo, čo človek prežíva, nie to, kým je. Diagnóza dobre pomenuje, čo sa s&nbsp;vami deje, ale nepovie prečo a&nbsp;nepovie nič o&nbsp;tom, aký ste človek.', 'Gabor říká, že ADHD je něco, co člověk prožívá, ne to, kým je. Diagnóza dobře pojmenuje, co se s&nbsp;vámi děje, ale neřekne proč a&nbsp;neřekne nic o&nbsp;tom, jaký jste člověk.'),
('Za roztržitosťou, nepokojom či zabúdaním vidí citlivého človeka, ktorý sa kedysi prispôsobil svojmu prostrediu tak, ako vedel. A&nbsp;to, čo sa raz vyvinulo, sa môže vyvíjať ďalej, v&nbsp;každom veku.', 'Za roztržitostí, neklidem či zapomínáním vidí citlivého člověka, který se kdysi přizpůsobil svému prostředí tak, jak uměl. A&nbsp;to, co se jednou vyvinulo, se může vyvíjet dál, v&nbsp;každém věku.'),
('Čo by sa zmenilo, keby ste sa takto pozreli na seba alebo na svoje dieťa?', 'Co by se změnilo, kdybyste se takhle podívali na sebe nebo na své dítě?'),
('Ďalšie štyri myšlienky vám pošleme e-mailom do štvrtka.', 'Další Gaborovy myšlenky vám pošleme e-mailem.'),
('Ako tento večer vznikol', 'Jak tento večer vznikl'),
('V&nbsp;septembri vyšiel v&nbsp;denníku SME článok, ktorý bol voči Gaborovi veľmi kritický. Napísali sme mu, či sa k&nbsp;nemu chce vyjadriť. Nasledovalo veľa mailov a&nbsp;redakcia sa nakoniec rozhodla urobiť s&nbsp;Gaborom veľký rozhovor, ktorý sme pomohli sprostredkovať a&nbsp;ktorý vyšiel začiatkom decembra.', 'V&nbsp;září vyšel ve slovenském deníku SME článek, který byl vůči Gaborovi velmi kritický. Napsali jsme mu, jestli se k&nbsp;němu chce vyjádřit. Následovalo hodně mailů a&nbsp;redakce se nakonec rozhodla udělat s&nbsp;Gaborem velký rozhovor, který jsme pomohli zprostředkovat a&nbsp;který vyšel začátkem prosince.'),
('Keď som na sociálnych sieťach napísal, že pripravujeme Gaborovu reakciu, mnohí z&nbsp;vás sa pýtali najmä na to, ako sa jeho pohľad na ADHD zhoduje s&nbsp;tým, čo dnes hovorí veda. Tak sme sa s&nbsp;Gaborom dohodli, že urobíme večer, kde na tieto otázky bude priestor. Spolu s&nbsp;Gaborom sme chceli, aby sa naň mohol pripojiť každý, koho sa téma týka, preto je zadarmo pre ľudí zo Slovenska aj Česka. Pripravujeme ho spolu so Sergejom Károm a&nbsp;jeho praxou Tu a&nbsp;teraz.', 'Když jsem na sociálních sítích napsal, že připravujeme Gaborovu reakci, mnozí z&nbsp;vás se ptali hlavně na to, jak se jeho pohled na ADHD shoduje s&nbsp;tím, co dnes říká věda. Tak jsme se s&nbsp;Gaborem domluvili, že uděláme večer, kde na tyto otázky bude prostor. Spolu s&nbsp;Gaborem jsme chtěli, aby se na něj mohl připojit každý, koho se téma týká, proto je zdarma pro lidi z&nbsp;Česka i&nbsp;ze Slovenska. Připravujeme ho spolu se Sergejem Károu a&nbsp;jeho praxí Tu a&nbsp;teraz.'),
('Kým sa stretneme', 'Než se potkáme'),
('Pár malých krokov', 'Pár malých kroků'),
('Každý zaberie pár sekúnd a&nbsp;každý môžete preskočiť.', 'Každý zabere pár vteřin a&nbsp;každý můžete přeskočit.'),
('Pridajte si večer do kalendára', 'Přidejte si večer do kalendáře'),
('Najľahší spôsob, ako na štvrtok nezabudnúť.', 'Nejsnazší způsob, jak na čtvrtek nezapomenout.'),
('Pridať do kalendára', 'Přidat do kalendáře'),
('Google Kalendár', 'Kalendář Google'),
('/gabor-qa/gabor-mate-adhd.ics', '/cz/gabor-qa/gabor-mate-adhd.ics'),
('Ako sa vás téma ADHD týka?', 'Jak se vás téma ADHD týká?'),
('Pomôže nám to pripraviť večer aj ďalšie maily tak, aby vám boli bližšie. Môžete označiť viac možností. Odpoveď uložíme k&nbsp;vašej registrácii.', 'Pomůže nám to připravit večer i&nbsp;další maily tak, aby vám byly bližší. Můžete označit víc možností. Odpověď uložíme k&nbsp;vaší registraci.'),
('Mám ADHD alebo sa v&nbsp;jeho prejavoch spoznávam', 'Mám ADHD nebo se v&nbsp;jeho projevech poznávám'),
('Som rodič dieťaťa s&nbsp;ADHD alebo jeho prejavmi', 'Jsem rodič dítěte s&nbsp;ADHD nebo jeho projevy'),
('Som partner/ka alebo blízka osoba človeka s&nbsp;ADHD', 'Jsem partner/ka nebo blízká osoba člověka s&nbsp;ADHD'),
('S&nbsp;ADHD sa stretávam v&nbsp;odbornej práci', 'S&nbsp;ADHD se setkávám v&nbsp;odborné práci'),
('<span>Iné</span>', '<span>Jiné</span>'),
('Súhlasím, aby Kruh Zeme, o.&nbsp;z., spracúval moju odpoveď, aj keď prezrádza niečo o&nbsp;zdraví môjho blízkeho alebo o&nbsp;mojom, na prípravu večera a&nbsp;mailov k&nbsp;nemu. Odpoveď zmažeme najneskôr 31.&nbsp;1.&nbsp;2027. Súhlas môžem kedykoľvek odvolať na michal@kompasregeneracie.sk.', 'Souhlasím, aby Kruh Zeme, o.&nbsp;z., zpracovával mou odpověď, i&nbsp;když prozrazuje něco o&nbsp;zdraví mého blízkého nebo o&nbsp;mém, pro přípravu večera a&nbsp;mailů k&nbsp;němu. Odpověď smažeme nejpozději 31.&nbsp;1.&nbsp;2027. Souhlas můžu kdykoli odvolat na michal@kompasregeneracie.sk.'),
('>Ochrana súkromia</a></span>', '>Ochrana soukromí</a></span>'),
('>Uložiť</button>', '>Uložit</button>'),
('Je niekto, komu by tento večer pomohol?', 'Je někdo, komu by tento večer pomohl?'),
('Spolu sa to lepšie počúva aj potom lepšie rozpráva. Pošlite pozvánku jednému človeku.', 'Spolu se to lépe poslouchá a&nbsp;potom o&nbsp;tom lépe mluví. Pošlete pozvánku jednomu člověku.'),
('Poslať cez WhatsApp', 'Poslat přes WhatsApp'),
('Kopírovať pozvánku', 'Kopírovat pozvánku'),
('Podporte tento večer', 'Podpořte tento večer'),
('Vstup ostáva zadarmo pre všetkých. Do tohto večera sme vložili veľa energie a&nbsp;srdca. Ak môžete, podporte nás darom. Pomôžete Kompasu Regenerácie v&nbsp;ďalšej práci na spoločnosti, ktorá je k&nbsp;ľuďom citlivejšia a&nbsp;súcitnejšia a&nbsp;rozumie tomu, čo si ľudia nesú.', 'Vstup zůstává zdarma pro všechny. Do tohoto večera jsme vložili hodně energie a&nbsp;srdce. Pokud můžete, podpořte nás darem. Pomůžete Kompasu Regenerace v&nbsp;další práci na společnosti, která je k&nbsp;lidem citlivější a&nbsp;soucitnější a&nbsp;rozumí tomu, co si lidé nesou.'),
('>Iná suma</a>', '>Jiná částka</a>'),
('Platby bezpečne spracúva Stripe. Dary prijíma občianske združenie Kruh Zeme, ktoré stojí za Kompasom Regenerácie.', 'Platby v&nbsp;eurech bezpečně zpracovává Stripe. Dary přijímá slovenské občanské sdružení Kruh Zeme, které stojí za Kompasem Regenerace.'),
('Ostaňme v&nbsp;kontakte', 'Zůstaňme v&nbsp;kontaktu'),
('Občas vám napíšeme o&nbsp;ďalších večeroch, premietaniach a&nbsp;o&nbsp;tom, čo sa deje v&nbsp;Kompase.', 'Občas vám napíšeme o&nbsp;dalších večerech, projekcích a&nbsp;o&nbsp;tom, co se děje v&nbsp;Kompasu.'),
('Áno, chcem dostávať novinky Kompasu Regenerácie', 'Ano, chci dostávat novinky Kompasu Regenerace'),
('Čo vám pošleme do štvrtka', 'Co vám pošleme do čtvrtka'),
('Ešte niekoľko krátkych mailov. Budú v&nbsp;nich Gaborove myšlienky o&nbsp;ADHD, krátke video o&nbsp;tom, čo sa deje v&nbsp;Kruhoch, a&nbsp;praktické veci, aby ste sa vo štvrtok pripojili bez stresu. Radi by sme, aby ste na večer prišli už s&nbsp;kúskom Gaborovho pohľadu v&nbsp;sebe a&nbsp;možno aj s&nbsp;vlastnou otázkou.', 'V&nbsp;den večera vám e-mailem přijde odkaz na připojení. Přijďte klidně už s&nbsp;vlastní otázkou pro Gabora.'),
('Ak vám stačí len odkaz na pripojenie a&nbsp;jedna pripomienka v&nbsp;deň večera,', 'Pokud vám stačí jen odkaz na připojení a&nbsp;jedna připomínka v&nbsp;den večera,'),
('>kliknite sem</a>', '>klikněte sem</a>'),
('Kto večer pripravuje', 'Kdo večer připravuje'),
('Kompas Regenerácie spája ľudí, ktorým záleží na sebe, na druhých aj na prírode. Robíme večery a&nbsp;vzdelávanie a&nbsp;spolu budujeme komunitu. Tento večer pripravujeme spolu so Sergejom Károm a&nbsp;jeho praxou', 'Kompas Regenerace spojuje lidi, kterým záleží na sobě, na druhých i&nbsp;na přírodě. Děláme večery a&nbsp;vzdělávání a&nbsp;spolu budujeme komunitu. Tento večer připravujeme spolu se Sergejem Károu a&nbsp;jeho praxí'),
('Všetko o&nbsp;večere nájdete na <a href="/gabor-qa/">stránke večera</a>. Ak niečo nefunguje, napíšte na', 'Všechno o&nbsp;večeru najdete na <a href="/cz/gabor-qa/">stránce večera</a>. Pokud něco nefunguje, napište na'),
('href="/gabor-qa/"', 'href="/cz/gabor-qa/"'),
('alt="Kompas Regenerácie"', 'alt="Kompas Regenerace"'),
('aria-label="Ďalšie stránky"', 'aria-label="Další stránky"'),
('>Stránka večera</a>', '>Stránka večera</a>'),
('>Úvodná stránka</a>', '>Úvodní stránka</a>'),
('href="/">', 'href="/cz/">'),
('aria-label="Právne informácie"', 'aria-label="Právní informace"'),
('>Ochrana súkromia</a></nav>', '>Ochrana soukromí</a></nav>'),
# skript
("'Ste prihlásení, '", "'Jste přihlášení, '"),
("'Rozsvietili ste svetielko č.&nbsp;<b>'", "'Rozsvítili jste světýlko č.&nbsp;<b>'"),
("'Je nás už <b>'", "'Už je nás <b>'"),
("</b> zo Slovenska a&nbsp;Česka'", "</b> z&nbsp;Česka a&nbsp;Slovenska'"),
("'sk-SK'", "'cs-CZ'"),
("'Označte prosím aspoň jednu možnosť.'", "'Označte prosím aspoň jednu možnost.'"),
("'Bez súhlasu odpoveď neuložíme. Zaškrtnite ho alebo tento krok preskočte.'", "'Bez souhlasu odpověď neuložíme. Zaškrtněte ho nebo tento krok přeskočte.'"),
("'Ukladám…'", "'Ukládám…'"),
("'✓ Uložené, ďakujeme'", "'✓ Uloženo, děkujeme'"),
("'Nepodarilo sa uložiť. Skúste to prosím o chvíľu znova.'", "'Nepodařilo se uložit. Zkuste to prosím za chvíli znovu.'"),
("'✓ Ďakujeme, ozveme sa.'", "'✓ Děkujeme, ozveme se.'"),
("'Nepodarilo sa uložiť.'", "'Nepodařilo se uložit.'"),
("'✓ Skopírované, môžete ju vložiť do správy.'", "'✓ Zkopírováno, můžete ji vložit do zprávy.'"),
("'Kopírovanie nefunguje, označte prosím text vyššie a skopírujte ho.'", "'Kopírování nefunguje, označte prosím text výše a zkopírujte ho.'"),
]
chyby = []
for sk, cz in T:
    if sk not in s: chyby.append(sk)
    s = s.replace(sk, cz)
if chyby:
    print('Nesedia tieto slovenské texty:'); [print('  -', c) for c in chyby]; sys.exit(1)
zapis('cz/gabor-qa/vitajte/index.html', s)

i = citaj('gabor-qa/gabor-mate-adhd.ics')
for sk, cz in [('Porozumieť', 'Porozumět'), ('s Gaborom Matém', 's Gaborem Maté'),
               ('Odkaz na pripojenie vám pošleme e-mailom v deň večera.', 'Odkaz na připojení vám pošleme e-mailem v den večera.'),
               ('https://kompasregeneracie.sk/gabor-qa/', 'https://kompasregeneracie.sk/cz/gabor-qa/'),
               ('Gabor Maté o ADHD začína o 30 minút', 'Gabor Maté o ADHD začíná za 30 minut'), ('//SK', '//CS')]:
    i = i.replace(sk, cz)
zapis('cz/gabor-qa/gabor-mate-adhd.ics', i)
