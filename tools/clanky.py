# -*- coding: utf-8 -*-
"""
Sekcia Články: vyrobí clanky/index.html (zoznam), stránky článkov, a pás „Najnovší článok“ na úvodnej stránke.
Hlavičku a pätičku si berie z index.html, aby sa menu a kontakty menili na jednom mieste.

Nový článok: 1) text do tools/clanky-zdroj/<adresa>.html, 2) záznam do CLANKY nižšie (najnovší prvý),
3) python3 tools/preklad.py (spustí aj tento skript).

Značky v texte článku:
  [[1]]                odkaz na zdroj č. 1 a späť
  [[RUKY:kluc|text]]   rámik „Čo máme v rukách“ s prepojením na miesto na webe (CESTY)
  [[GRAF]]             graf svetovej teploty
"""
import os, re, json, hashlib

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZDROJ = os.path.join(KOREN, 'tools', 'clanky-zdroj')
WEB = 'https://kompasregeneracie.sk/'

CLANKY = [
    dict(adresa='ako-sa-zorientovat-v-2027', tema='Svet',
         nadpis='Svet sa trasie. Poďme postaviť lepší.',
         podnadpis='Ako sa chcem zorientovať v roku 2027',
         veta='AI, klíma, mier, elektrina a ceny sa hýbu naraz. Hľadám, ako spolu súvisia a čo máme vo vlastných rukách.',
         autor='Michal Marguš', datum='2026-12-30', uprava='2026-12-30', minuty=17,
         foto='svitanie', sirky=(800, 1400), alt='Kresba: svitanie nad horami',
         # zastávky: (kotva kapitoly, krátky názov, veta pri prechode); kapitoly medzi nimi patria k predošlej zastávke
         zastavky=(('ai', 'Umelá inteligencia', ''), ('clovek', 'Človek', ''), ('klima', 'Klíma', ''), ('mier', 'Vojny a mier', ''),
                   ('elektrina', 'Elektrina a voda', 'Polovicu máš za sebou.'), ('peniaze', 'Peniaze', ''),
                   ('suvislosti', 'Čo to spája', 'Témy máš za sebou. Teraz to, čo ich spája.'), ('nove', 'Čo sa rodí', 'Posledná zastávka. Tá o nádeji.')),
         ukazka=False),   # ukazka=True: pracovná verzia, vyhľadávače ju neindexujú
]

# Prepojenia „z článku do života“. Len miesta, ktoré na webe naozaj sú.
CESTY = {
    'farmar':    ('Mapa prepojenia: ľudia a lokálni farmári vo vašom okolí', '#co-robime'),
    'stol':      ('Podujatia s diskusiou, kde môže hovoriť každý', '#pripravujeme'),
    'susedia':   ('Mapa prepojenia: nájsť ľudí nablízku', '#co-robime'),
    'telo':      ('Telo ako kompas s Dorothe Trassl', WEB + 'najdi-v-sebe-pokoj/'),
    'zrucnosti': ('Vzdelávacie stretnutia ku komunitnému blueprintu', 'komunita/#blueprint'),
    'spolu':     ('Komunita a ekodedina', 'komunita/'),
}

MESIACE = 'januára februára marca apríla mája júna júla augusta septembra októbra novembra decembra'.split()

def datum(d):
    r, m, den = d.split('-')
    return f'{int(den)}. {MESIACE[int(m)-1]} {r}'

def citaj(*c):
    return open(os.path.join(KOREN, *c), encoding='utf-8').read()

def verzia(c):
    return hashlib.md5(open(os.path.join(KOREN, c), 'rb').read()).hexdigest()[:8]

def prepis(html, p):
    """Odkazy z úvodnej stránky prepočíta pre stránku o úroveň (či dve) hlbšie."""
    def f(m):
        a, h = m.group(1), m.group(2)
        if re.match(r'(https?:|mailto:|tel:|data:|/)', h): return m.group(0)
        if h == './': h = p
        else: h = p + h
        return f'{a}="{h}"'
    return re.sub(r'\b(href|src)="([^"]*)"', f, html)

def kostra(p, titulok, popis, adresa, obrazok, obsah, navyse='', robots=False, telo='', skript=False):
    s = citaj('index.html')
    hl = s[s.index('<header class="hlavicka"'):s.index('</header>') + 9]
    hl = re.sub(r'<!--JAZYKY-->.*?<!--/JAZYKY-->', '', hl, flags=re.S)
    hl = re.sub(r'\s*<a class="tl tl--hlavne tl--male hlavicka__cta".*?</a>', '', hl, flags=re.S)
    hl = re.sub(r'\s*<!-- MOBIL: ikonka jazyka.*?(?=<button class="menu-tl")', '\n      ', hl, flags=re.S)
    hl = re.sub(r'\s*<!-- do 17\. 12\..*?-->\s*<a class="tl tl--hlavne".*?</a>', '', hl, flags=re.S)
    hl = hl.replace('<a href="clanky/">Články</a>', '<a href="clanky/" aria-current="page">Články</a>')
    pata = s[s.index('<footer class="paticka">'):s.index('</footer>', s.index('<footer class="paticka">')) + 9]
    pata = re.sub(r'\s*<p class="semienko no-js-skry">.*?</p>', '', pata, flags=re.S)
    pata = re.sub(r'<!--LEN-INE.*?LEN-INE-->', '', pata, flags=re.S)
    hlava_dalej = s[s.index('<link rel="preconnect"'):s.index('<!--\n  ÚVODNÁ')]
    ikona = re.search(r'<link rel="icon"[^>]*>', s).group(0)
    umami = re.search(r'<script defer src="https://cloud\.umami\.is.*?</script>\n<script defer src="/assets/suhlas\.js[^>]*></script>', s, re.S).group(0)
    e = lambda t: t.replace('&', '&amp;').replace('"', '&quot;')
    return f'''<!DOCTYPE html>
<html lang="sk" data-mobil-ticho>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulok)} · Kompas Regenerácie</title>
<meta name="description" content="{e(popis)}">
{'<meta name="robots" content="noindex">' if robots else ''}
<link rel="canonical" href="{WEB}{adresa}">
<meta name="theme-color" content="#fffbf6">
{ikona}
<meta property="og:locale" content="sk_SK">
<meta property="og:site_name" content="Kompas Regenerácie">
<meta property="og:url" content="{WEB}{adresa}">
<meta property="og:title" content="{e(titulok)}">
<meta property="og:description" content="{e(popis)}">
<meta property="og:image" content="{WEB}{obrazok}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{navyse}
<script>document.documentElement.classList.add('js')</script>
{hlava_dalej.strip()}
<link rel="stylesheet" href="{p}assets/kompas.css?v={verzia('assets/kompas.css')}">
{umami}
</head>
<body class="stranka-clankov{telo}">
<div class="pasik-hore" aria-hidden="true"></div>
<a class="preskoc" href="#obsah">Preskočiť na obsah</a>
<canvas id="podhubie" class="dych-jas" aria-hidden="true"></canvas>
{prepis(hl, p)}
<main id="obsah">
{obsah}
</main>
<section class="sekcia tma clanky-pata" data-tma>
{prepis(pata, p)}
</section>
<script src="{p}assets/kompas.js?v={verzia('assets/kompas.js')}"></script>
{f'<script src="{p}assets/clanky.js?v={verzia("assets/clanky.js")}"></script>' if skript else ''}
</body>
</html>
'''

def obrazok(c, p, sizes, lazy=True, trieda=''):
    zdroje = ', '.join(f'{p}clanky/obrazky/{c["foto"]}-{w}.webp {w}w' for w in c['sirky'])
    return (f'<img{trieda} src="{p}clanky/obrazky/{c["foto"]}-{c["sirky"][0]}.webp" srcset="{zdroje}" sizes="{sizes}" '
            f'alt="{c["alt"]}" width="1400" height="933"{" loading=\"lazy\"" if lazy else ""}>')

def udaje(c):
    return f'{c["autor"]} · <time datetime="{c["datum"]}">{datum(c["datum"])}</time> · {c["minuty"]} min čítania'

def karta(c, p, velka, odkaz='Čítať článok', uroven='h2'):
    return f'''<article class="karta clanok-karta{' clanok-karta--velka' if velka else ''}">
  <a class="clanok-karta__foto" href="{p}clanky/{c['adresa']}/" tabindex="-1" aria-hidden="true">{obrazok(c, p, '(min-width:900px) 560px, 100vw')}</a>
  <div class="clanok-karta__telo">
    <p class="stitok">{c['tema']}</p>
    <{uroven}>{c['nadpis']}</{uroven}>
    <p>{c['veta']}</p>
    <p class="clanok-udaje">{udaje(c)}</p>
    <a class="odkaz" href="{p}clanky/{c['adresa']}/">{odkaz}<span class="skryte">: {c['nadpis']}</span></a>
  </div>
</article>'''

def newsletter(p):
    s = citaj('index.html')
    a = s.index('<section class="sekcia newsletter-pas"')
    return prepis(s[a:s.index('</section>', a) + 10], p)

def stranka_clanku(c):
    p = '../../'
    t = citaj('tools', 'clanky-zdroj', c['adresa'] + '.html')
    casti = t.split('<!--ZDROJE-->')
    text, zdroje = casti[0], [r for r in casti[1].strip().split('\n') if r.strip()]
    pouzite = set()
    def cislo(m):
        n = m.group(1); prve = n not in pouzite; pouzite.add(n)
        kotva = f' id="z{n}"' if prve else ''
        return f'<sup class="pozn"><a{kotva} href="#zdroj-{n}" aria-label="Zdroj {n}">{n}</a></sup>'
    text = re.sub(r'\[\[(\d+)\]\]', cislo, text)
    def ruky(m):
        nazov, kam = CESTY[m.group(1)]
        kam = kam if kam.startswith('http') else p + kam
        return f'''<aside class="ruky" aria-label="Čo máme v rukách">
  <p class="ruky__nazov">Čo máme v rukách</p>
  <p>{m.group(2)}</p>
</aside>'''
    text = re.sub(r'\[\[RUKY:(\w+)\|(.*?)\]\]', ruky, text, flags=re.S)
    text = text.replace('[[GRAF]]', citaj('tools', 'clanky-zdroj', 'graf.svg')).replace('[[P]]', p)
    for zn, sub in (('[[KORIDOR]]', 'koridor.svg'), ('[[MAPA]]', 'mapa.svg'), ('[[SUVISLOSTI]]', 'suvislosti.svg'), ('[[DATACENTRA]]', 'datacentra.svg')):
        text = text.replace(zn, citaj('tools', 'clanky-zdroj', sub))
    kap = re.findall(r'<h2 id="([^"]+)">(.*?)<a class="kotva"', text)
    obsah_kap = ''.join(f'<li><a href="#{i}">{n.strip()}</a></li>' for i, n in kap)
    # zastávky: číslo, názov a minúty nad kapitolou, prehľad na začiatku a lišta čítania (assets/clanky.js)
    zast = c.get('zastavky', ())
    if zast:
        kde = [text.index(f'<h2 id="{k}"') for k, _, _ in zast] + [len(text)]
        slova = lambda h: len(re.sub(r'<[^>]+>', ' ', re.sub(r'<(svg|sup)\b.*?</\1>', ' ', h, flags=re.S)).split())
        pocty = [slova(text[a:b]) for a, b in zip(kde, kde[1:])]
        uvod = slova(text[:kde[0]]); spolu = uvod + sum(pocty)
        minuty = [max(1, round(c['minuty'] * w / spolu)) for w in pocty]
        for i in reversed(range(len(zast))):
            k, n, veta = zast[i]
            veta = f'<span class="zastavka__veta">{veta}</span>' if veta else ''
            text = text[:kde[i]] + f'<p class="zastavka">{veta}<span class="zastavka__kde">{i+1} z {len(zast)} · {n} · {minuty[i]} min</span></p>\n' + text[kde[i]:]
        polozky = ''.join(f'<li><a href="#{k}" data-slova="{w}"><b>{i}</b><span>{n}</span><small>{m} min</small></a></li>' for i, ((k, n, _), w, m) in enumerate(zip(zast, pocty, minuty), 1))
        prehlad = f'<nav class="zastavky" aria-label="Zastávky článku"><p class="zastavky__nadpis">{len(zast)} zastávok, {c["minuty"]} minút</p><ol>{polozky}</ol></nav>'
        lista = f'<div class="citanie" data-uvod="{uvod}" hidden><button type="button" aria-expanded="false" aria-controls="citanie-zoznam"><span class="citanie__kde"></span><span class="citanie__ostava"></span></button><div class="citanie__pas" aria-hidden="true"></div><ol class="citanie__zoznam" id="citanie-zoznam" hidden></ol></div>'
    else:
        prehlad = f'<details class="v-clanku"><summary>V článku</summary><ol>{obsah_kap}</ol></details>'
        lista = '<div class="citanie-ukazovatel" aria-hidden="true" hidden><span></span></div>\n<p class="citanie-ostava" hidden></p>'
    zoznam = ''.join(f'<li id="zdroj-{i}">{r} <a class="spat" href="#z{i}" aria-label="Späť do textu">↑</a></li>' for i, r in enumerate(zdroje, 1))
    url = f'{WEB}clanky/{c["adresa"]}/'
    ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": c['nadpis'], "description": c['veta'],
                     "image": f'{WEB}clanky/obrazky/{c["adresa"]}-og.jpg', "datePublished": c['datum'], "dateModified": c['uprava'],
                     "author": {"@type": "Person", "name": c['autor']}, "publisher": {"@type": "Organization", "name": "Kompas Regenerácie"},
                     "mainEntityOfPage": url}, ensure_ascii=False)
    navyse = (f'<meta property="og:type" content="article">\n<meta property="article:published_time" content="{c["datum"]}">\n'
              f'<meta property="article:modified_time" content="{c["uprava"]}">\n<script type="application/ld+json">{ld}</script>')
    dalsie = [d for d in CLANKY if d is not c]
    dalsi = karta(dalsie[0], p, False) if dalsie else f'<p class="clanky-este">Ďalší článok pripravujeme. <a class="odkaz" href="{p}clanky/">Všetky články</a></p>'
    ukazka = '<p class="ukazka-pas"><span class="doplnit">Návrh na schválenie · nie je zverejnené</span></p>' if c['ukazka'] else ''
    mail = f'mailto:?subject={c["nadpis"]}&amp;body={url}'.replace(' ', '%20')
    obsah = f'''{lista}
<article class="clanok" data-minuty="{c['minuty']}">
<header class="clanok-uvod obal obal--uzky" data-ticho>
  {ukazka}
  <p class="stitok"><a href="{p}clanky/">Články</a> · {c['tema']}</p>
  <h1>{c['nadpis']}</h1>
  <p class="clanok-podnadpis">{c['podnadpis']}</p>
  <div class="autor"><img src="{p}clanky/obrazky/michal-160.webp" alt="" width="160" height="200"><p class="clanok-udaje"><strong>{c['autor']}</strong><br><time datetime="{c['datum']}">{datum(c['datum'])}</time> · {c['minuty']} min čítania</p></div>
</header>
<figure class="nadych-foto">{obrazok(c, p, '(min-width:1180px) 1120px, 100vw', lazy=False)}</figure>
<div class="clanok-text obal obal--uzky">
{prehlad}
{text}
<details class="clanok-zdroje"><summary>Zdroje ({len(zdroje)})</summary><ol>{zoznam}</ol></details>
<div class="clanok-koniec">
  <p class="citat">Napadol ti niekto? Pošli mu tento článok.</p>
  <div class="tlacidla">
    <a class="tl tl--hlavne zdielat" href="{mail}" data-umami-event="zdielanie-clanku">Poslať niekomu</a>
    <a class="tl tl--druhe" href="{p}#pripravujeme">Najbližšie podujatia</a>
  </div>
  <p class="zdielat__sprava" role="status" aria-live="polite"></p>
</div>
</div>
</article>

<section class="sekcia" aria-labelledby="n-dozivota">
  <div class="obal">
    <div class="hlava"><p class="stitok">Z článku do života</p><h2 id="n-dozivota">Nemusíte na to byť sami.</h2></div>
    <ul class="stupne cesty">
      <li class="karta"><h3>Zažite</h3><p>Podujatia, filmy s diskusiou a stretnutia s ľuďmi, ktorí sa pýtajú podobné otázky.</p><p class="odkazy"><a class="odkaz" href="{p}#pripravujeme">Najbližšie podujatia</a></p></li>
      <li class="karta karta--salvia"><h3>Prepojte sa</h3><p>Mapa prepojenia, ktorú tvoríme so Spolužijeme: ľudia vo vašom okolí, stretnutia aj lokálni farmári.</p><p><span class="cip">Zatiaľ na pozvanie</span></p><a class="odkaz" href="{p}#spojme-sa">Chcem pozvánku</a></li>
      <li class="karta karta--hlbsia"><h3>Vzdelávajte sa</h3><p>Naučiť sa lepšie rozumieť sebe, svojmu telu aj ľuďom okolo seba.</p><a class="odkaz" href="{WEB}najdi-v-sebe-pokoj/">Telo ako kompas</a></li>
      <li class="karta karta--tmava"><h3>Žite to</h3><p>Ekodedina a ekokomunitné bývanie. Spolu píšeme návod a hľadáme pozemok.</p><a class="odkaz" href="{p}komunita/">Komunita a ekodedina</a></li>
    </ul>
  </div>
</section>
{newsletter(p)}
<section class="sekcia" aria-label="Ďalší článok"><div class="obal obal--uzky">{dalsi}</div></section>'''
    return kostra(p, c['nadpis'], c['veta'], f'clanky/{c["adresa"]}/', f'clanky/obrazky/{c["adresa"]}-og.jpg',
                  obsah, navyse, robots=c['ukazka'], telo=' stranka-clanku', skript=True)

def zoznam():
    p = '../'
    prvy, dalsie = CLANKY[0], CLANKY[1:]
    temy = ''
    if len(CLANKY) >= 6:   # filter podľa tém až od šiesteho článku
        temy = '<nav class="temy-filter" aria-label="Témy">' + ''.join(f'<a href="#{t}">{t}</a>' for t in sorted({c['tema'] for c in CLANKY})) + '</nav>'
    mriezka = f'<div class="mriezka clanky-mriezka">{"".join(karta(c, p, False) for c in dalsie)}</div>' if dalsie else ''
    obsah = f'''<section class="clanky-uvod" data-ticho><div class="obal">
  <p class="stitok">Články</p>
  <h1>Zápisky z cesty</h1>
  <p class="uvodny">Dlhšie texty o tom, čo sa deje vo svete, u nás a v nás.</p>
</div></section>
<section class="sekcia" aria-label="Zoznam článkov"><div class="obal">{temy}{karta(prvy, p, True)}{mriezka}</div></section>
{newsletter(p)}'''
    return kostra(p, 'Články', 'Dlhšie texty o tom, čo sa deje vo svete, u nás a v nás.', 'clanky/',
                  f'clanky/obrazky/{prvy["adresa"]}-og.jpg', obsah, '<meta property="og:type" content="website">',
                  robots=all(c['ukazka'] for c in CLANKY))

def pas_na_uvode():
    s = citaj('index.html')
    pas = f'''<!--PAS-CLANKY-->
<section class="sekcia" id="clanok" aria-labelledby="n-clanok">
  <div class="obal">
    <div class="hlava" data-rast><p class="stitok">Z&nbsp;Článkov</p><h2 id="n-clanok">Najnovší článok</h2></div>
    {karta(CLANKY[0], '', True, uroven='h3')}
  </div>
</section>
<!--/PAS-CLANKY-->'''
    s2 = re.sub(r'<!--PAS-CLANKY-->.*?<!--/PAS-CLANKY-->', lambda m: pas, s, flags=re.S)
    if s2 != s: open(os.path.join(KOREN, 'index.html'), 'w', encoding='utf-8').write(s2)

def vyrob():
    pas_na_uvode()
    for c in CLANKY:
        os.makedirs(os.path.join(KOREN, 'clanky', c['adresa']), exist_ok=True)
        open(os.path.join(KOREN, 'clanky', c['adresa'], 'index.html'), 'w', encoding='utf-8').write(stranka_clanku(c))
    open(os.path.join(KOREN, 'clanky', 'index.html'), 'w', encoding='utf-8').write(zoznam())
    print('hotovo: clanky/')

if __name__ == '__main__':
    vyrob()
