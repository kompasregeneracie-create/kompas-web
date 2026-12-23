# Pravidlá pre web Kompasu Regenerácie

## Obsah
- Texty len z Michalových podkladov. Čísla nevymýšľať a nenafukovať.
- Píše sa „ekodedina“, nikdy „prvá ekodedina na Slovensku“.
- Gabor Maté sa píše s krátkym „a“ (Gabor, Gabora, Gaborom), nikdy „Gábor“.
- O ADHD písať citlivo: nezľahčovať ho ako bežnú stratu pozornosti, ktorú zažíva každý. Pre ľudí s ADHD je to súčasť celého života a zľahčovanie ich zraňuje.
- „My“ len pre veci, ktoré Kompas robí spolu s ľuďmi (podujatia, skupina blueprintu, ekodedina). Michalova osobná história (Deti nepočkajú, Nestrácajme čas, medzináboženské fórum) sa píše o ňom.
- Žiadne kontrastné heslá typu „nie je to X, je to Y“. Pokojný tón, bez nátlaku a strašenia.
- Partnerov (logá) zatiaľ neuvádzať. Výnimka: Gaborova stránka má v päte sekcie Organizátori a Partneri (Michal, 14. 12. 2026).
- Tvárou webu je len Michal.

## Dizajn
- Farby: krémová #fffbf6, lesná zelená #183533, šalviová #8eaa93, broskyňová #ffe6db, oranžová #ff9c00 len na hlavné tlačidlo (s tmavozeleným textom).
- Písma: Blazface na nadpisy (náhrada Fraunces), Sora na text.
- Tagline: „Smerom k regeneratívnej budúcnosti a vnútornej rovnováhe.“

## Živá vrstva
- Dych 10 s, podhubie po okrajoch, oheň pri podujatiach, fotky sa nadýchnu, čas dňa mení svetlo.
- Animácia nikdy nejde cez text. Rešpektovať prefers-reduced-motion. Stránka funguje aj bez JavaScriptu.
- Animácie sa zastavia, keď nie sú vidieť. Žiadne ťažké knižnice ani video na pozadí.

## Jazyky (SK, CZ, EN)
- Zdroj je slovenská stránka `index.html`. Česká `cz/index.html` a anglická `en/index.html` sa nikdy neupravujú ručne.
- Pri zmene textu: uprav `index.html`, potom príslušný riadok v `tools/preklad.py` (slovenský text musí presne sedieť) a spusti `python3 tools/preklad.py`. Skript skončí chybou, ak niektorý slovenský text nesedí, aby žiadny jazyk neostal pozadu.
- Nový text = nový riadok v `PREKLADY` s českým aj anglickým prekladom.
- Štýly sú v `assets/kompas.css`, živá vrstva v `assets/kompas.js`, spoločné pre všetky jazyky. Po zmene štýlov alebo skriptu vždy spusti `python3 tools/preklad.py`, ktorý obnoví značku `?v=` pri odkazoch, aby prehliadače nebrali starú verziu z pamäte.
- Lokálne testovať cez server (`python3 -m http.server`), lebo odkazy na `cz/` a `en/` cez file:// nefungujú.

## Záznam z večera s Gaborom je za bránou
- Stránky záznamu (`gabor-qa/nazivo/`, `/en/`, CZ) sa generujú cez `tools/nazivo.py` do `gabor-qa/zaznam/<id>.php` (priamo cez adresu dá 403, ukáže ho len `gabor-qa/brana.php`). V `nazivo/` leží `index.php` (volá bránu) a prázdny zástupca `index.html` (len presmeruje na `index.php`; prepíše starý verejný súbor na hosting, lebo nahratie ZIP-u nič nemaže a `index.html` má pred `index.php` prednosť). Nikdy nedávať skutočný záznam ako `index.html` do `nazivo/` ani do `zaznam/*.html`.
- Pustí len registrovaných: cookie po registrácii (`registracia.php`), osobný odkaz `?k=` alebo overenie e-mailu (`overenie.php`, hľadá v `odtlacky.dat`). Ostatní vidia výzvu na registráciu. Rozhodol Michal 21. 12. 2026.
- Po zmene vždy otestuj: bez cookie ukáže bránu (a v kóde nie je odkaz na YouTube), po registrácii ukáže záznam.

## Postup pri zmene
- Každú zmenu skontrolovať na mobile (390 px) aj počítači, bez chýb v konzole.
- Kontrolovať aj susedov: celú sekciu a prvky nad a pod zmeneným prvkom, nie len prvok samotný (na mobile sú karty pod sebou a prvky z dvoch kariet sa môžu stretnúť).
- Oranžová je v jednom zábere len na jednom hlavnom tlačidle. Štítky, menovky a odznaky nikdy nemajú tvar ani farbu tlačidla.
- Pred zverejnením na ostrý web ukázať Michalovi náhľad.
- Formuláre: po každej zmene `assets/kompas.js` alebo formulára vyplniť testovacie odoslanie na VŠETKÝCH stránkach s formulárom (Gabor SK a CZ, Šaman, čakacia listina) a skontrolovať, kam človek po odoslaní príde. Každý formulár má vlastnú ďakovnú správu alebo stránku; uvítacia stránka Gabora patrí len k registrácii na Gabora.
- Nový formulár na novej stránke = vyskúšať ho celý od vyplnenia po ďakovnú správu, nie len vzhľad.

## GitHub je jediný zdroj pravdy
- Každý čet, ktorý mení web, najprv spraví `git pull` a na konci svoje zmeny pošle na GitHub (`git push`).
- ZIP na nahratie sa robí len z GitHubu po pushi (`python3 tools/balik.py`).
- Keď čet nemôže zapisovať na GitHub, ZIP nerobí a povie to Michalovi. Inak nahratý ZIP prepíše zmeny z iných četov (13. 12. 2026 sa tak stratila cookie lišta a Meta pixel).

## Články
- Stránky v `clanky/` sa neupravujú ručne: vyrába ich `tools/clanky.py` (spúšťa ho `tools/preklad.py`). Text článku je v `tools/clanky-zdroj/`, zoznam článkov a prepojenia „Čo máme v rukách“ v `tools/clanky.py`.
- Zatiaľ len po slovensky: bloky `<!--LEN-SK-->` v index.html sa do CZ a EN neprenesú.
- Kým má článok `ukazka=True`, stránka má štítok ukážky a noindex. Vetvu `clanky` nezlučovať do main bez Michalovho súhlasu.
- Pri zverejnení ešte presmerovať starú adresu /blog/ na /clanky/ (na hostingu, najprv overiť WordPress).
