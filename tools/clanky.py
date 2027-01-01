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
from urllib.parse import quote

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZDROJ = os.path.join(KOREN, 'tools', 'clanky-zdroj')
WEB = 'https://kompasregeneracie.sk/'

CLANKY = [
    dict(adresa='ako-sa-zorientovat-v-2027', tema='Svet',
         nadpis='Svet sa trasie. Poďme postaviť lepší.',
         podnadpis='Ako sa chcem zorientovať v roku 2027',
         veta='AI, klíma, mier, kyberútoky a ceny sa hýbu naraz. Hľadám, ako spolu súvisia a čo máme vo vlastných rukách.',
         autor='Michal Marguš', datum='2027-01-01', uprava='2027-01-01', minuty=19,
         foto='svitanie', sirky=(800, 1400), alt='Kresba: svitanie nad horami',
         # zastávky: (kotva kapitoly, krátky názov, veta pri prechode); kapitoly medzi nimi patria k predošlej zastávke
         zastavky=(('ai', 'Umelá inteligencia', ''), ('clovek', 'Človek', ''), ('klima', 'Klíma', ''), ('mier', 'Vojny a mier', ''),
                   ('elektrina', 'Kyberútoky', 'Polovicu máš za sebou.'), ('peniaze', 'Peniaze', ''),
                   ('suvislosti', 'Čo to spája', 'Témy máš za sebou. Teraz to, čo ich spája.'), ('kompas', 'Kompas', ''), ('nove', 'Čo sa rodí', 'Posledná zastávka. Tá o nádeji.')),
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

# ikonky na zdieľanie: obyčajné odkazy, bez skriptov a sledovania zo sietí
IKONKY = {
    'facebook': 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z',
    'whatsapp': 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z',
    'linkedin': 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z',
}

def zdielanie(url, nadpis):
    u, t = quote(url, safe=''), quote(f'{nadpis} {url}', safe='')
    siete = (('facebook', 'Facebook', f'https://www.facebook.com/sharer/sharer.php?u={u}'),
             ('whatsapp', 'WhatsApp', f'https://wa.me/?text={t}'),
             ('linkedin', 'LinkedIn', f'https://www.linkedin.com/sharing/share-offsite/?url={u}'))
    odkazy = ''.join(f'<li><a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="Zdieľať na {n}" data-umami-event="zdielanie-{k}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{IKONKY[k]}"/></svg><span>{n}</span></a></li>' for k, n, h in siete)
    kopia = '<li class="len-js"><button type="button" class="kopirovat" data-umami-event="zdielanie-kopia"><svg viewBox="0 0 24 24" aria-hidden="true" class="ciary"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3.2-3.2a4.5 4.5 0 0 0-6.4-6.4L12 5.6M14 10a4.5 4.5 0 0 0-6.4 0l-3.2 3.2a4.5 4.5 0 0 0 6.4 6.4l1.2-1.2"/></svg><span>Kopírovať odkaz</span></button></li>'
    return f'<ul class="siete" aria-label="Zdieľať článok">{odkazy}{kopia}</ul>'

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
            veta = f'<p class="zastavka__veta">{veta}</p>' if veta else ''
            pas = ''.join('<i class="je"></i>' if x <= i else '<i></i>' for x in range(len(zast)))
            text = text[:kde[i]] + f'<div class="zastavka"><div class="zastavka__vnutro"><b class="zastavka__cislo" aria-hidden="true">{i+1}</b><div><p class="zastavka__kde">Zastávka {i+1} z {len(zast)} · {minuty[i]} min</p><p class="zastavka__tema">{n}</p></div>{veta}<div class="zastavka__pas" aria-hidden="true">{pas}</div></div></div>\n' + text[kde[i]:]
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
  <div class="autor"><img src="{p}clanky/obrazky/michal-160.webp" alt="" width="160" height="200"><p class="clanok-udaje"><strong>{c['autor']}</strong><br><time datetime="{c['datum']}">{datum(c['datum'])}</time> · {c['minuty']} min čítania<span class="citatelia" hidden></span></p></div>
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
  </div>
  <p class="siete__nadpis">Alebo ho zdieľaj</p>
  {zdielanie(url, c['nadpis'])}
  <p class="zdielat__sprava" role="status" aria-live="polite"></p>
</div>
</div>
</article>

{'' if 'value="novinky"' in text else newsletter(p).replace('tl tl--hlavne', 'tl tl--tmave')}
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
