# -*- coding: utf-8 -*-
"""
Vyrobí českú (cz/index.html) a anglickú (en/index.html) verziu z index.html.

Slovenská stránka index.html je zdroj. Postup pri zmene textu:
  1. zmeň text v index.html,
  2. uprav príslušný riadok v PREKLADY nižšie (slovenský text musí presne sedieť),
  3. spusti:  python3 tools/preklad.py
Ak slovenský text v index.html chýba alebo sa zmenil, skript skončí chybou a povie,
ktorý riadok treba upraviť. Tak sa nestane, že by niektorý jazyk ostal pozadu.
"""
import os, sys

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (slovensky, cesky, anglicky[, kolkokrat sa vyskytuje])
PREKLADY = [
    # ---- hlavička stránky ----
    ('<html lang="sk">', '<html lang="cs">', '<html lang="en">'),
    ('<title>Kompas Regenerácie – podujatia, komunita a ekodedina</title>',
     '<title>Kompas Regenerácie – akce, komunita a ekovesnice</title>',
     '<title>Kompas Regenerácie – events, community and an ecovillage</title>'),
    ('content="Inšpirujeme ľudí žiť v súlade so sebou, s druhými a s prírodou. Robíme podujatia, vzdelávanie a spolu tvoríme komunitu a ekodedinu."',
     'content="Inspirujeme lidi žít v souladu se sebou, s druhými a s přírodou. Pořádáme akce, vzdělávání a společně tvoříme komunitu a ekovesnici."',
     'content="We inspire people to live in harmony with themselves, with others and with nature. We run events and learning, and together we are building a community and an ecovillage."', 2),
    ('<link rel="canonical" href="https://kompasregeneracie.sk/">',
     '<link rel="canonical" href="https://kompasregeneracie.sk/cz/">',
     '<link rel="canonical" href="https://kompasregeneracie.sk/en/">'),
    ('<meta property="og:locale" content="sk_SK">', '<meta property="og:locale" content="cs_CZ">', '<meta property="og:locale" content="en_GB">'),
    ('<meta property="og:url" content="https://kompasregeneracie.sk/">',
     '<meta property="og:url" content="https://kompasregeneracie.sk/cz/">',
     '<meta property="og:url" content="https://kompasregeneracie.sk/en/">'),
    ('<meta property="og:title" content="Kompas Regenerácie – sme prepojení ako les">',
     '<meta property="og:title" content="Kompas Regenerácie – jsme propojení jako les">',
     '<meta property="og:title" content="Kompas Regenerácie – we are connected like a forest">'),
    ('"url":"https://kompasregeneracie.sk/","slogan":"Smerom k regeneratívnej budúcnosti a vnútornej rovnováhe."',
     '"url":"https://kompasregeneracie.sk/cz/","slogan":"Směrem k regenerativní budoucnosti a vnitřní rovnováze."',
     '"url":"https://kompasregeneracie.sk/en/","slogan":"Towards a regenerative future and inner balance."'),
    ('href="assets/kompas.css', 'href="../assets/kompas.css', 'href="../assets/kompas.css'),
    ('src="assets/kompas.js', 'src="../assets/kompas.js', 'src="../assets/kompas.js'),
    ('<img src="assets/logo', '<img src="../assets/logo', '<img src="../assets/logo', 2),
    ('src="obrazky/', 'src="../obrazky/', 'src="../obrazky/', 11),
    ('src="komunita/obrazky/', 'src="../komunita/obrazky/', 'src="../komunita/obrazky/'),
    ('srcset="obrazky/', 'srcset="../obrazky/', 'srcset="../obrazky/', 9),
    (', obrazky/', ', ../obrazky/', ', ../obrazky/', 9),

    # ---- menu ----
    ('Preskočiť na obsah', 'Přeskočit na obsah', 'Skip to content'),
    ('aria-label="Kompas Regenerácie, domov"', 'aria-label="Kompas Regenerácie, domů"', 'aria-label="Kompas Regenerácie, home"'),
    ('aria-label="Hlavné menu"', 'aria-label="Hlavní menu"', 'aria-label="Main menu"', 2),
    ('aria-label="Jazyk"', 'aria-label="Jazyk"', 'aria-label="Language"', 2),
    ('aria-label="Jazyk: slovenčina"', 'aria-label="Jazyk: čeština"', 'aria-label="Language: English"'),
    ('<a href="#co-robime">Čo robíme</a>', '<a href="#co-robime">Co děláme</a>', '<a href="#co-robime">What we do</a>', 2),
    ('<a href="#pripravujeme">Podujatia</a>', '<a href="#pripravujeme">Akce</a>', '<a href="#pripravujeme">Events</a>', 2),
    ('<a href="komunita/">Ekodedina</a>', '<a href="#ekodedina">Ekovesnice</a>', '<a href="#ekodedina">Ecovillage</a>', 2),   # stránka Komunita je zatiaľ len po slovensky
    ('<a class="tl tl--tmave" href="komunita/#zapojte-sa">', '<a class="tl tl--tmave" href="#spojme-sa" data-tema="komunita">', '<a class="tl tl--tmave" href="#spojme-sa" data-tema="komunita">'),
    ('<a href="#ludia">O nás</a>', '<a href="#ludia">O nás</a>', '<a href="#ludia">About us</a>', 2),
    ('href="#spojme-sa">Kontakt</a>', 'href="#spojme-sa">Kontakt</a>', 'href="#spojme-sa">Contact</a>', 2),
    ('data-stoj="Zastaviť pohyb" data-pusti="Pustiť pohyb" hidden>Zastaviť pohyb</button>', 'data-stoj="Zastavit pohyb" data-pusti="Pustit pohyb" hidden>Zastavit pohyb</button>', 'data-stoj="Pause motion" data-pusti="Play motion" hidden>Pause motion</button>'),
    ('href="#pripravujeme">Najbližšie podujatia</a>', 'href="#pripravujeme">Nejbližší akce</a>', 'href="#pripravujeme">Upcoming events</a>', 2),

    # ---- úvod ----
    ('<h1 id="n-uvod">Sme prepojení ako <a class="vstup-les" data-pod-povrch href="pod-povrchom/">les</a>. Len sme na to zabudli.</h1>',
     '<h1 id="n-uvod">Jsme propojení jako <a class="vstup-les" data-pod-povrch href="../pod-povrchom/">les</a>. Jen jsme na to zapomněli.</h1>',
     '<h1 id="n-uvod">We are connected like a forest. We just forgot.</h1>'),
    ('Sme prepojení ako les. Len sme na to zabudli.', 'Jsme propojení jako les. Jen jsme na to zapomněli.', 'We are connected like a forest. We just forgot.', 2),
    ('Podujatia, vzdelávanie a&nbsp;komunita pre život v&nbsp;súlade so sebou, s&nbsp;druhými a&nbsp;s&nbsp;prírodou.',
     'Akce, vzdělávání a&nbsp;komunita pro život v&nbsp;souladu se sebou, s&nbsp;druhými a&nbsp;s&nbsp;přírodou.',
     'Events, learning and community for living in harmony with yourself, with others and with nature.'),
    ('Inšpirujeme ľudí žiť v&nbsp;súlade so sebou, s&nbsp;druhými a&nbsp;s&nbsp;prírodou, rozumom aj srdcom.',
     'Inspirujeme lidi žít v&nbsp;souladu se sebou, s&nbsp;druhými a&nbsp;s&nbsp;přírodou, rozumem i&nbsp;srdcem.',
     'We inspire people to live in harmony with themselves, with others and with nature, with both head and heart.'),
    ('Pomáhame im objaviť ich plný potenciál a&nbsp;prepájame ich s&nbsp;ľuďmi, ktorí majú podobné hodnoty.',
     'Pomáháme jim objevit jejich plný potenciál a&nbsp;propojujeme je s&nbsp;lidmi, kteří mají podobné hodnoty.',
     'We help them discover their full potential and connect them with people who share similar values.'),
    ('Komunita a&nbsp;ekodedina', 'Komunita a&nbsp;ekovesnice', 'Community and ecovillage', 1),
    ('<a class="tl tl--tmave" href="gabor-qa/">Získať záznam zadarmo</a>', '<a class="tl tl--tmave" href="../cz/gabor-qa/">Získat záznam zdarma</a>', '<a class="tl tl--tmave" href="../gabor-qa/">Get the recording for free (page in Slovak)</a>'),
    ('href="gabor-qa/"', 'href="gabor-qa/"', 'href="../gabor-qa/"', 3),
    ('Záznam večera s&nbsp;Gaborom Matém o&nbsp;ADHD. <span class="oznam__cta">Zaregistrujte sa zadarmo a&nbsp;pošleme vám ho</span>',
     'Záznam večera s&nbsp;Gaborem Matém o&nbsp;ADHD. <span class="oznam__cta">Zaregistrujte se zdarma a&nbsp;pošleme vám ho</span>',
     'Recording of the evening with Gabor Maté on ADHD. <span class="oznam__cta">Register for free and we will send it to you</span>'),
    ('aria-label="Zavrieť oznam"', 'aria-label="Zavřít oznámení"', 'aria-label="Close announcement"'),
    ('>Záznam s&nbsp;Gaborom</a>', '>Záznam s&nbsp;Gaborem</a>', '>Gabor Maté recording</a>', 2),

    # ---- čomu sa venujeme ----
    ('<p class="stitok">Štyri cesty, ako sa zapojiť</p>', '<p class="stitok">Čtyři cesty, jak se zapojit</p>', '<p class="stitok">Four ways to take part</p>'),
    ('">Telo ako kompas</a>', '">Tělo jako kompas</a>', '">Body as a Compass</a>', 1),

    # ---- teraz v Kompase (pod úvodom) ----
    ('<p class="stitok">Teraz v&nbsp;Kompase</p>', '<p class="stitok">Teď v&nbsp;Kompasu</p>', '<p class="stitok">Now at Kompas</p>'),
    ('Čo sa u&nbsp;nás práve deje', 'Co se u&nbsp;nás právě děje', "What's happening now"),
    ('<p class="podujatie__pilier">Vzdelávanie</p>', '<p class="podujatie__pilier">Vzdělávání</p>', '<p class="podujatie__pilier">Learning</p>'),
    ('<p class="podujatie__pilier">Komunita</p>', '<p class="podujatie__pilier">Komunita</p>', '<p class="podujatie__pilier">Community</p>'),
    ('<p class="podujatie__pilier">Podujatia</p>', '<p class="podujatie__pilier">Akce</p>', '<p class="podujatie__pilier">Events</p>'),
    ('<span class="termin">Záznam</span>', '<span class="termin">Záznam</span>', '<span class="termin">Recording</span>'),
    ('<span class="termin-miesto">Online, kedykoľvek</span>', '<span class="termin-miesto">Online, kdykoli</span>', '<span class="termin-miesto">Online, any time</span>'),
    ('Večer zo 17.&nbsp;12. sme rozdelili do šiestich kapitol, s&nbsp;otázkami pre seba aj na rozhovor s&nbsp;blízkym.',
     'Večer ze 17.&nbsp;12. jsme rozdělili do šesti kapitol, s&nbsp;otázkami pro sebe i&nbsp;na rozhovor s&nbsp;blízkým.',
     'The evening of 17 December, divided into six chapters, with questions for yourself and for a conversation with someone close. In English, with a Slovak translation.'),
    ('Na večer sa prihlásilo takmer 4&nbsp;000 ľudí zo Slovenska a&nbsp;Česka. Na konferencii s&nbsp;Gaborom v&nbsp;roku 2024 nás bolo 3&nbsp;500.',
     'Na večer se přihlásilo téměř 4&nbsp;000 lidí ze Slovenska a&nbsp;Česka. Na konferenci s&nbsp;Gaborem v&nbsp;roce 2024 nás bylo 3&nbsp;500.',
     'Almost 4,000 people from Slovakia and Czechia signed up for the evening. At our conference with Gabor in 2024 there were 3,500 of us.'),
    ('src="gabor-qa/plagat-nazivo-960.jpg?v=1"', 'src="../gabor-qa/plagat-nazivo-960.jpg?v=1"', 'src="../gabor-qa/plagat-nazivo-960.jpg?v=1"'),
    ('alt="Plagát večera Gabor Maté: Porozumieť ADHD"', 'alt="Plakát večera Gabor Maté: Porozumět ADHD"', 'alt="Poster of the evening Gabor Maté: Understanding ADHD"'),
    ('alt="Plagát slovenskej premiéry filmu Posledný šaman"', 'alt="Plakát slovenské premiéry filmu Poslední šaman"', 'alt="Poster of the Slovak premiere of The Last Shaman"'),
    ('alt="Zdieľací kruh v&nbsp;záhrade"', 'alt="Sdílecí kruh na zahradě"', 'alt="A sharing circle in the garden"'),
    ('<span class="termin-miesto">Online · 18:00</span>', '<span class="termin-miesto">Online · 18:00</span>', '<span class="termin-miesto">Online · 6 pm</span>'),
    ('<h3>Úvodné stretnutie ekodediny</h3>', '<h3>Úvodní setkání ekovesnice</h3>', '<h3>Introductory meeting about the ecovillage</h3>'),
    ('Pre všetkých, ktorých zaujíma, ako spolu tvoríme ekodedinu. Odkaz na pripojenie pošleme e-mailom.',
     'Pro všechny, koho zajímá, jak spolu tvoříme ekovesnici. Setkání je ve slovenštině, odkaz na připojení pošleme e-mailem.',
     'For everyone interested in how we are building an ecovillage together. The meeting is in Slovak; we will email you the link.'),
    ('<a class="tl tl--tmave" href="komunita/#prihlaska">Prihlásiť sa</a>', '<a class="tl tl--tmave" href="../komunita/#prihlaska" hreflang="sk">Přihlásit se</a>', '<a class="tl tl--tmave" href="../komunita/#prihlaska" hreflang="sk">Sign up (page in Slovak)</a>'),
    ('<span class="vypredane-stitok">Vypredané</span>', '<span class="vypredane-stitok">Vyprodáno</span>', '<span class="vypredane-stitok">Sold out</span>'),
    ('<span class="termin">Za nami</span>', '<span class="termin">Za námi</span>', '<span class="termin">Behind us</span>'),
    ('<span class="termin-miesto">15. 12. 2026 · Bratislava, DK Lúky</span>', '<span class="termin-miesto">15. 12. 2026 · Bratislava, DK Lúky</span>', '<span class="termin-miesto">15 Dec 2026 · Bratislava, DK Lúky</span>'),
    ('<h3>Posledný šaman</h3>', '<h3>Poslední šaman</h3>', '<h3>The Last Shaman</h3>'),
    ('Vypredaná slovenská premiéra dokumentárneho filmu s&nbsp;diskusiou a&nbsp;koncertom.',
     'Vyprodaná slovenská premiéra dokumentárního filmu s&nbsp;diskusí a&nbsp;koncertem.',
     'A sold-out Slovak premiere of the documentary, with a discussion and a concert.'),
    ('<a class="tl tl--tmave" href="saman/#zaujem">Chcem premietanie v&nbsp;mojom meste</a>',
     '<a class="tl tl--tmave" href="../saman/#zaujem">Chci promítání ve svém městě</a>',
     '<a class="tl tl--tmave" href="../saman/#zaujem">I want a screening in my town</a>'),
    # Traumality · hlavná karta (stránky traumality/ a cz/traumality/; anglická nie je)
    ('src="traumality/plagat-1280.jpg" srcset="traumality/plagat-800.jpg 800w, traumality/plagat-1280.jpg 1280w"',
     'src="../traumality/plagat-1280.jpg" srcset="../traumality/plagat-800.jpg 800w, ../traumality/plagat-1280.jpg 1280w"',
     'src="../traumality/plagat-1280.jpg" srcset="../traumality/plagat-800.jpg 800w, ../traumality/plagat-1280.jpg 1280w"'),
    ('alt="Plagát filmu Traumality"', 'alt="Plakát filmu Traumality"', 'alt="Poster of the film Traumality"'),
    ('<p class="podujatie__pilier">Pripravujeme</p>', '<p class="podujatie__pilier">Připravujeme</p>', '<p class="podujatie__pilier">Coming up</p>'),
    ('<span class="termin">Február 2027</span>', '<span class="termin">Únor 2027</span>', '<span class="termin">February 2027</span>'),
    ('<span class="termin-miesto">Bratislava a&nbsp;Praha</span>', '<span class="termin-miesto">Praha a&nbsp;Bratislava</span>', '<span class="termin-miesto">Bratislava and Prague</span>'),
    ('Slovenská a&nbsp;česká premiéra filmu o&nbsp;tom, ako súvisia traumy z&nbsp;detstva s&nbsp;psychickými diagnózami. Po filme diskusia s&nbsp;odborníkmi.',
     'Česká a&nbsp;slovenská premiéra filmu o&nbsp;tom, jak souvisejí traumata z&nbsp;dětství s&nbsp;psychickými diagnózami. Po filmu diskuse s&nbsp;odborníky.',
     'The Slovak and Czech premieres of a film about how childhood trauma relates to mental health diagnoses. A discussion with experts follows.'),
    ('Zvýhodnené lístky ponúkneme ako prvým ľuďom z&nbsp;čakacej listiny.', 'Zvýhodněné vstupenky nabídneme jako prvním lidem z&nbsp;čekací listiny.', 'People on the waiting list will be the first to be offered discounted tickets.'),
    ('<a class="tl tl--hlavne" href="traumality/#zaujem">Zapísať sa na čakaciu listinu</a>',
     '<a class="tl tl--hlavne" href="traumality/#zaujem">Zapsat se na čekací listinu</a>',
     '<a class="tl tl--hlavne" href="../traumality/#zaujem" hreflang="sk">Join the waiting list (page in Slovak)</a>'),

    # ---- newsletter ----
    ('>Zostaňme prepojení.</h2>', '>Zůstaňme propojení.</h2>', '>Let’s stay connected.</h2>'),
    ('Pridajte sa k&nbsp;približne 5&nbsp;000 ľuďom.',
     'Přidejte se k&nbsp;přibližně 5&nbsp;000 lidem.',
     'Join around 5,000 people.'),
    ('Pošleme vám pozvánky na podujatia a&nbsp;novinky z&nbsp;komunity.',
     'Pošleme vám pozvánky na akce a&nbsp;novinky z&nbsp;komunity.',
     'We will send you invitations to events and news from the community.'),
    ('data-ok="Ďakujeme. Ste prihlásení na novinky Kompasu."', 'data-ok="Děkujeme. Jste přihlášeni k odběru novinek Kompasu."', 'data-ok="Thank you. You are signed up for news from Kompas."'),
    ('data-chyba="Nepodarilo sa to odoslať. Skúste to prosím o chvíľu znova alebo napíšte na michal@kompasregeneracie.sk."', 'data-chyba="Nepodařilo se to odeslat. Zkuste to prosím za chvíli znovu nebo napište na michal@kompasregeneracie.sk."', 'data-chyba="It could not be sent. Please try again in a moment or write to michal@kompasregeneracie.sk."'),
    ('data-email="Skontrolujte prosím e-mailovú adresu."', 'data-email="Zkontrolujte prosím e-mailovou adresu."', 'data-email="Please check the e-mail address."'),
    ('data-caka="Odosielam…"', 'data-caka="Odesílám…"', 'data-caka="Sending…"'),
    ('Prihlásením súhlasíte so zasielaním noviniek. Odhlásiť sa môžete kedykoľvek.', 'Přihlášením souhlasíte se zasíláním novinek. Odhlásit se můžete kdykoli.', 'By signing up you agree to receive our news. You can unsubscribe at any time.'),
    ('placeholder="vas@email.sk"', 'placeholder="vas@email.cz"', 'placeholder="you@email.com"'),
    ('>Prihlásiť sa</button>', '>Přihlásit se</button>', '>Sign up</button>'),

    # ---- štyri cesty ----
    ('Zapojiť sa môžete rôzne. Každá cesta má svoju hodnotu.', 'Zapojit se můžete různě. Každá cesta má svou hodnotu.', 'There are different ways to take part. Each one has its own value.'),
    (' Na konferenciu s&nbsp;Gaborom Matém prišlo 3&nbsp;500 ľudí.</p>', ' Na konferenci s&nbsp;Gaborem Matém přišlo 3&nbsp;500 lidí.</p>', ' The conference with Gabor Maté drew 3,500 people.</p>'),
    (' Naša skupina sa stretáva každé dva týždne, tvorí návod na komunitný život a&nbsp;hľadá pozemok.', ' Naše skupina se schází každé dva týdny, tvoří návod na komunitní život a&nbsp;hledá pozemek.', ' Our group meets every two weeks, is writing a guide to community life and is looking for land.'),
    ('<h3>Zažite</h3>', '<h3>Zažijte</h3>', '<h3>Experience</h3>'),
    ('Podujatia, filmy s&nbsp;diskusiou a&nbsp;stretnutia. Miesto, kde sa stretnú ľudia, ktorí sa pýtajú podobné otázky.',
     'Akce, filmy s&nbsp;diskusí a&nbsp;setkání. Místo, kde se potkávají lidé, kteří si kladou podobné otázky.',
     'Events, films with discussions and gatherings. A place where people who ask similar questions meet.'),
    ('<h3>Prepojte sa</h3>', '<h3>Propojte se</h3>', '<h3>Connect</h3>'),
    ('Nikto by nemal byť na život sám. Kedysi mal každý okolo seba celú dedinu. Dnes máme stovky kontaktov v&nbsp;mobile, a&nbsp;pritom nám často chýbajú ľudia nablízku. Mapa prepojenia, ktorú tvoríme v&nbsp;spolupráci so Spolužijeme, vám pomôže takú dedinu nájsť znova: ľudí vo vašom okolí, spoločné stretnutia, tipy, kam s&nbsp;deťmi, aj lokálnych farmárov. Od obrazovky k&nbsp;stretnutiu naživo.',
     'Nikdo by neměl být na život sám. Kdysi měl každý kolem sebe celou vesnici. Dnes máme stovky kontaktů v&nbsp;mobilu, a&nbsp;přitom nám často chybí lidé nablízku. Mapa prepojenia, kterou tvoříme ve spolupráci se Spolužijeme, vám pomůže takovou vesnici najít znovu: lidi ve vašem okolí, společná setkání, tipy, kam s&nbsp;dětmi, i&nbsp;místní farmáře. Od obrazovky k&nbsp;setkání naživo.',
     'No one should have to face life alone. Everyone used to have a whole village around them. Today we have hundreds of contacts in our phones, yet we often lack people nearby. Mapa prepojenia, which we are building together with Spolužijeme, helps you find that kind of village again: people near you, shared gatherings, tips for days out with children, and local farmers. From the screen to meeting in person.'),
    ('<span class="cip">Zatiaľ na pozvanie</span>', '<span class="cip">Zatím na pozvání</span>', '<span class="cip">Invitation only for now</span>'),
    ('>Chcem pozvánku</a>', '>Chci pozvánku</a>', '>I want an invitation</a>'),
    ('<h3>Vzdelávajte sa</h3>', '<h3>Vzdělávejte se</h3>', '<h3>Learn</h3>'),
    ('Kurzy a&nbsp;stretnutia, na ktorých sa naučíte lepšie rozumieť sebe, svojmu telu aj ľuďom okolo seba.', 'Kurzy a&nbsp;setkání, na kterých se naučíte lépe rozumět sobě, svému tělu i&nbsp;lidem kolem sebe.', 'Courses and gatherings where you learn to understand yourself, your body and the people around you better.'),
    ('Telo ako kompas s&nbsp;Dorothe Trassl', 'Tělo jako kompas s&nbsp;Dorothe Trassl', 'Body as a Compass with Dorothe Trassl'),
    ('<h3>Žite to</h3>', '<h3>Žijte to</h3>', '<h3>Live it</h3>'),
    ('Ekodedina a&nbsp;ekokomunitné bývanie. Pre tých, ktorých zaujíma spoločný život, či už v&nbsp;ekodedine chcú bývať, alebo chcú najprv zistiť, ako to funguje.',
     'Ekovesnice a&nbsp;ekokomunitní bydlení. Pro ty, koho zajímá společný život, ať už v&nbsp;ekovesnici chtějí bydlet, nebo chtějí nejdřív zjistit, jak to funguje.',
     'The ecovillage and eco-community living. For those interested in living together, whether they want to live in the ecovillage or first want to find out how it works.'),
    ('Cesta k&nbsp;ekodedine</a>', 'Cesta k&nbsp;ekovesnici</a>', 'The path to the ecovillage</a>'),

    # ---- oheň, výsledky ----
    ('<p class="stitok">Vieme zhromaždiť ľudí</p>', '<p class="stitok">Umíme shromáždit lidi</p>', '<p class="stitok">We bring people together</p>'),
    ('Ľudia sa odjakživa stretávali pri ohni. Odtiaľ pochádzajú všetky podujatia.',
     'Lidé se odjakživa scházeli u&nbsp;ohně. Odtud pocházejí všechna setkání.',
     'People have always gathered around the fire. That is where every event began.'),
    ('K&nbsp;tomuto pôvodu sa vraciame. Na našich podujatiach si odnesiete inšpiráciu pre zdravší a&nbsp;naplnenejší život a&nbsp;stretnete ľudí, ktorí hľadajú to isté.',
     'K&nbsp;tomuto původu se vracíme. Na našich akcích si odnesete inspiraci pro zdravější a&nbsp;naplněnější život a&nbsp;potkáte lidi, kteří hledají totéž.',
     'We return to that origin. At our events you take home inspiration for a healthier, more fulfilling life and meet people who are looking for the same.'),
    ('<dd>ľudí na konferencii s&nbsp;Gaborom Matém</dd>', '<dd>lidí na konferenci s&nbsp;Gaborem Matém</dd>', '<dd>people at the conference with Gabor Maté</dd>'),
    ('<dd>ľudí číta náš newsletter</dd>', '<dd>lidí čte náš newsletter</dd>', '<dd>people read our newsletter</dd>'),
    ('<dd>ľudí na filmovom turné Grof a&nbsp;Civilizácia</dd>', '<dd>lidí na filmovém turné Grof a&nbsp;Civilizace</dd>', '<dd>people on the Grof and Civilizace film tour</dd>'),
    ('<dd>ročníkov festivalu o&nbsp;vzťahoch</dd>', '<dd>ročníků festivalu o&nbsp;vztazích</dd>', '<dd>editions of a festival about relationships</dd>'),
    ('<dt class="cislo">3&nbsp;500</dt>', '<dt class="cislo">3&nbsp;500</dt>', '<dt class="cislo">3,500</dt>'),
    ('<dt class="cislo">~5&nbsp;000</dt>', '<dt class="cislo">~5&nbsp;000</dt>', '<dt class="cislo">~5,000</dt>'),
    ('alt="Plná sála na konferencii s Gaborom Matém, september 2024"', 'alt="Plný sál na konferenci s Gaborem Matém, září 2024"', 'alt="A full hall at the conference with Gabor Maté, September 2024"'),
    ('<p class="stitok">September 2024</p>', '<p class="stitok">Září 2024</p>', '<p class="stitok">September 2024</p>'),
    ('<span class="cislo cislo--velke">3 500</span>', '<span class="cislo cislo--velke">3 500</span>', '<span class="cislo cislo--velke">3,500</span>'),
    ('ľudí na jednej konferencii', 'lidí na jedné konferenci', 'people at a single conference'),
    ('<span class="cislo cislo--male">1 800</span>', '<span class="cislo cislo--male">1 800</span>', '<span class="cislo cislo--male">1,800</span>'),
    ('<span class="cislo cislo--male">1 700</span>', '<span class="cislo cislo--male">1 700</span>', '<span class="cislo cislo--male">1,700</span>'),
    ('<span>v sále</span>', '<span>v sále</span>', '<span>in the hall</span>'),
    ('Trauma, choroby a&nbsp;liečenie v&nbsp;toxickej kultúre', 'Trauma, nemoci a&nbsp;léčení v&nbsp;toxické kultuře', 'Trauma, illness and healing in a toxic culture'),
    ('Jedno z&nbsp;najväčších podujatí o&nbsp;duševnom zdraví na Slovensku. Hlavným hosťom bol Gabor Maté. Hovorilo sa o&nbsp;tom, ako trauma a&nbsp;stres ovplyvňujú naše zdravie, vzťahy aj spoločnosť.',
     'Jedna z&nbsp;největších akcí o&nbsp;duševním zdraví na Slovensku. Hlavním hostem byl Gabor Maté. Mluvilo se o&nbsp;tom, jak trauma a&nbsp;stres ovlivňují naše zdraví, vztahy i&nbsp;společnost.',
     'One of the largest mental health events in Slovakia. Gabor Maté was the main guest. The talks explored how trauma and stress shape our health, our relationships and society.'),
    ('alt="Gabor Maté na pódiu"', 'alt="Gabor Maté na pódiu"', 'alt="Gabor Maté on stage"'),
    ('alt="Gabor Maté medzi ľuďmi v publiku"', 'alt="Gabor Maté mezi lidmi v publiku"', 'alt="Gabor Maté among people in the audience"'),
    ('alt="Atmosféra v sále"', 'alt="Atmosféra v sále"', 'alt="The atmosphere in the hall"'),
    ('Ďalšie podujatia, ktoré sme pripravili', 'Další akce, které jsme připravili', 'Other events we have organised'),
    ('aria-label="Ďalšie podujatia"', 'aria-label="Další akce"', 'aria-label="Other events"'),
    ('alt="Premietanie filmu o Stanislavovi Grofovi"', 'alt="Promítání filmu o Stanislavu Grofovi"', 'alt="Screening of the film about Stanislav Grof"'),
    ('<h3>Grof a&nbsp;Civilizácia</h3>', '<h3>Grof a&nbsp;Civilizace</h3>', '<h3>Grof and Civilizace</h3>'),
    ('Turné s&nbsp;filmom o&nbsp;životnom diele Stanislava Grofa a&nbsp;s&nbsp;filmom Civilizácia Petra Horkého a&nbsp;egyptológa Miroslava Bártu. Prednášky a&nbsp;diskusie s&nbsp;tvorcom, spolu okolo 800 ľudí.',
     'Turné s&nbsp;filmem o&nbsp;celoživotním díle Stanislava Grofa a&nbsp;s&nbsp;filmem Civilizace Petra Horkého a&nbsp;egyptologa Miroslava Bárty. Přednášky a&nbsp;diskuse s&nbsp;tvůrcem, celkem kolem 800 lidí.',
     "A tour with a film about Stanislav Grof's life's work and the film Civilizace by Petr Horký and Egyptologist Miroslav Bárta. Talks and discussions with the filmmaker, around 800 people in total."),
    ('alt="Viliam Poltikovič, Michal Marguš, Alma Indira a Natália Puklušová, podujatie Smrť ako brána"', 'alt="Viliam Poltikovič, Michal Marguš, Alma Indira a Natália Puklušová, akce Smrť ako brána"', 'alt="Viliam Poltikovič, Michal Marguš, Alma Indira and Natália Puklušová, the event Death as a Gateway"'),
    ('<h3>Nový prístup k&nbsp;smrti</h3>', '<h3>Nový přístup ke smrti</h3>', '<h3>A new approach to death</h3>'),
    ('Premietania filmu Viliama Poltikoviča o&nbsp;téme, ktorej sa bežne vyhýbame. Prišlo okolo 400 ľudí.',
     'Promítání filmu Viliama Poltikoviče o&nbsp;tématu, kterému se běžně vyhýbáme. Přišlo kolem 400 lidí.',
     "Screenings of Viliam Poltikovič's film about a subject we usually avoid. Around 400 people came."),
    ('alt="Hosť z kmeňa Huni Kuin v čelenke z pier"', 'alt="Host z kmene Huni Kuin v čelence z peří"', 'alt="A guest from the Huni Kuin people in a feather headdress"'),
    ('<h3>Návšteva z&nbsp;Brazílie</h3>', '<h3>Návštěva z&nbsp;Brazílie</h3>', '<h3>Visitors from Brazil</h3>'),
    ('Film o&nbsp;návrate kmeňa Huni Kuin k&nbsp;pôvodnej kultúre a&nbsp;prednášky odborníkov z&nbsp;Česka a&nbsp;Slovenska. Hostili sme aj Cacique Álvara Tukana.',
     'Film o&nbsp;návratu kmene Huni Kuin k&nbsp;původní kultuře a&nbsp;přednášky odborníků z&nbsp;Česka a&nbsp;Slovenska. Hostili jsme i&nbsp;Cacique Álvara Tukana.',
     'A film about the Huni Kuin people returning to their original culture, with talks by experts from the Czech Republic and Slovakia. We also hosted Cacique Álvaro Tukano.'),
    ('alt="Účastníci desaťdňového kempu Klimatická dielňa"', 'alt="Účastníci desetidenního kempu Klimatická dielňa"', 'alt="Participants of a ten-day camp Klimatická dielňa"'),
    ('<h3>Desaťdňové kempy</h3>', '<h3>Desetidenní kempy</h3>', '<h3>Ten-day camps</h3>'),
    ('Desať dní spolu a&nbsp;jedna otázka: ako tvoriť udržateľnú spoločnosť.',
     'Deset dní spolu a&nbsp;jedna otázka: jak tvořit udržitelnou společnost.',
     'Ten days together and one question: how to build a sustainable society.'),
    ('alt="Festival o mužsko-ženských vzťahoch"', 'alt="Festival o mužsko-ženských vztazích"', 'alt="Festival about relationships between men and women"'),
    ('<h3>Päť ročníkov festivalu</h3>', '<h3>Pět ročníků festivalu</h3>', '<h3>Five festival editions</h3>'),
    ('Festival venovaný liečeniu mužsko-ženských vzťahov sme pripravili päťkrát.',
     'Festival věnovaný léčení mužsko-ženských vztahů jsme připravili pětkrát.',
     'We have organised a festival dedicated to healing relationships between men and women five times.'),
    ('<h3>Hovoriť môže každý</h3>', '<h3>Mluvit může každý</h3>', '<h3>Everyone can speak</h3>'),
    ('Na našich podujatiach dávame slovo aj publiku. Po programe nasleduje diskusia. Môžete sa pýtať alebo sa podeliť o&nbsp;svoj pohľad. Aj len počúvať je v&nbsp;poriadku.',
     'Na našich akcích dáváme slovo i&nbsp;publiku. Po programu následuje diskuse. Můžete se ptát nebo se podělit o&nbsp;svůj pohled. I&nbsp;jen poslouchat je v&nbsp;pořádku.',
     'At our events the audience has a voice too. The programme is followed by a discussion. You can ask questions or share your view. Just listening is fine too.'),
    ('Pre tých, ktorí chcú ísť ďalej, pripravujeme nadväzujúci program.',
     'Pro ty, kdo chtějí jít dál, připravujeme navazující program.',
     'For those who want to go further, we are preparing a follow-up programme.'),

    # ---- ekodedina ----
    ('<h2 id="n-ekodedina">Tvoríme ekodedinu.</h2>', '<h2 id="n-ekodedina">Tvoříme ekovesnici.</h2>', '<h2 id="n-ekodedina">We are building an ecovillage.</h2>'),
    ('Túto víziu viacerí nosíme skoro desať rokov, od založenia spolku Kruh Zeme, z&nbsp;ktorého neskôr vyrástol Kompas Regenerácie. Vieme, že spoločné veci sa často rozpadnú a&nbsp;každý si nakoniec ide svoje.',
     'Tuto vizi nás více nese skoro deset let, od založení spolku Kruh Zeme, ze kterého později vyrostl Kompas Regenerácie. Víme, že společné věci se často rozpadnou a&nbsp;každý si nakonec jde po svém.',
     'Several of us have carried this vision for almost ten years, since the Kruh Zeme association was founded, which later grew into Kompas Regenerácie. We know that shared projects often fall apart and everyone ends up going their own way.'),
    ('Preto tvoríme komunitný blueprint: návod od A&nbsp;po Z, ako komunitu založiť a&nbsp;udržať pri živote.',
     'Proto tvoříme komunitní blueprint: návod od A&nbsp;do Z, jak komunitu založit a&nbsp;udržet při životě.',
     'That is why we are creating a community blueprint: an A-to-Z guide to founding a community and keeping it alive.'),
    ('Projekt povstal z&nbsp;popola, keď Michala kontaktovala Frederika a&nbsp;spolu sa do toho znova pustili. Dva mesiace sme projekt pripravovali a&nbsp;15.&nbsp;mája 2026 sme urobili prvý verejný workshop. Na ňom vznikla skupina, ktorá sa odvtedy nerozišla.',
     'Projekt povstal z&nbsp;popela, když Michala kontaktovala Frederika a&nbsp;spolu se do toho znovu pustili. Dva měsíce jsme projekt připravovali a&nbsp;15.&nbsp;května 2026 jsme udělali první veřejný workshop. Na něm vznikla skupina, která se od té doby nerozešla.',
     'The project rose from the ashes when Frederika contacted Michal and the two of them took it up again. We spent two months preparing the project, and on 15 May 2026 we held the first public workshop. The group formed there and has stayed together ever since.'),
    ('„Konečne tu niekto realizuje sen, ktorý mám už dlho.“', '„Konečně tu někdo uskutečňuje sen, který mám už dlouho.“', '“Finally someone here is making real a dream I have had for a long time.”'),
    ('<footer>Matej, člen skupiny</footer>', '<footer>Matej, člen skupiny</footer>', '<footer>Matej, group member</footer>'),
    ('aria-label="Cesta k ekodedine po fázach"', 'aria-label="Cesta k ekovesnici po fázích"', 'aria-label="The path to the ecovillage, phase by phase"'),
    ('<span class="cesta__tu">Tu sme</span>', '<span class="cesta__tu">Tady jsme</span>', '<span class="cesta__tu">We are here</span>'),
    ('<strong>Základ skupiny</strong><span>Od mája 2026: tri workshopy, skupina a&nbsp;prvé kapitoly blueprintu.</span>',
     '<strong>Základ skupiny</strong><span>Od května 2026: tři workshopy, skupina a&nbsp;první kapitoly blueprintu.</span>',
     '<strong>Forming the group</strong><span>Since May 2026: three workshops, the group and the first chapters of the blueprint.</span>'),
    ('<strong>Blueprint a&nbsp;vzdelávanie</strong><span>Zima 2026/27: dopisujeme návod a&nbsp;pripravujeme vzdelávanie na jar 2027.</span>',
     '<strong>Blueprint a&nbsp;vzdělávání</strong><span>Zima 2026/27: dopisujeme návod a&nbsp;připravujeme vzdělávání na jaro 2027.</span>',
     '<strong>Blueprint and learning</strong><span>Winter 2026/27: finishing the guide and preparing learning for spring 2027.</span>'),
    ('<strong>Pozemok</strong><span>Do roka: kúpa pozemku podľa kritérií z&nbsp;blueprintu. Financujú ho členovia cez úvery a&nbsp;podiely.</span>',
     '<strong>Pozemek</strong><span>Do roka: koupě pozemku podle kritérií z&nbsp;blueprintu. Financují ho členové přes úvěry a&nbsp;podíly.</span>',
     '<strong>Land</strong><span>Within a year: buying land that meets the blueprint criteria, financed by members through loans and shares.</span>'),
    ('<a class="odkaz" href="komunita/">Celá cesta až po otvorenú dedinu je na stránke Komunita</a>',
     '<a class="odkaz" href="../komunita/" hreflang="sk">Celá cesta až k&nbsp;otevřené vesnici je na stránce Komunita (slovensky)</a>',
     '<a class="odkaz" href="../komunita/" hreflang="sk">The full path to an open village is on the Community page (in Slovak)</a>'),
    ('<h3>Chcete sa dozvedieť viac?</h3>', '<h3>Chcete se dozvědět víc?</h3>', '<h3>Want to find out more?</h3>'),
    ('Raz za mesiac robíme úvodný call. Spoznáte nás, dozviete sa, ako projekt funguje, a&nbsp;až potom sa rozhodnete, či sa zapojíte.',
     'Jednou měsíčně děláme úvodní call. Poznáte nás, dozvíte se, jak projekt funguje, a&nbsp;teprve potom se rozhodnete, zda se zapojíte.',
     'Once a month we hold an introductory call. You get to know us, learn how the project works, and only then decide whether to join.'),
    ('Kto sa zapojí, daruje projektu približne hodinu týždenne. Prácu si medzi sebou delíme.',
     'Kdo se zapojí, daruje projektu přibližně hodinu týdně. Práci si mezi sebou dělíme.',
     'Those who join give the project about an hour a week. We share the work among ourselves.'),
    ('Prihlásiť sa na úvodný call', 'Přihlásit se na úvodní call', 'Sign up for the introductory call'),
    ('Poslať tip na pozemok', 'Poslat tip na pozemek', 'Suggest a piece of land'),
    ('<p class="stitok">Komunitný blueprint</p>', '<p class="stitok">Komunitní blueprint</p>', '<p class="stitok">Community blueprint</p>'),
    ('<h3>Návod, ako postaviť komunitu aj dobrý život</h3>', '<h3>Návod, jak postavit komunitu i&nbsp;dobrý život</h3>', '<h3>A guide to building a community and a good life</h3>'),
    ('Pol roka sa stretávame každé dva týždne a&nbsp;zakaždým prejdeme jednu tému. Na vzdelávacie stretnutia môžete prísť, aj keď do ekodediny nepôjdete.',
     'Půl roku se scházíme každé dva týdny a&nbsp;pokaždé projdeme jedno téma. Na vzdělávací setkání můžete přijít, i&nbsp;když do ekovesnice nepůjdete.',
     'For six months we meet every two weeks and cover one topic each time. You can come to the learning sessions even if you do not plan to move to the ecovillage.'),
    ('<li>Pôda a&nbsp;jej dizajn</li>', '<li>Půda a&nbsp;její design</li>', '<li>Soil and its design</li>'),
    ('<li>Slama, hlina, konopný betón, drevostavby</li>', '<li>Sláma, hlína, konopný beton, dřevostavby</li>', '<li>Straw, clay, hempcrete, timber buildings</li>'),
    ('<li>Sociokracia, holokracia, konsent</li>', '<li>Sociokracie, holokracie, konsent</li>', '<li>Sociocracy, holacracy, consent</li>'),
    ('<li>Vzťahy a&nbsp;riešenie konfliktov</li>', '<li>Vztahy a&nbsp;řešení konfliktů</li>', '<li>Relationships and conflict resolution</li>'),
    ('<li>Sebestačnosť v&nbsp;potravinách, energii a&nbsp;financiách</li>', '<li>Soběstačnost v&nbsp;potravinách, energii a&nbsp;financích</li>', '<li>Self-sufficiency in food, energy and finances</li>'),
    ('<li>Biznis plán</li>', '<li>Byznys plán</li>', '<li>Business plan</li>'),
    ('Prísť na vzdelávacie stretnutie', 'Přijít na vzdělávací setkání', 'Come to a learning session'),

    # ---- vízia ----
    ('<p class="stitok">Prečo to robíme</p>', '<p class="stitok">Proč to děláme</p>', '<p class="stitok">Why we do this</p>'),
    ('Kompas ukazuje smer. Regenerácia je obnova.', 'Kompas ukazuje směr. Regenerace je obnova.', 'A compass shows the way. Regeneration means renewal.'),
    ('V&nbsp;dnešnom šume je ľahké stratiť smer. Kompas pomáha zorientovať sa: v&nbsp;sebe, vo vzťahoch aj vo svete okolo nás.',
     'V&nbsp;dnešním šumu je snadné ztratit směr. Kompas pomáhá se zorientovat: v&nbsp;sobě, ve vztazích i&nbsp;ve světě kolem nás.',
     "In today's noise it is easy to lose your way. A compass helps you find your bearings: within yourself, in your relationships and in the world around us."),
    ('Regenerácia znamená obnovu. Vnútornú, keď si človek oddýchne od stresu a&nbsp;začne žiť plnšie. Aj vonkajšiu, keď sa obnovujú vzťahy medzi ľuďmi, komunity a&nbsp;príroda, z&nbsp;ktorej žijeme. Nestačí len menej škodiť. Regenerácia znamená zanechať ľudí, komunity aj krajinu zdravšie, než sme ich našli.',
     'Regenerace znamená obnovu. Vnitřní, když si člověk odpočine od stresu a&nbsp;začne žít plněji. I&nbsp;vnější, když se obnovují vztahy mezi lidmi, komunity a&nbsp;příroda, ze které žijeme. Nestačí jen méně škodit. Regenerace znamená zanechat lidi, komunity i&nbsp;krajinu zdravější, než jsme je našli.',
     'Regeneration means renewal. Inner renewal, when you rest from stress and begin to live more fully. And outer renewal, when relationships between people, communities and the nature we live from are restored. Doing less harm is not enough. Regeneration means leaving people, communities and the land healthier than we found them.'),
    ('V&nbsp;lese spolupracujú stromy, huby aj pôda a&nbsp;každý má svoju úlohu. Aj človek sa ako druh udržal vďaka tomu, že vedel spolupracovať a&nbsp;starať sa o&nbsp;druhých. Táto schopnosť v&nbsp;nás stále je, len ju dnešný spôsob života často prekrýva. Keď jej dáme priestor, ľudia zvládnu spolu viac, než by čakali.',
     'V&nbsp;lese spolupracují stromy, houby i&nbsp;půda a&nbsp;každý má svou roli. I&nbsp;člověk se jako druh udržel díky tomu, že uměl spolupracovat a&nbsp;starat se o&nbsp;druhé. Tato schopnost v&nbsp;nás pořád je, jen ji dnešní způsob života často překrývá. Když jí dáme prostor, lidé zvládnou společně víc, než by čekali.',
     'In a forest, trees, fungi and soil work together, and each has its role. Humans, too, survived as a species because we knew how to cooperate and care for one another. That ability is still in us, though today’s way of life often covers it up. When we give it room, people can do more together than they would expect.'),
    ('>Nemusíme mať všetky odpovede.</h2>', '>Nemusíme mít všechny odpovědi.</h2>', '>We don’t need to have all the answers.</h2>'),
    ('Stačí sa stretávať a&nbsp;robiť prvé kroky.', 'Stačí se potkávat a&nbsp;dělat první kroky.', 'It is enough to meet and take the first steps.'),
    ('Slovensko má na to unikátnu príležitosť. Sme moderná krajina a&nbsp;pritom skoro každý z&nbsp;nás má len generáciu či dve dozadu zážitok dediny a&nbsp;komunity.',
     'Slovensko má k&nbsp;tomu jedinečnou příležitost. Jsme moderní země, a&nbsp;přitom skoro každý z&nbsp;nás má jen generaci či dvě zpátky zkušenost vesnice a&nbsp;komunity.',
     'Slovakia has a unique opportunity here. We are a modern country, yet almost all of us are only a generation or two away from life in a village and a community.'),

    # ---- ľudia ----
    ('<p class="stitok">Ľudia za Kompasom</p>', '<p class="stitok">Lidé za Kompasem</p>', '<p class="stitok">The people behind Kompas</p>'),
    ('<h2 id="n-ludia">Kto za tým stojí</h2>', '<h2 id="n-ludia">Kdo za tím stojí</h2>', '<h2 id="n-ludia">Who is behind it</h2>'),
    ('alt="Michal Marguš, zakladateľ Kompasu Regenerácie"', 'alt="Michal Marguš, zakladatel Kompasu Regenerácie"', 'alt="Michal Marguš, founder of Kompas Regenerácie"'),
    ('<p class="stitok">Zakladateľ</p>', '<p class="stitok">Zakladatel</p>', '<p class="stitok">Founder</p>'),
    ('Iniciatívu založil spolu s&nbsp;priateľmi, najprv pod menom Kruh Zeme. Neskôr z&nbsp;nej vyrástol Kompas Regenerácie ako pokračovanie vízie sveta, v&nbsp;ktorom nikto nie je sám, keď potrebuje druhého, a&nbsp;v&nbsp;ktorom žijeme v&nbsp;súlade s&nbsp;prírodou. Organizuje podujatia aj vzdelávanie. Žil v&nbsp;štyroch komunitách. Dnes je navigátorom posádky, ktorá spolu tvorí ekodedinu.',
     'Iniciativu založil spolu s&nbsp;přáteli, nejprve pod jménem Kruh Zeme. Později z&nbsp;ní vyrostl Kompas Regenerácie jako pokračování vize světa, ve kterém nikdo není sám, když potřebuje druhého, a&nbsp;ve kterém žijeme v&nbsp;souladu s&nbsp;přírodou. Organizuje akce i&nbsp;vzdělávání. Žil ve čtyřech komunitách. Dnes je navigátorem posádky, která společně tvoří ekovesnici.',
     'He founded the initiative together with friends, first under the name Kruh Zeme. Later it grew into Kompas Regenerácie, carrying on the vision of a world where nobody is alone when they need someone, and where we live in harmony with nature. He organises events and learning. He has lived in four communities. Today he is the navigator of the crew building the ecovillage together.'),
    ('„Zažil som to v&nbsp;prvých komunitách svojho života. Boli sme v&nbsp;prírode, nikto sa nikam neponáhľal. Jedlo pre desať ľudí vyšlo na pár eur a&nbsp;varilo sa na dreve. Keď zo života zmizne to, čo nám robí stres, začne sa v&nbsp;človeku prebúdzať láskavosť, talent a&nbsp;chuť spolupracovať.“',
     '„Zažil jsem to v&nbsp;prvních komunitách svého života. Byli jsme v&nbsp;přírodě, nikdo nikam nespěchal. Jídlo pro deset lidí vyšlo na pár eur a&nbsp;vařilo se na dřevě. Když ze života zmizí to, co nám působí stres, začne se v&nbsp;člověku probouzet laskavost, talent a&nbsp;chuť spolupracovat.“',
     '“I experienced it in the first communities of my life. We were out in nature and nobody was in a hurry. Food for ten people cost a few euros and was cooked over a wood fire. When the things that stress us disappear from life, kindness, talent and the wish to cooperate begin to wake up in a person.”'),
    ('Viac ako desať rokov mení veci aj mimo sál. Pomáhal založiť iniciatívy Deti nepočkajú, ktorá zastavila novelu obmedzujúcu inovácie zdola v&nbsp;školstve, Nestrácajme čas, ktorá priniesla prvú klimatickú petíciu adresovanú vláde, a&nbsp;Stredoeurópske medzináboženské fórum.',
     'Více než deset let mění věci i&nbsp;mimo sály. Pomáhal založit iniciativy Deti nepočkajú, která zastavila novelu omezující inovace zdola ve školství, Nestrácajme čas, která přinesla první klimatickou petici adresovanou vládě, a&nbsp;Středoevropské mezináboženské fórum.',
     'For more than ten years he has been changing things outside the lecture halls too. He helped found the initiatives Deti nepočkajú, which stopped an amendment restricting grassroots innovation in schools, Nestrácajme čas, which brought the first climate petition addressed to the government, and the Central European Interfaith Forum.'),
    ('<h3>Ľudia, ktorí tvoria ekodedinu</h3>', '<h3>Lidé, kteří tvoří ekovesnici</h3>', '<h3>The people building the ecovillage</h3>'),
    ('aria-label="Fotka: ', 'aria-label="Fotka: ', 'aria-label="Photo: ', 6),
    ('<strong>Frederika</strong><span>Duša posádky. Posiela linky na cally a&nbsp;stráži, aby nikto nevypadol z&nbsp;paluby.</span>', '<strong>Frederika</strong><span>Duše posádky. Posílá odkazy na cally a&nbsp;hlídá, aby nikdo nevypadl z&nbsp;paluby.</span>', '<strong>Frederika</strong><span>Soul of the crew. She sends the links for our calls and makes sure nobody falls overboard.</span>'),
    ('<strong>Milan</strong><span>Lodný inžinier. Ide do hĺbky a&nbsp;detailu, pripravil viacero tém aj pozemkovú a&nbsp;potravinovú kalkulačku.</span>', '<strong>Milan</strong><span>Lodní inženýr. Jde do hloubky a&nbsp;detailu, připravil několik témat i&nbsp;pozemkovou a&nbsp;potravinovou kalkulačku.</span>', '<strong>Milan</strong><span>Ship’s engineer. He goes deep into the detail and has prepared several topics, plus the land and food calculators.</span>'),
    ('<h3>S&nbsp;kým spolupracujeme</h3>', '<h3>S&nbsp;kým spolupracujeme</h3>', '<h3>Who we work with</h3>'),
    ('<span>Hlavný hosť konferencie a&nbsp;online večera o&nbsp;ADHD</span>', '<span>Hlavní host konference a&nbsp;online večera o&nbsp;ADHD</span>', '<span>Main guest of the conference and the online evening on ADHD</span>'),
    ('<span>Lektorka kurzu Telo ako kompas</span>', '<span>Lektorka kurzu Tělo jako kompas</span>', '<span>Teacher of the Body as a Compass course</span>'),
    ('<span>Praktik Compassionate Inquiry</span>', '<span>Praktik Compassionate Inquiry</span>', '<span>Compassionate Inquiry practitioner</span>'),
    ('<span>Adiktologička, spoluzakladateľka Českej psychedelickej spoločnosti</span>', '<span>Adiktoložka, spoluzakladatelka České psychedelické společnosti</span>', '<span>Addictologist, co-founder of the Czech Psychedelic Society</span>'),

    # ---- kontakt ----
    ('<h2 id="n-spojme">Napíšte nám</h2>', '<h2 id="n-spojme">Napište nám</h2>', '<h2 id="n-spojme">Write to us</h2>'),
    ('Máte otázku, chcete sa zapojiť alebo nám poslať tip na pozemok? Napíšte nám pár viet.',
     'Máte otázku, chcete se zapojit nebo nám poslat tip na pozemek? Napište nám pár vět.',
     'Do you have a question, want to get involved or know of a piece of land? Write us a few lines.'),
    ('<h3>Podporte nás</h3>', '<h3>Podpořte nás</h3>', '<h3>Support us</h3>'),
    ('Podporiť nás môžete aj dvoma percentami z&nbsp;dane. Nič vás to nestojí a&nbsp;pomôže to ďalším podujatiam.',
     'Na Slovensku nás můžete podpořit i&nbsp;dvěma procenty z&nbsp;daně. Nic vás to nestojí a&nbsp;pomůže to dalším akcím.',
     'If you pay tax in Slovakia, you can support us with 2% of your income tax. It costs you nothing and helps future events.'),
    ('Ako darovať 2&nbsp;%', 'Jak darovat 2&nbsp;%', 'How to give 2%'),
    ('data-sprava="Formulár ešte pripájame. Napíšte nám prosím na michal@kompasregeneracie.sk."',
     'data-sprava="Formulář ještě připojujeme. Napište nám prosím na michal@kompasregeneracie.sk."',
     'data-sprava="We are still connecting this form. Please write to us at michal@kompasregeneracie.sk."'),
    ('<label for="f-meno">Meno</label>', '<label for="f-meno">Jméno</label>', '<label for="f-meno">Name</label>'),
    ('<label for="f-sprava">Správa</label>', '<label for="f-sprava">Zpráva</label>', '<label for="f-sprava">Message</label>'),
    ('Chcem dostávať newsletter Kompasu Regenerácie.', 'Chci dostávat newsletter Kompasu Regenerácie.', 'I would like to receive the Kompas Regenerácie newsletter.'),
    ('Údaje použijeme len na odpoveď a&nbsp;newsletter, ak ste ho zaškrtli.', 'Údaje použijeme jen na odpověď a&nbsp;newsletter, pokud jste ho zaškrtli.', 'We will only use your details to reply and, if you ticked it, for the newsletter.'),
    ('">Ochrana súkromia</a>', '">Ochrana soukromí</a>', '">Privacy policy</a>', 3),
    ('>Odoslať</button>', '>Odeslat</button>', '>Send</button>'),

    # ---- pätička ----
    ('Smerom k&nbsp;regeneratívnej budúcnosti a&nbsp;vnútornej rovnováhe.', 'Směrem k&nbsp;regenerativní budoucnosti a&nbsp;vnitřní rovnováze.', 'Towards a regenerative future and inner balance.'),
    ('Podhubie na tejto stránke vyrastie pri každej návšteve trochu inak, ako v&nbsp;<a class="vstup-les" data-pod-povrch href="pod-povrchom/">lese</a>.',
     'Podhoubí na této stránce vyroste při každé návštěvě trochu jinak, jako v&nbsp;<a class="vstup-les" data-pod-povrch href="../pod-povrchom/">lese</a>.',
     'The mycelium on this page grows a little differently with every visit, just like in a forest.'),
    ('Kompas Regenerácie je projekt občianskeho združenia Kruh Zeme, IČO 53772270, J.&nbsp;Bánika 1990/14, 960&nbsp;01 Zvolen.',
     'Kompas Regenerácie je projekt občanského sdružení Kruh Zeme (Slovensko), IČO 53772270, J.&nbsp;Bánika 1990/14, 960&nbsp;01 Zvolen.',
     'Kompas Regenerácie is a project of the civic association Kruh Zeme (Slovakia), company ID 53772270, J. Bánika 1990/14, 960 01 Zvolen.'),
    ('<p class="paticka__hranice">Naše podujatia, kurzy a&nbsp;komunita sú priestor na inšpiráciu, učenie a&nbsp;stretnutia. Nie sú terapiou ani náhradou odbornej pomoci. Ak prežívate náročné obdobie, obráťte sa na psychológa alebo lekára. V&nbsp;kríze volajte Linku dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop).</p>',
     '<p class="paticka__hranice">Naše akce, kurzy a&nbsp;komunita jsou prostorem pro inspiraci, učení a&nbsp;setkávání. Nejsou terapií ani náhradou odborné pomoci. Pokud procházíte náročným obdobím, obraťte se na psychologa nebo lékaře. V&nbsp;krizi volejte Linku první psychické pomoci <a href="tel:116123">116&nbsp;123</a>.</p>',
     '<p class="paticka__hranice">Our events, courses and community are a space for inspiration, learning and meeting. They are not therapy or a substitute for professional help. If you are going through a hard time, please contact a psychologist or doctor. In a crisis, call your local emergency or crisis line (in Slovakia: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a>, nonstop).</p>'),
    ('aria-label="Ďalšie stránky"', 'aria-label="Další stránky"', 'aria-label="More pages"'),
    ('Záznam konferencie s&nbsp;Gaborom Matém', 'Záznam konference s&nbsp;Gaborem Matém', 'Recording of the conference with Gabor Maté'),
    ('">Podporte nás</a>', '">Podpořte nás</a>', '">Support us</a>'),
    ('Pre firmy a&nbsp;partnerov', 'Pro firmy a&nbsp;partnery', 'For companies and partners'),
    ('aria-label="Právne informácie"', 'aria-label="Právní informace"', 'aria-label="Legal information"'),
    ('>Obchodné podmienky<', '>Obchodní podmínky<', '>Terms and conditions<'),
    ('>Reklamačný poriadok<', '>Reklamační řád<', '>Complaints policy<'),
]

JAZYKY_SK = '<!--JAZYKY--><nav class="jazyky" aria-label="Jazyk"><a href="./" lang="sk" hreflang="sk" aria-current="page">SK</a><a href="cz/" lang="cs" hreflang="cs">CZ</a><a href="en/" lang="en" hreflang="en">EN</a></nav><!--/JAZYKY-->'
JAZYKY = {
    'cz': '<!--JAZYKY--><nav class="jazyky" aria-label="Jazyk"><a href="../" lang="sk" hreflang="sk">SK</a><a href="./" lang="cs" hreflang="cs" aria-current="page">CZ</a><a href="../en/" lang="en" hreflang="en">EN</a></nav><!--/JAZYKY-->',
    'en': '<!--JAZYKY--><nav class="jazyky" aria-label="Jazyk"><a href="../" lang="sk" hreflang="sk">SK</a><a href="../cz/" lang="cs" hreflang="cs">CZ</a><a href="./" lang="en" hreflang="en" aria-current="page">EN</a></nav><!--/JAZYKY-->',
}

def vyrob(jazyk, stlpec):
    s = open(os.path.join(KOREN, 'index.html'), encoding='utf-8').read()
    s = bez_len_sk(s)
    chyby = []
    if s.count(JAZYKY_SK) != 2:   # v hlavičke (počítač) a v paneli pri ikonke jazyka (mobil)
        chyby.append('prepínač jazykov v index.html sa zmenil, uprav JAZYKY_SK')
    s = s.replace(JAZYKY_SK, JAZYKY[jazyk])
    for riadok in PREKLADY:
        sk, ciel, pocet = riadok[0], riadok[stlpec], (riadok[3] if len(riadok) > 3 else 1)
        n = s.count(sk)
        if n != pocet:
            chyby.append('%dx namiesto %dx: %s' % (n, pocet, sk[:90]))
            continue
        s = s.replace(sk, ciel)
    if chyby:
        print('Preklad (%s) sa nevyrobil. Tieto slovenské texty v index.html nesedia:' % jazyk)
        for c in chyby: print('  -', c)
        sys.exit(1)
    os.makedirs(os.path.join(KOREN, jazyk), exist_ok=True)
    open(os.path.join(KOREN, jazyk, 'index.html'), 'w', encoding='utf-8').write(s)
    print('hotovo:', jazyk + '/index.html')

def bez_len_sk(s):
    """Články sú zatiaľ len po slovensky: v CZ a EN sa ich bloky vynechajú a ostane pôvodný Blog."""
    import re
    s = re.sub(r'<!--LEN-SK-->.*?<!--/LEN-SK-->', '', s, flags=re.S)
    return re.sub(r'<!--LEN-INE (.*?) LEN-INE-->', r'\1', s, flags=re.S)


def znacka_verzie():
    """Za odkaz na kompas.css a kompas.js pridá ?v=… podľa obsahu súboru,
    aby prehliadače po zmene nenačítali starú verziu z pamäte."""
    import hashlib, re
    for subor in ('index.html', os.path.join('gabor-qa', 'index.html'), os.path.join('pod-povrchom', 'index.html'), os.path.join('komunita', 'index.html'), os.path.join('saman', 'index.html'), os.path.join('traumality', 'index.html'), os.path.join('ochrana-sukromia', 'index.html'),
                  os.path.join('gabor-qa', 'vitajte', 'index.html'), os.path.join('gabor-qa', 'dakujeme-za-podporu', 'index.html'), os.path.join('cz', 'gabor-qa', 'vitajte', 'index.html'),
                  os.path.join('gabor-qa', 'kruh', 'potvrdit', 'index.html'), os.path.join('gabor-qa', 'kruh', 'uvolnit', 'index.html'),
                  os.path.join('gabor-qa', 'len-odkaz', 'index.html'), os.path.join('gabor-qa', 'kruh', 'cakacka', 'index.html'),
                  os.path.join('komunita', 'kalkulacka', 'index.html')):
        cesta = os.path.join(KOREN, subor)
        if not os.path.exists(cesta): continue
        s = open(cesta, encoding='utf-8').read()
        def nahrad(m):
            obsah = open(os.path.join(KOREN, 'assets', 'kompas.' + m.group(2)), 'rb').read()
            return m.group(1) + '?v=' + hashlib.md5(obsah).hexdigest()[:8] + '"'
        s2 = re.sub(r'((?:href|src)="(?:/|\.\./)?assets/kompas\.(css|js))(?:\?v=[0-9a-f]+)?"', nahrad, s)
        # cookie lišta + Meta pixel (assets/suhlas.js): na každej stránke hneď za Umami
        v_suhlas = hashlib.md5(open(os.path.join(KOREN, 'assets', 'suhlas.js'), 'rb').read()).hexdigest()[:8]
        tag = '<script defer src="/assets/suhlas.js?v=' + v_suhlas + '"></script>'
        if 'assets/suhlas.js' in s2:
            s2 = re.sub(r'<script defer src="/assets/suhlas\.js(?:\?v=[0-9a-f]+)?"></script>', tag, s2)
        else:
            s2 = re.sub(r'(<script defer src="https://cloud\.umami\.is/script\.js"[^>]*></script>)', lambda m: m.group(1) + '\n' + tag, s2, count=1)
            if 'assets/suhlas.js' not in s2:
                print('CHYBA: v', subor, 'chýba Umami, nemám kam dať cookie lištu'); sys.exit(1)
        if s2 != s: open(cesta, 'w', encoding='utf-8').write(s2)


# =====================================================================
#  PODSTRÁNKA GABORA · gabor-qa/index.html (SK, zdroj) → cz/gabor-qa/index.html
#  (slovensky, cesky[, kolkokrat]) · rovnaké pravidlá ako pri úvodnej stránke
# =====================================================================
JAZYKY_G_SK = '<!--JAZYKY-G--><nav class="jazyky" aria-label="Jazyk"><a href="./" lang="sk" hreflang="sk" aria-current="page">SK</a><a href="../cz/gabor-qa/" lang="cs" hreflang="cs">CZ</a></nav><!--/JAZYKY-G-->'
JAZYKY_G_CZ = '<!--JAZYKY-G--><nav class="jazyky" aria-label="Jazyk"><a href="../../gabor-qa/" lang="sk" hreflang="sk">SK</a><a href="./" lang="cs" hreflang="cs" aria-current="page">CZ</a></nav><!--/JAZYKY-G-->'
PREKLADY_GABOR = [
    # hlava a cesty k súborom
    ('<html lang="sk" data-mobil-ticho>', '<html lang="cs" data-mobil-ticho>'),
    ('<link rel="canonical" href="https://kompasregeneracie.sk/gabor-qa/">', '<link rel="canonical" href="https://kompasregeneracie.sk/cz/gabor-qa/">'),
    ('<meta property="og:locale" content="sk_SK">', '<meta property="og:locale" content="cs_CZ">'),
    ('<meta property="og:url" content="https://kompasregeneracie.sk/gabor-qa/">', '<meta property="og:url" content="https://kompasregeneracie.sk/cz/gabor-qa/">'),
    ('href="../assets/', 'href="../../assets/'),
    ('src="../assets/', 'src="../../assets/', 7),
    ('src="plagat', 'src="../../gabor-qa/plagat'),
    ('src="kruhy/', 'src="../../gabor-qa/kruhy/', 10),
    ('srcset="plagat', 'srcset="../../gabor-qa/plagat'),
    (' 960w, plagat', ' 960w, ../../gabor-qa/plagat'),
    # pásik základných informácií
    ('aria-label="Základné informácie"', 'aria-label="Základní informace"'),
    # hlavička a menu
    ('Preskočiť na obsah', 'Přeskočit na obsah'),
    ('aria-label="Kompas Regenerácie, domov"', 'aria-label="Kompas Regenerácie, domů"'),
    ('aria-label="Hlavné menu"', 'aria-label="Hlavní menu"', 2),
    ('<a href="../#pripravujeme">Podujatia</a>', '<a href="../#pripravujeme">Akce</a>', 2),
    ('<a href="../#co-robime">Čo robíme</a>', '<a href="../#co-robime">Co děláme</a>', 2),
    ('<a href="../komunita/">Ekodedina</a>', '<a href="../#ekodedina">Ekovesnice</a>', 2),
    ('<a href="../#ludia">O nás</a>', '<a href="../#ludia">O nás</a>', 2),
    ('href="../#spojme-sa">Kontakt</a>', 'href="../#spojme-sa">Kontakt</a>', 2),
    ('aria-label="Jazyk: slovenčina"', 'aria-label="Jazyk: čeština"'),
    # úvod
    ('<h1 id="n-gabor">Gabor Maté: Porozumieť ADHD</h1>', '<h1 id="n-gabor">Gabor Maté: Porozumět ADHD</h1>'),
    ('Pre ľudí s&nbsp;ADHD, pre tých, ktorí premýšľajú, či sa ich týka, aj pre rodičov a&nbsp;blízkych.', 'Pro lidi s&nbsp;ADHD, pro ty, kdo přemýšlejí, jestli se jich týká, i&nbsp;pro rodiče a&nbsp;blízké.'),
    ('Možno to poznáte. Hlava ako prehliadač s&nbsp;desiatimi otvorenými kartami. Mobil v&nbsp;ruke skôr, ako si uvedomíte prečo. Rozrobené veci všade a&nbsp;pocit, že nestíhate, hoci bežíte celý deň.',
     'Možná to znáte. Hlava jako prohlížeč s&nbsp;deseti otevřenými kartami. Mobil v&nbsp;ruce dřív, než si uvědomíte proč. Rozdělané věci všude a&nbsp;pocit, že nestíháte, i&nbsp;když běžíte celý den.'),
    ('Možno si kladiete otázku, či sa ADHD týka aj vás. Alebo podobné prejavy vidíte u&nbsp;svojho dieťaťa či partnera a&nbsp;chcete lepšie pochopiť, čo prežíva a&nbsp;čo potrebuje.', 'Možná si kladete otázku, jestli se ADHD týká i&nbsp;vás. Nebo podobné projevy vidíte u&nbsp;svého dítěte či partnera a&nbsp;chcete lépe pochopit, co prožívá a&nbsp;co potřebuje.'),
    ('Roztrieštenú pozornosť dnes pozná skoro každý. Pre ľudí s&nbsp;ADHD to však nie je chvíľkový stav, ale súčasť celého života. Ovplyvňuje ich prácu, vzťahy a&nbsp;často aj to, ako sa vnímajú: roky počúvajú, že sa málo snažia.',
     'Roztříštěnou pozornost dnes zná skoro každý. Pro lidi s&nbsp;ADHD to ale není chvilkový stav, nýbrž součást celého života. Ovlivňuje jejich práci, vztahy a&nbsp;často i&nbsp;to, jak se vnímají: roky slýchají, že se málo snaží.'),
    # nie ste v tom sami · svetielka registrácií
    ('<p class="stitok">Spolu</p>', '<p class="stitok">Spolu</p>'),
    ('<h2 id="n-svetla">Nie ste v&nbsp;tom sami</h2>', '<h2 id="n-svetla">Nejste v&nbsp;tom sami</h2>'),
    ('Každé svetielko je jeden človek, ktorý sa prihlásil na večer. Zo Slovenska aj z&nbsp;Česka. Bez mien, len svetlo.',
     'Každé světýlko je jeden člověk, který se přihlásil na večer. Ze Slovenska i&nbsp;z&nbsp;Česka. Beze jmen, jen světlo.'),
    ('Zatiaľ nás je <b data-pocet>0</b>.', 'Zatím nás je <b data-pocet>0</b>.'),
    ('Prvé svetielka sa rozsvietia, keď sa spustí registrácia.', 'První světýlka se rozsvítí, až se spustí registrace.'),
    ('data-zdroj="registracie.json"', 'data-zdroj="../../gabor-qa/registracie.json"'),
    ('data-stoj="Zastaviť svetlá" data-pusti="Pustiť svetlá" hidden>Zastaviť svetlá</button>', 'data-stoj="Zastavit světla" data-pusti="Pustit světla" hidden>Zastavit světla</button>'),
    ('Organizuje Kompas Regenerácie v&nbsp;spolupráci s&nbsp;', 'Pořádá Kompas Regenerácie ve spolupráci s&nbsp;'),
    # program, pre koho
    ('<p class="stitok">Pre koho</p>', '<p class="stitok">Pro koho</p>'),
    ('Pre každého, koho sa ADHD dotýka', 'Pro každého, koho se ADHD dotýká'),
    ('Vo vlastnom živote, vo vzťahu, v&nbsp;rodine alebo ako rodiča. Aj pre tých, ktorí sa v&nbsp;ňom zatiaľ len spoznávajú.',
     'Ve vlastním životě, ve vztahu, v&nbsp;rodině nebo jako rodiče. I&nbsp;pro ty, kdo se v&nbsp;něm zatím jen poznávají.'),
    # Gabor a prakticky
    ('<p class="stitok">Hosť večera</p>', '<p class="stitok">Host večera</p>'),
    ('Kto je Gabor Maté</h2>', 'Kdo je Gabor Maté</h2>'),
    ('Gabor Maté je kanadský lekár maďarského pôvodu a&nbsp;autor kníh o&nbsp;traume, závislostiach a&nbsp;vzťahu tela a&nbsp;mysle (napríklad V&nbsp;ríši hladných duchov, Keď telo povie nie, Mýtus normálnosti).',
     'Gabor Maté je kanadský lékař maďarského původu a&nbsp;autor knih o&nbsp;traumatu, závislostech a&nbsp;vztahu těla a&nbsp;mysli (například V&nbsp;zajetí hladových duchů, Když tělo řekne ne, Mýtus normálnosti).'),
    ('ADHD mu diagnostikovali až v&nbsp;dospelosti. O&nbsp;svojej skúsenosti aj o&nbsp;tom, ako ADHD rozumie, napísal knihu Scattered Minds. Vytvoril terapeutický prístup Compassionate Inquiry.',
     'ADHD mu diagnostikovali až v&nbsp;dospělosti. O&nbsp;své zkušenosti i&nbsp;o&nbsp;tom, jak ADHD rozumí, napsal knihu Scattered Minds. Vytvořil terapeutický přístup Compassionate Inquiry.'),
    # kruhy
    ('<p class="stitok">Po rozhovore</p>', '<p class="stitok">Po rozhovoru</p>'),
    ('<h2 id="n-kruhy">Kruhy</h2>', '<h2 id="n-kruhy">Kruhy</h2>'),
    ('Každý kruh vedie absolvent alebo absolventka výcviku Compassionate Inquiry (CI) zo Slovenska alebo z&nbsp;Česka. Compassionate Inquiry, po slovensky „súcitné skúmanie“, je prístup, ktorý vytvoril Gabor Maté. Pomáha človeku v&nbsp;pokojnom a&nbsp;bezpečnom rozhovore všimnúť si, čo práve prežíva, a&nbsp;pochopiť, odkiaľ prichádzajú jeho reakcie a&nbsp;presvedčenia o&nbsp;sebe, bez hodnotenia a&nbsp;bez tlaku. V&nbsp;kruhoch z&nbsp;neho vychádza najmä spôsob, akým počúvame: pozorne, so súcitom a&nbsp;bez rád.',
     'Každý kruh vede absolvent nebo absolventka výcviku Compassionate Inquiry (CI) ze Slovenska nebo z&nbsp;Česka. Compassionate Inquiry, česky „soucitné zkoumání“, je přístup, který vytvořil Gabor Maté. Pomáhá člověku v&nbsp;klidném a&nbsp;bezpečném rozhovoru všimnout si, co právě prožívá, a&nbsp;pochopit, odkud přicházejí jeho reakce a&nbsp;přesvědčení o&nbsp;sobě, bez hodnocení a&nbsp;bez tlaku. V&nbsp;kruzích z&nbsp;něj vychází hlavně způsob, jakým nasloucháme: pozorně, se soucitem a&nbsp;bez rad.'),
    ('Na začiatku sa spolu dohodneme, že to, čo zaznie, ostáva v&nbsp;kruhu. Jedinou výnimkou je situácia, keď by bol ohrozený niečí život alebo bezpečie.',
     'Na začátku se spolu domluvíme, že to, co zazní, zůstává v&nbsp;kruhu. Jedinou výjimkou je situace, kdy by byl ohrožen něčí život nebo bezpečí.'),
    ('Kruhy vedú ľudia, ktorí prešli výcvikom Compassionate Inquiry a&nbsp;pracujú s&nbsp;ľuďmi v&nbsp;rôznych oblastiach: v&nbsp;terapii, koučingu či práci s&nbsp;traumou.', 'Kruhy vedou lidé, kteří prošli výcvikem Compassionate Inquiry a&nbsp;pracují s&nbsp;lidmi v&nbsp;různých oblastech: v&nbsp;terapii, koučinku či práci s&nbsp;traumatem.'),
    ('Venuje sa psychosomatickej terapii dospelých, osobne v&nbsp;Prahe aj online. Vo svojej práci vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého, v&nbsp;ktorom je certifikovanou praktičkou, a&nbsp;z&nbsp;práce s&nbsp;reguláciou nervového systému, imagináciou a&nbsp;všímavosťou. Založila vzdelávaciu platformu Body Mind Unity Academy.',
     'Věnuje se psychosomatické terapii dospělých, osobně v&nbsp;Praze i&nbsp;online. Ve své práci vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého, ve kterém je certifikovanou praktičkou, a&nbsp;z&nbsp;práce s&nbsp;regulací nervového systému, imaginací a&nbsp;všímavostí. Založila vzdělávací platformu Body Mind Unity Academy.'),
    ('Psychologička, certifikovaná terapeutka a&nbsp;mentorka prístupu Compassionate Inquiry® Gabora Matého. Terapii sa venuje viac ako 20 rokov. Prepája hĺbkovú psychoterapiu, trauma-informované a&nbsp;somatické prístupy, IFS, TRE®, arteterapiu a&nbsp;jogu. Založila Soma Care Institut, kde vedie trojročný integratívny výcvik a&nbsp;kratšie kurzy pre verejnosť.',
     'Psycholožka, certifikovaná terapeutka a&nbsp;mentorka přístupu Compassionate Inquiry® Gabora Matého. Terapii se věnuje více než 20 let. Propojuje hlubinnou psychoterapii, trauma-informované a&nbsp;somatické přístupy, IFS, TRE®, arteterapii a&nbsp;jógu. Založila Soma Care Institut, kde vede tříletý integrativní výcvik a&nbsp;kratší kurzy pro veřejnost.'),
    ('Terapeuticky sprevádza ľudí pri traume, strate, krízach a&nbsp;životných zmenách, osobne v&nbsp;Bratislave aj online. Opiera sa o&nbsp;prístup Compassionate Inquiry® Gabora Matého, metódy TIR a&nbsp;brainspotting a&nbsp;skúsenosti z&nbsp;takmer desiatich rokov humanitárnej práce v&nbsp;krízových oblastiach.',
     'Terapeuticky provází lidi traumatem, ztrátou, krizemi a&nbsp;životními změnami, osobně v&nbsp;Bratislavě i&nbsp;online. Opírá se o&nbsp;přístup Compassionate Inquiry® Gabora Matého, metody TIR a&nbsp;brainspotting a&nbsp;zkušenosti z&nbsp;téměř deseti let humanitární práce v&nbsp;krizových oblastech.'),
    ('Venuje sa individuálnemu sprevádzaniu a&nbsp;práci s&nbsp;telom, osobne v&nbsp;Jedľových Kostoľanoch aj online. Vo svojej práci prepája prístup Compassionate Inquiry® Gabora Matého, program Beyond Addiction a&nbsp;kundalini jogu.',
     'Věnuje se individuálnímu provázení a&nbsp;práci s&nbsp;tělem, osobně v&nbsp;Jedľových Kostoľanech i&nbsp;online. Ve své práci propojuje přístup Compassionate Inquiry® Gabora Matého, program Beyond Addiction a&nbsp;kundalini jógu.'),
    ('Pomáha rozvíjať sebasúcit a&nbsp;bezpečie vo vlastnom tele prostredníctvom trauma-senzitívnych a&nbsp;somatických prístupov a&nbsp;Compassionate Inquiry®. Je koučka a&nbsp;prvá facilitátorka Trauma Center Trauma Sensitive Yoga na Slovensku. Založila Sebalaskavo.sk a&nbsp;festival Seba-Láskavá Nedeľa.',
     'Pomáhá rozvíjet soucit sama se sebou a&nbsp;bezpečí ve vlastním těle prostřednictvím trauma-senzitivních a&nbsp;somatických přístupů a&nbsp;Compassionate Inquiry®. Je koučka a&nbsp;první facilitátorka Trauma Center Trauma Sensitive Yoga na Slovensku. Založila Sebalaskavo.sk a&nbsp;festival Seba-Láskavá Nedeľa.'),
    ('Pri individuálnom online koučingu sa zameriava na emócie, vnútorné vzorce a&nbsp;rany z&nbsp;detstva. Vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého a&nbsp;z&nbsp;viac ako desiatich rokov koučovacej praxe. Je autorom troch kníh.',
     'Při individuálním online koučinku se zaměřuje na emoce, vnitřní vzorce a&nbsp;rány z&nbsp;dětství. Vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého a&nbsp;z&nbsp;více než deseti let koučovací praxe. Je autorem tří knih.'),
    ('Takmer dve desaťročia sa venuje práci s&nbsp;ľuďmi v&nbsp;rôznych životných situáciách. Jeho profesijná cesta viedla od terénnej sociálnej práce a&nbsp;poradenstva cez krízové riadenie až k&nbsp;individuálnemu sprevádzaniu. Vo svojej praxi TU A&nbsp;TERAZ vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého, všímavosti (mindfulness) a&nbsp;dlhoročných skúseností s&nbsp;psychosociálnou podporou. Pôsobí osobne v&nbsp;Bratislave aj online.',
     'Téměř dvě desetiletí se věnuje práci s&nbsp;lidmi v&nbsp;různých životních situacích. Jeho profesní cesta vedla od terénní sociální práce a&nbsp;poradenství přes krizové řízení až k&nbsp;individuálnímu provázení. Ve své praxi TU A&nbsp;TERAZ vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého, všímavosti (mindfulness) a&nbsp;dlouholetých zkušeností s&nbsp;psychosociální podporou. Působí osobně v&nbsp;Bratislavě i&nbsp;online.'),
    ('S&nbsp;jednotlivcami aj pármi pracuje formou trauma-informovaného životného koučingu, osobne v&nbsp;Bratislave aj online. Vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého, z&nbsp;koučingu založeného na práci s&nbsp;emóciami a&nbsp;z&nbsp;dlhoročnej práce učiteľky a&nbsp;lektorky.',
     'S&nbsp;jednotlivci i&nbsp;páry pracuje formou trauma-informovaného životního koučinku, osobně v&nbsp;Bratislavě i&nbsp;online. Vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého, z&nbsp;koučinku založeného na práci s&nbsp;emocemi a&nbsp;z&nbsp;dlouholeté práce učitelky a&nbsp;lektorky.'),
    ('Vedie terapeutické sedenia a&nbsp;systemické konštelácie, osobne v&nbsp;Prahe aj online. Vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého, z&nbsp;výcviku v&nbsp;rodinných konšteláciách a&nbsp;z&nbsp;práce s&nbsp;obrazmi z&nbsp;detstva.',
     'Vede terapeutická sezení a&nbsp;systemické konstelace, osobně v&nbsp;Praze i&nbsp;online. Vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého, z&nbsp;výcviku v&nbsp;rodinných konstelacích a&nbsp;z&nbsp;práce s&nbsp;obrazy z&nbsp;dětství.'),
    ('Prostredníctvom terapie, koučingu a&nbsp;mentoringu sprevádza ženy na ceste z&nbsp;korporátu k&nbsp;vlastnej značke, v&nbsp;Prahe aj online. Vychádza z&nbsp;prístupu Compassionate Inquiry® Gabora Matého, z&nbsp;NLP a&nbsp;zo skúseností z&nbsp;korporátneho prostredia.',
     'Prostřednictvím terapie, koučinku a&nbsp;mentoringu provází ženy na cestě z&nbsp;korporátu k&nbsp;vlastní značce, v&nbsp;Praze i&nbsp;online. Vychází z&nbsp;přístupu Compassionate Inquiry® Gabora Matého, z&nbsp;NLP a&nbsp;ze zkušeností z&nbsp;korporátního prostředí.'),
    ('<h3>Čo kruh je a&nbsp;čo nie je</h3>', '<h3>Co kruh je a&nbsp;co není</h3>'),
    ('Kruh je priestor na zdieľanie a&nbsp;počúvanie, bez hodnotenia a&nbsp;bez rád. Nenahráva sa. V&nbsp;kruhu je asi 8 – 12 ľudí, každý kruh je buď slovenský, alebo český. Kamera je dobrovoľná. Nie je to terapia, diagnostika ani náhrada odbornej pomoci. Môžete hovoriť, alebo len počúvať, a&nbsp;kedykoľvek odísť. Ak sa vo vás počas večera otvorí niečo náročné, povedzte to facilitátorovi. Pomôže vám nájsť ďalšiu podporu. Gaborov pohľad nemusí každému sadnúť, najmä keď hovorí o&nbsp;rodičoch a&nbsp;strese. Nemusíte s&nbsp;ním vo všetkom súhlasiť a&nbsp;v&nbsp;kruhu je miesto aj pre to, čo vo vás jeho slová otvoria.',
     'Kruh je prostor pro sdílení a&nbsp;naslouchání, bez hodnocení a&nbsp;bez rad. Nenahrává se. V&nbsp;kruhu je asi 8–12 lidí, každý kruh je buď slovenský, nebo český. Kamera je dobrovolná. Není to terapie, diagnostika ani náhrada odborné pomoci. Můžete mluvit, nebo jen poslouchat, a&nbsp;kdykoli odejít. Pokud se ve vás během večera otevře něco náročného, řekněte to facilitátorovi. Pomůže vám najít další podporu. Gaborův pohled nemusí každému sednout, zvlášť když mluví o&nbsp;rodičích a&nbsp;stresu. Nemusíte s&nbsp;ním ve všem souhlasit a&nbsp;v&nbsp;kruhu je místo i&nbsp;pro to, co ve vás jeho slova otevřou.'),
    ('Ak sa cítite v&nbsp;kríze, obráťte sa prosím hneď na odbornú pomoc:', 'Pokud se cítíte v&nbsp;krizi, obraťte se prosím hned na odbornou pomoc:'),
    ('<li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, aj chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li>',
     '<li>Slovensko: Linka důvěry Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krizová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, i&nbsp;chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li>'),
    ('<a href="tel:116123">116&nbsp;123</a> (nonstop)</li>', '<a href="tel:116123">116&nbsp;123</a> (nonstop)</li>'),
    ('V&nbsp;ohrození života volajte <a href="tel:112">112</a>.', 'Při ohrožení života volejte <a href="tel:112">112</a>.'),
    # registrácia
    ('<p class="stitok">Registrácia</p>', '<p class="stitok">Registrace</p>'),
    ('action="registracia.php"', 'action="../../gabor-qa/registracia.php"'),
    ('<input type="hidden" name="jazyk" value="sk">', '<input type="hidden" name="jazyk" value="cz">'),
    ('data-chyba="Registráciu sa nepodarilo odoslať. Skúste to prosím o chvíľu znova alebo nám napíšte na michal@kompasregeneracie.sk."', 'data-chyba="Registraci se nepodařilo odeslat. Zkuste to prosím za chvíli znovu nebo nám napište na michal@kompasregeneracie.sk."'),
    ('data-email="Skontrolujte prosím e-mailovú adresu."', 'data-email="Zkontrolujte prosím e-mailovou adresu."'),
    ('data-caka="Odosielam…"', 'data-caka="Odesílám…"'),
    ('<label for="f-meno">Meno</label>', '<label for="f-meno">Jméno</label>'),
    ('<label for="f-mesto">Mesto <span class="nepovinne">(nepovinné)</span></label>', '<label for="f-mesto">Město <span class="nepovinne">(nepovinné)</span></label>'),
    ('<legend>Odkiaľ ste?</legend>', '<legend>Odkud jste?</legend>'),
    ('value="sk" checked required> Slovensko</label><label><input type="radio" name="krajina" value="cz" required> Česko', 'value="sk" required> Slovensko</label><label><input type="radio" name="krajina" value="cz" checked required> Česko'),
    ('Ak vám je blízke, čo robíme, budem rád, keď zaškrtnete políčko nižšie. Sme nezisková iniciatíva a&nbsp;priamy kontakt s&nbsp;vami je pre nás to najcennejšie, čo máme. Vďaka nemu nemusíme toľko platiť za reklamu a&nbsp;viac síl môžeme dať do toho, aby sa myšlienky, ktoré považujeme za dôležité, dostali k&nbsp;ďalším ľuďom.',
     'Pokud je vám blízké, co děláme, budu rád, když zaškrtnete políčko níže. Jsme nezisková iniciativa a&nbsp;přímý kontakt s&nbsp;vámi je pro nás to nejcennější, co máme. Díky němu nemusíme tolik platit za reklamu a&nbsp;víc sil můžeme dát do toho, aby se myšlenky, které považujeme za důležité, dostaly k&nbsp;dalším lidem.'),
    ('Ak vám je blízke, čo robíme my aj Body Mind Unity, budeme radi, keď zaškrtnete políčka nižšie. Priamy kontakt s&nbsp;vami je pre nás to najcennejšie, čo máme. Vďaka nemu nemusíme toľko platiť za reklamu a&nbsp;viac síl môžeme dať do toho, aby sa myšlienky, ktoré považujeme za dôležité, dostali k&nbsp;ďalším ľuďom.',
     'Pokud je vám blízké, co děláme my i&nbsp;Body Mind Unity, budeme rádi, když zaškrtnete políčka níže. Přímý kontakt s&nbsp;vámi je pro nás to nejcennější, co máme. Díky němu nemusíme tolik platit za reklamu a&nbsp;víc sil můžeme dát do toho, aby se myšlenky, které považujeme za důležité, dostaly k&nbsp;dalším lidem.'),
    ('<span class="odkaz__rola">zakladateľ Kompasu Regenerácie</span>', '<span class="odkaz__rola">zakladatel Kompasu Regenerácie</span>'),
    ('Chcem dostávať aj novinky, ponuky kurzov a&nbsp;programov Kompasu Regenerácie a&nbsp;tipy na podujatia spriatelených organizácií. <span class="suhlas__pozn">Súhlas môžem kedykoľvek odvolať.</span>',
     'Chci dostávat i&nbsp;novinky, nabídky kurzů a&nbsp;programů Kompasu Regenerácie a&nbsp;tipy na akce spřátelených organizací. <span class="suhlas__pozn">Souhlas můžu kdykoli odvolat.</span>'),
    ('Chcem dostávať novinky od Body Mind Unity Academy. <span class="suhlas__pozn">Súhlasím s&nbsp;odovzdaním svojho mena a&nbsp;e-mailu Body Mind Unity Academy na tento účel.</span>',
     'Chci dostávat novinky od Body Mind Unity Academy. <span class="suhlas__pozn">Souhlasím s&nbsp;předáním svého jména a&nbsp;e-mailu Body Mind Unity Academy za tímto účelem.</span>'),
    ('Registráciou potvrdzujete, že ste sa oboznámili so <a href="https://kompasregeneracie.sk/ochrana-sukromia/">zásadami ochrany osobných údajov</a>. Ako účastníkovi vám budeme posielať pozvánky na podobné podujatia, z&nbsp;ktorých sa môžete kedykoľvek odhlásiť.',
     'Registrací potvrzujete, že jste se seznámili se <a href="https://kompasregeneracie.sk/ochrana-sukromia/">zásadami ochrany osobních údajů</a> (slovensky). Jako účastníkovi vám budeme posílat pozvánky na podobné akce, ze kterých se můžete kdykoli odhlásit.'),
    ('Nechcem dostávať pozvánky na podobné podujatia.', 'Nechci dostávat pozvánky na podobné akce.'),
    ('src="../obrazky/michal-540.jpg"', 'src="../../obrazky/michal-540.jpg"'),
    # organizátori a partneri
    ('>Organizátori</p>', '>Organizátoři</p>'),
    ('>Partneri</p>', '>Partneři</p>'),
    ('IPčko zabezpečuje krízovú intervenciu počas facilitovaných Kruhov.', 'IPčko zajišťuje krizovou intervenci během facilitovaných Kruhů.'),
    # pätička
    ('Smerom k&nbsp;regeneratívnej budúcnosti a&nbsp;vnútornej rovnováhe.', 'Směrem k&nbsp;regenerativní budoucnosti a&nbsp;vnitřní rovnováze.'),
    ('aria-label="Ďalšie stránky"', 'aria-label="Další stránky"'),
    ('>Úvodná stránka<', '>Úvodní stránka<'),
    ('>Záznam konferencie s Gaborom Matém<', '>Záznam konference s Gaborem Matém (SK)<'),
    ('aria-label="Právne informácie"', 'aria-label="Právní informace"'),
    ('>Ochrana súkromia</a>\n      </nav>', '>Ochrana soukromí</a>\n      </nav>'),
    # ---- stav PO (od 19. 12. 2026): registrácia na záznam ----
    ('<title>Gabor Maté: Porozumieť ADHD · záznam zadarmo · Kompas Regenerácie</title>', '<title>Gabor Maté: Porozumět ADHD · záznam zdarma · Kompas Regenerace</title>'),
    ('content="Záznam online večera s Gaborom Matém o ADHD zo 17. 12. 2026, so slovenským prekladom. Zadarmo po registrácii, rozdelený do šiestich kapitol."',
     'content="Záznam online večera s Gaborem Matém o ADHD ze 17. 12. 2026, se slovenským překladem. Zdarma po registraci, rozdělený do šesti kapitol."'),
    ('<meta property="og:title" content="Gabor Maté: Porozumieť ADHD · záznam zadarmo">', '<meta property="og:title" content="Gabor Maté: Porozumět ADHD · záznam zdarma">'),
    ('<meta property="og:description" content="Záznam večera zo 17. 12. 2026 so slovenským prekladom. Zadarmo po registrácii.">', '<meta property="og:description" content="Záznam večera ze 17. 12. 2026 se slovenským překladem. Zdarma po registraci.">'),
    ('href="#registracia">Získať záznam</a>', 'href="#registracia">Získat záznam</a>'),
    ('Získať záznam zadarmo</a>', 'Získat záznam zdarma</a>', 2),
    ('alt="Gabor Maté: Porozumieť ADHD. Pre ľudí s ADHD, pre tých, ktorí premýšľajú, či sa ich týka, aj pre rodičov a blízkych. Online stretnutie zo 17. 12. 2026, záznam zadarmo s registráciou."',
     'alt="Gabor Maté: Porozumět ADHD. Pro lidi s ADHD, pro ty, kdo přemýšlejí, jestli se jich týká, i pro rodiče a blízké. Online setkání ze 17. 12. 2026, záznam zdarma s registrací."'),
    ('<strong>Záznam zadarmo</strong><span>Stačí sa zaregistrovať a&nbsp;hneď ho môžete pozerať</span>', '<strong>Záznam zdarma</strong><span>Stačí se zaregistrovat a&nbsp;hned ho můžete sledovat</span>'),
    ('<strong>Šesť kapitol</strong><span>Krátke úseky videa, Gaborove myšlienky a&nbsp;otázky pre seba</span>', '<strong>Šest kapitol</strong><span>Krátké úseky videa, Gaborovy myšlenky a&nbsp;otázky pro sebe</span>'),
    ('<strong>So slovenským prekladom</strong><span>Gabor hovorí po anglicky, pozrieť si ho môžete aj v&nbsp;origináli</span>', '<strong>Se slovenským překladem</strong><span>Gabor mluví anglicky, pustit si ho můžete i&nbsp;v&nbsp;originále</span>'),
    ('<strong>Kedykoľvek</strong><span>Celý naraz alebo po kapitolách, svojím tempom</span>', '<strong>Kdykoli</strong><span>Celý najednou nebo po kapitolách, svým tempem</span>'),
    ('Gabor Maté sa 17. decembra 2026 online prihovoril ľuďom zo Slovenska aj z&nbsp;Česka. Na večer sa prihlásilo takmer 4&nbsp;000 ľudí. Záznam je zadarmo, stačí sa zaregistrovať.',
     'Gabor Maté 17. prosince 2026 online promluvil k&nbsp;lidem ze Slovenska i&nbsp;z&nbsp;Česka. Na večer se přihlásilo téměř 4&nbsp;000 lidí. Záznam je zdarma, stačí se zaregistrovat.'),
    ('Gabor Maté sa nepýta, čo je s&nbsp;nami zle. Pýta sa, čo sa nám stalo a&nbsp;čo nám môže pomôcť. Na večere porozprával, ako ADHD vníma, odkiaľ sa podľa neho berie a&nbsp;čo môže pomôcť. Odpovedal aj na otázky ľudí zo Slovenska a&nbsp;Česka.',
     'Gabor Maté se neptá, co je s&nbsp;námi špatně. Ptá se, co se nám stalo a&nbsp;co nám může pomoct. Na večeru mluvil o&nbsp;tom, jak ADHD vnímá, odkud se podle něj bere a&nbsp;co může pomoct. Odpovídal i&nbsp;na otázky lidí ze Slovenska a&nbsp;Česka.'),
    ('<p class="stitok">Záznam</p>', '<p class="stitok">Záznam</p>'),
    ('Šesť kapitol z&nbsp;večera', 'Šest kapitol z&nbsp;večera'),
    ('<li>Iný pohľad na ADHD</li>', '<li>Jiný pohled na ADHD</li>'),
    ('<li>Odkiaľ sa ADHD berie</li>', '<li>Odkud se ADHD bere</li>'),
    ('<li>Deti a&nbsp;rodičia</li>', '<li>Děti a&nbsp;rodiče</li>'),
    ('<li>Ja sám so sebou</li>', '<li>Já sám se sebou</li>'),
    ('<li>Vzťahy a&nbsp;podpora</li>', '<li>Vztahy a&nbsp;podpora</li>'),
    ('<li>Lieky a&nbsp;pomoc</li>', '<li>Léky a&nbsp;pomoc</li>'),
    ('Pri každej kapitole nájdete krátke úseky videa, Gaborove hlavné myšlienky a&nbsp;otázky, s&nbsp;ktorými sa dá ďalej pracovať sám aj s&nbsp;niekým blízkym. Celý záznam si môžete pozrieť aj naraz.',
     'U&nbsp;každé kapitoly najdete krátké úseky videa, Gaborovy hlavní myšlenky a&nbsp;otázky, se kterými se dá dál pracovat sám i&nbsp;s&nbsp;někým blízkým. Celý záznam si můžete pustit i&nbsp;najednou.'),
    ('<li>Záznam je zadarmo.</li>', '<li>Záznam je zdarma.</li>'),
    ('<li>Po registrácii sa vám hneď otvorí stránka so záznamom. Odkaz na ňu vám pošleme aj e-mailom.</li>', '<li>Po registraci se vám hned otevře stránka se záznamem. Odkaz na ni vám pošleme i&nbsp;e-mailem.</li>'),
    ('<li>Záznam je v&nbsp;angličtine so slovenským prekladom. Pozrieť si ho môžete aj v&nbsp;origináli.</li>', '<li>Záznam je v&nbsp;angličtině se slovenským překladem. Pustit si ho můžete i&nbsp;v&nbsp;originále.</li>'),
    ('<li>Kruhy po rozhovore sa nenahrávali.</li>', '<li>Kruhy po rozhovoru se nenahrávaly.</li>'),
    ('V&nbsp;januári chystáme spoločné pozeranie záznamu a&nbsp;ďalšie Kruhy. Pozvánku pošleme registrovaným e-mailom.', 'V&nbsp;lednu chystáme společné sledování záznamu a&nbsp;další Kruhy. Pozvánku pošleme registrovaným e-mailem.'),
    ('Po rozhovore s&nbsp;Gaborom sme pokračovali v&nbsp;menších kruhoch. Sú pre ľudí s&nbsp;ADHD, pre tých, ktorí žijú s&nbsp;niekým s&nbsp;ADHD, a&nbsp;pre tých, ktorí premýšľajú, či sa ich ADHD týka. Je to priestor na zdieľanie a&nbsp;vzájomnú podporu: môžete sa v&nbsp;skupine porozprávať o&nbsp;tom, ako ADHD zažívate vy alebo vaši blízki, a&nbsp;stretnúť ľudí s&nbsp;podobnou skúsenosťou.',
     'Po rozhovoru s&nbsp;Gaborem jsme pokračovali v&nbsp;menších kruzích. Jsou pro lidi s&nbsp;ADHD, pro ty, kdo žijí s&nbsp;někým s&nbsp;ADHD, a&nbsp;pro ty, kdo přemýšlejí, jestli se jich ADHD týká. Je to prostor pro sdílení a&nbsp;vzájemnou podporu: můžete si ve skupině promluvit o&nbsp;tom, jak ADHD prožíváte vy nebo vaši blízcí, a&nbsp;potkat lidi s&nbsp;podobnou zkušeností.'),
    ('<h3>Kto viedol kruhy</h3>', '<h3>Kdo vedl kruhy</h3>'),
    ('Záznam zadarmo po registrácii', 'Záznam zdarma po registraci'),
    ('Po registrácii sa vám hneď otvorí stránka so záznamom. Odkaz na ňu vám pošleme aj na e-mail, ktorý tu zadáte.', 'Po registraci se vám hned otevře stránka se záznamem. Odkaz na ni vám pošleme i&nbsp;na e-mail, který tu zadáte.'),
    ('data-ok="Ďakujeme, registrácia prebehla. Otvárame vám záznam."', 'data-ok="Děkujeme, registrace proběhla. Otevíráme vám záznam."'),
    ('>Získať záznam</button>', '>Získat záznam</button>'),
]

def vyrob_gabor():
    zdroj = os.path.join(KOREN, 'gabor-qa', 'index.html')
    s = open(zdroj, encoding='utf-8').read()
    s = bez_len_sk(s)   # Články a Kruhy sú len po slovensky
    chyby = []
    if s.count(JAZYKY_G_SK) != 2:
        chyby.append('prepínač jazykov (JAZYKY-G) sa má v gabor-qa/index.html nachádzať 2-krát')
    s = s.replace(JAZYKY_G_SK, JAZYKY_G_CZ)
    for riadok in PREKLADY_GABOR:
        sk, cz = riadok[0], riadok[1]
        kolko = riadok[2] if len(riadok) > 2 else 1
        n = s.count(sk)
        if n != kolko:
            chyby.append(f'gabor-qa: „{sk[:70]}…“ sa nachádza {n}-krát, čakal som {kolko}')
            continue
        s = s.replace(sk, cz)
    if chyby:
        print('CHYBA pri českej verzii podstránky Gabora:'); [print(' -', c) for c in chyby]; sys.exit(1)
    os.makedirs(os.path.join(KOREN, 'cz', 'gabor-qa'), exist_ok=True)
    open(os.path.join(KOREN, 'cz', 'gabor-qa', 'index.html'), 'w', encoding='utf-8').write(s)
    print('hotovo: cz/gabor-qa/index.html')

# =====================================================================
#  TRAUMALITY · traumality/index.html (SK, zdroj) → cz/traumality/index.html
# =====================================================================
JAZYKY_T_SK = JAZYKY_G_SK.replace('JAZYKY-G', 'JAZYKY-T').replace('gabor-qa', 'traumality')
JAZYKY_T_CZ = JAZYKY_G_CZ.replace('JAZYKY-G', 'JAZYKY-T').replace('gabor-qa', 'traumality')
PREKLADY_TRAUMALITY = [
    ('<html lang="sk" data-mobil-ticho>', '<html lang="cs" data-mobil-ticho>'),
    ('<title>Traumality · slovenská a česká premiéra · Kompas Regenerácie</title>', '<title>Traumality · česká a slovenská premiéra · Kompas Regenerace</title>'),
    ('<meta name="description" content="Slovenská a česká premiéra filmu Traumality s diskusiou, február 2027, Bratislava a Praha. Zapíšte sa na čakaciu listinu a zvýhodnené lístky ponúkneme najprv vám.">',
     '<meta name="description" content="Česká a slovenská premiéra filmu Traumality s diskusí, únor 2027, Praha a Bratislava. Zapište se na čekací listinu a zvýhodněné vstupenky nabídneme nejdřív vám.">'),
    ('<link rel="canonical" href="https://kompasregeneracie.sk/traumality/">', '<link rel="canonical" href="https://kompasregeneracie.sk/cz/traumality/">'),
    ('content="sk_SK"', 'content="cs_CZ"'),
    ('<meta property="og:url" content="https://kompasregeneracie.sk/traumality/">', '<meta property="og:url" content="https://kompasregeneracie.sk/cz/traumality/">'),
    ('content="Traumality. Slovenská a česká premiéra filmu s diskusiou."', 'content="Traumality. Česká a slovenská premiéra filmu s diskusí."'),
    ('content="Február 2027, Bratislava a Praha. Zvýhodnené lístky ponúkneme najprv ľuďom z čakacej listiny."', 'content="Únor 2027, Praha a Bratislava. Zvýhodněné vstupenky nabídneme nejdřív lidem z čekací listiny."'),
    ('href="../assets/', 'href="../../assets/'),
    ('src="../assets/', 'src="../../assets/', 3),
    ('src="plagat-1280.jpg" srcset="plagat-800.jpg 800w, plagat-1280.jpg 1280w"', 'src="../../traumality/plagat-1280.jpg" srcset="../../traumality/plagat-800.jpg 800w, ../../traumality/plagat-1280.jpg 1280w"'),
    ('alt="Oficiálny plagát filmu Traumality režiséra Tona Mazzoneho"', 'alt="Oficiální plakát filmu Traumality režiséra Tona Mazzoneho"'),
    ('Preskočiť na obsah', 'Přeskočit na obsah'),
    ('aria-label="Kompas Regenerácie, domov"', 'aria-label="Kompas Regenerácie, domů"'),
    ('aria-label="Hlavné menu"', 'aria-label="Hlavní menu"', 2),
    ('<a href="../#pripravujeme">Podujatia</a>', '<a href="../#pripravujeme">Akce</a>', 2),
    ('<a href="../#co-robime">Čo robíme</a>', '<a href="../#co-robime">Co děláme</a>', 2),
    ('<a href="../komunita/">Ekodedina</a>', '<a href="../#ekodedina">Ekovesnice</a>', 2),
    ('aria-label="Jazyk: slovenčina"', 'aria-label="Jazyk: čeština"'),
    ('href="#zaujem">Čakacia listina</a>', 'href="#zaujem">Čekací listina</a>', 2),
    ('<p class="stitok">Február 2027 · Bratislava a&nbsp;Praha</p>', '<p class="stitok">Únor 2027 · Praha a&nbsp;Bratislava</p>'),
    ('Slovenská a&nbsp;česká premiéra filmu s&nbsp;diskusiou', 'Česká a&nbsp;slovenská premiéra filmu s&nbsp;diskusí'),
    ('Film o&nbsp;tom, ako súvisia traumy z&nbsp;detstva s&nbsp;psychickými diagnózami.', 'Film o&nbsp;tom, jak souvisejí traumata z&nbsp;dětství s&nbsp;psychickými diagnózami.'),
    ('>Zapísať sa na čakaciu listinu</', '>Zapsat se na čekací listinu</', 2),
    ('<p class="stitok">O&nbsp;filme</p>', '<p class="stitok">O&nbsp;filmu</p>'),
    ('>Čo vás čaká</h2>', '>Co vás čeká</h2>'),
    ('Traumality je britský dokument režiséra Tona Mazzoneho z&nbsp;roku 2026. Trvá 96&nbsp;minút. Vystupujú v&nbsp;ňom svetoví odborníci na traumu, medzi nimi Peter Levine, Richard Schwartz, Deb Dana a&nbsp;Janina Fisher.',
     'Traumality je britský dokument režiséra Tona Mazzoneho z&nbsp;roku 2026. Trvá 96&nbsp;minut. Vystupují v&nbsp;něm světoví odborníci na trauma, mezi nimi Peter Levine, Richard Schwartz, Deb Dana a&nbsp;Janina Fisher.'),
    ('Po premietaní pokračujeme diskusiou s&nbsp;odborníkmi, v&nbsp;Bratislave so slovenskými a&nbsp;v&nbsp;Prahe s&nbsp;českými.', 'Po promítání pokračujeme diskusí s&nbsp;odborníky, v&nbsp;Praze s&nbsp;českými a&nbsp;v&nbsp;Bratislavě se slovenskými.'),
    ('<p class="stitok">Čakacia listina</p>', '<p class="stitok">Čekací listina</p>'),
    ('>Buďte pri lístkoch medzi prvými</h2>', '>Buďte u&nbsp;vstupenek mezi prvními</h2>'),
    ('Presný dátum a&nbsp;miesto práve uzatvárame. Keď spustíme predaj, ozveme sa najprv vám.', 'Přesné datum a&nbsp;místo právě uzavíráme. Až spustíme prodej, ozveme se nejdřív vám.'),
    ('Zvýhodnené lístky ponúkneme ako prvým ľuďom z&nbsp;čakacej listiny.', 'Zvýhodněné vstupenky nabídneme jako prvním lidem z&nbsp;čekací listiny.'),
    ('Dátum a&nbsp;miesto vám pošleme e-mailom.', 'Datum a&nbsp;místo vám pošleme e-mailem.'),
    ('Zápis vás k&nbsp;ničomu nezaväzuje.', 'Zápis vás k&nbsp;ničemu nezavazuje.'),
    ('data-ok="Ďakujeme, ste na čakacej listine. Keď spustíme predaj, ozveme sa vám e-mailom ako prvým."', 'data-ok="Děkujeme, jste na čekací listině. Až spustíme prodej, ozveme se vám e-mailem jako prvním."'),
    ('data-chyba="Nepodarilo sa odoslať. Skúste to prosím o chvíľu znova alebo nám napíšte na michal@kompasregeneracie.sk."', 'data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu nebo nám napište na michal@kompasregeneracie.sk."'),
    ('data-email="Skontrolujte prosím e-mailovú adresu."', 'data-email="Zkontrolujte prosím e-mailovou adresu."'),
    ('data-caka="Odosielam…"', 'data-caka="Odesílám…"'),
    ('name="jazyk" value="sk"', 'name="jazyk" value="cs"'),
    ('<label for="f-meno">Meno</label>', '<label for="f-meno">Jméno</label>'),
    ('<legend>Kam chcete prísť?</legend>', '<legend>Kam chcete přijít?</legend>'),
    ('        <label><input type="checkbox" name="mesta[]" value="Bratislava" checked><span>Bratislava</span></label>\n        <label><input type="checkbox" name="mesta[]" value="Praha"><span>Praha</span></label>',
     '        <label><input type="checkbox" name="mesta[]" value="Praha" checked><span>Praha</span></label>\n        <label><input type="checkbox" name="mesta[]" value="Bratislava"><span>Bratislava</span></label>'),
    ('Chcem dostávať aj novinky Kompasu Regenerácie a&nbsp;pozvánky na ďalšie podujatia. <span class="suhlas__pozn">Súhlas môžem kedykoľvek odvolať.</span>', 'Chci dostávat i&nbsp;novinky Kompasu Regenerace a&nbsp;pozvánky na další akce. <span class="suhlas__pozn">Souhlas mohu kdykoli odvolat.</span>'),
    ('Odoslaním potvrdzujete, že ste sa oboznámili so <a href="https://kompasregeneracie.sk/ochrana-sukromia/">zásadami ochrany osobných údajov</a>. Váš kontakt použijeme na informácie o&nbsp;premiére filmu Traumality a&nbsp;lístkoch. Odhlásiť sa môžete kedykoľvek.',
     'Odesláním potvrzujete, že jste se seznámili se <a href="https://kompasregeneracie.sk/ochrana-sukromia/">zásadami ochrany osobních údajů</a>. Váš kontakt použijeme pro informace o&nbsp;premiéře filmu Traumality a&nbsp;vstupenkách. Odhlásit se můžete kdykoli.'),
    ('Smerom k&nbsp;regeneratívnej budúcnosti a&nbsp;vnútornej rovnováhe.', 'Směrem k&nbsp;regenerativní budoucnosti a&nbsp;vnitřní rovnováze.'),
    ('aria-label="Ďalšie stránky"', 'aria-label="Další stránky"'),
    ('<a href="../">Úvodná stránka</a>', '<a href="../">Úvodní stránka</a>'),
    ('aria-label="Právne informácie"', 'aria-label="Právní informace"'),
    ('>Ochrana súkromia</a>', '>Ochrana soukromí</a>'),
]
def vyrob_traumality():
    s = bez_len_sk(open(os.path.join(KOREN, 'traumality', 'index.html'), encoding='utf-8').read())
    chyby = [] if s.count(JAZYKY_T_SK) == 2 else ['prepínač jazykov (JAZYKY-T) má byť v traumality/index.html 2-krát']
    s = s.replace(JAZYKY_T_SK, JAZYKY_T_CZ)
    for riadok in PREKLADY_TRAUMALITY:
        kolko = riadok[2] if len(riadok) > 2 else 1
        if s.count(riadok[0]) != kolko:
            chyby.append(f'traumality: „{riadok[0][:70]}…“ sa nachádza {s.count(riadok[0])}-krát, čakal som {kolko}'); continue
        s = s.replace(riadok[0], riadok[1])
    if chyby:
        print('CHYBA pri českej verzii stránky Traumality:'); [print(' -', c) for c in chyby]; sys.exit(1)
    os.makedirs(os.path.join(KOREN, 'cz', 'traumality'), exist_ok=True)
    open(os.path.join(KOREN, 'cz', 'traumality', 'index.html'), 'w', encoding='utf-8').write(s)
    print('hotovo: cz/traumality/index.html')

if __name__ == '__main__':
    import clanky
    clanky.vyrob()
    znacka_verzie()
    vyrob('cz', 1)
    vyrob('en', 2)
    vyrob_gabor()
    vyrob_traumality()
