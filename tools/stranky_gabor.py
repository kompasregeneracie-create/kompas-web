# -*- coding: utf-8 -*-
"""
Vyrobí podstránky Gaborovho večera po registrácii (slovenčina):

  gabor-qa/vitajte/index.html              uvítacia stránka po registrácii (a z mailu M1)
  gabor-qa/dakujeme-za-podporu/index.html  sem vráti Stripe po dare
  gabor-qa/kruh/potvrdit/index.html        potvrdenie miesta v Kruhu (z mailu M1B)
  gabor-qa/kruh/uvolnit/index.html         uvoľnenie miesta v Kruhu (z mailu M1B)
  gabor-qa/gabor-mate-adhd.ics             večer do kalendára

  python3 tools/stranky_gabor.py   (potom python3 tools/preklad.py kvôli ?v= pri štýloch)

Texty sa upravujú tu, nie v hotových HTML súboroch.
"""
import os, urllib.parse

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STRIPE = {
    '20 €': 'https://donate.stripe.com/4gMdRa9Qt4dH59dcIT6kg05',
    '10 €': 'https://donate.stripe.com/6oU3cwgeRaC559d6kv6kg04',
    '5 €': 'https://donate.stripe.com/3cIbJ2bYB11v6dh9wH6kg03',
    'Iná suma': 'https://donate.stripe.com/14AeVe2o1h0tbxB5gr6kg02',
}
POZVANKA = ('Ahoj, vo štvrtok 17. 12. o 18:00 je online večer s Gaborom Matém o ADHD, zadarmo. '
            'Nepozrieme si ho spolu? Registrácia je tu: https://kompasregeneracie.sk/gabor-qa/')
GOOGLE = 'https://calendar.google.com/calendar/render?' + urllib.parse.urlencode({
    'action': 'TEMPLATE',
    'text': 'Gabor Maté: Porozumieť ADHD (online)',
    'dates': '20261217T170000Z/20261217T183000Z',
    'details': 'Online večer s Gaborom Matém o ADHD. Odkaz na pripojenie vám pošleme e-mailom v deň večera. https://kompasregeneracie.sk/gabor-qa/',
    'location': 'https://kompasregeneracie.sk/gabor-qa/',
})

KRIZA = '''<div class="kriza">
      <p><strong>Ak sa cítite v&nbsp;kríze, obráťte sa prosím hneď na odbornú pomoc:</strong></p>
      <ul>
        <li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, aj chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li>
        <li>Česko: Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a> (nonstop)</li>
        <li>V&nbsp;ohrození života volajte <a href="tel:112">112</a>.</li>
      </ul>
    </div>'''

CSS = '''
.hlavicka--jednoducha .obal{display:flex;justify-content:space-between;align-items:center;gap:12px}
.hlavicka--jednoducha .cip{white-space:nowrap}
.vitaj{padding:clamp(48px,8vw,88px) 0 0;text-align:center;position:relative;overflow:hidden}
.vitaj--bez-siete{padding-bottom:clamp(44px,7vw,72px)}
.vitaj h1{font-size:clamp(2.3rem,6vw,3.8rem);margin:0 auto 14px;max-width:16ch}
.vitaj .uvodny{color:rgba(255,251,246,.86);max-width:36ch;margin:0 auto}
.cislo-svetla{display:inline-block;margin:20px 0 0;font-weight:600;font-size:clamp(1.05rem,2vw,1.25rem)}
.cislo-svetla b{color:#ffcf8a}
.vysvetlenie{color:rgba(255,251,246,.72);font-size:.95rem;line-height:1.6;max-width:36ch;margin:8px auto 0}
.nebo{position:relative;height:200px;margin-top:10px}
.nebo i{position:absolute;width:5px;height:5px;border-radius:50%;background:rgba(255,236,200,.55)}
.nebo i.ja{width:14px;height:14px;background:#ffd79a;box-shadow:0 0 0 6px rgba(255,207,138,.18),0 0 0 16px rgba(255,207,138,.08);left:50%;top:44%;transform:translate(-50%,-50%)}
.nebo svg{position:absolute;inset:0;width:100%;height:100%}
.kroky{max-width:720px;margin:0 auto;padding:clamp(36px,6vw,64px) clamp(20px,5vw,40px) 72px;display:flex;flex-direction:column;gap:18px}
.kroky__uvod{text-align:center;margin:18px 0 6px}
.kroky__uvod p{color:#557359;font-size:.98rem;margin:6px 0 0}
.krok{background:#fff;border-radius:22px;padding:clamp(22px,3.5vw,30px);box-shadow:var(--tien);display:grid;grid-template-columns:38px 1fr;gap:4px 16px}
.krok>*:not(.krok__c){grid-column:2}
.krok__c{grid-row:span 3;width:38px;height:38px;border-radius:50%;background:var(--les);color:var(--krem);display:flex;align-items:center;justify-content:center;font-weight:700}
.krok h2{font-size:clamp(1.35rem,2.6vw,1.65rem);margin:4px 0 6px}
.krok p{margin:0;font-size:.98rem;line-height:1.6}
.krok .tlacidla{margin-top:16px}
.krok--tichy{background:var(--salvia-jemna);box-shadow:none}
.krok--tichy .krok__c{background:var(--salvia)}
.posleme{background:var(--salvia-jemna);border-radius:22px;padding:clamp(22px,3.5vw,30px)}
.posleme h2{font-size:clamp(1.2rem,2.3vw,1.4rem);margin:0 0 8px}
.posleme p{margin:0;font-size:.98rem;line-height:1.6}
.posleme .malo{margin-top:12px;font-size:.88rem;opacity:.85}
.zoznam-posleme{margin:10px 0 0;padding-left:1.2em;font-size:.98rem;line-height:1.6}
.tlacidla--pod{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
.odkaz-jemny{font-size:.95rem}
.pozn{font-size:.86rem;color:#557359;margin-top:10px!important}
.cipy{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.vol{position:relative}
.vol input{position:absolute;opacity:0;pointer-events:none}
.vol span{border:1.5px solid #cfdcd2;background:var(--krem);color:var(--les);border-radius:999px;padding:10px 16px;font:600 .94rem/1.3 var(--pismo-text);display:inline-flex;gap:8px;align-items:center;cursor:pointer;text-align:left}
.vol input:checked+span{background:var(--les);border-color:var(--les);color:var(--krem)}
.vol input:checked+span::before{content:"✓";font-weight:700;color:#ffcf8a}
.vol input:focus-visible+span{outline:3px solid var(--oranz);outline-offset:2px}
.male-odkazy{display:flex;gap:16px;flex-wrap:wrap;margin-top:12px;font-size:.9rem;font-weight:600}
.male-odkazy a{border-bottom:1.5px solid var(--salvia);text-decoration:none;color:inherit}
.stav{display:block;margin-top:12px;font-size:.9rem;font-weight:600;color:#557359;min-height:1.2em}
.sprava{background:var(--piesok);border-radius:14px;padding:14px 16px;font-size:.92rem;line-height:1.55;margin-top:14px}
.sumy{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.sumy .tl{min-width:84px;justify-content:center}
.drobne{font-size:.82rem;color:#557359;margin-top:12px!important;line-height:1.5}
.suhlas2{display:flex;gap:12px;align-items:flex-start;margin-top:14px;font-size:.95rem;cursor:pointer}
.suhlas2 input{width:22px;height:22px;margin-top:2px;accent-color:var(--les);flex:none}
.myslienka{background:var(--broskyna);border-radius:26px;padding:clamp(26px,4.5vw,40px)}
.myslienka .stitok{margin-bottom:12px}
.myslienka blockquote{margin:0;font-family:var(--pismo-nadpis);font-weight:600;font-size:clamp(2rem,5vw,2.8rem);line-height:1.08}
.myslienka .zdroj{font-size:.88rem;color:#3c5553;margin:10px 0 18px}
.myslienka p{margin:0 0 12px;font-size:1rem;line-height:1.65}
.pribeh{background:#fff;border-radius:26px;padding:clamp(24px,4vw,36px);box-shadow:var(--tien);margin-top:18px}
.pribeh .stitok{margin-bottom:12px}
.pribeh p{margin:0 0 12px;font-size:1rem;line-height:1.65}
.pribeh .podpis{font-family:var(--pismo-nadpis);font-weight:600;font-size:1.2rem;margin:4px 0 0}
.myslienka .otazka{background:rgba(255,255,255,.6);border-radius:14px;padding:14px 16px;font-weight:600;margin-top:16px}
.myslienka .dalsie{font-size:.86rem;color:#3c5553;margin:14px 0 0}
.kto{background:var(--salvia-jemna);border-radius:22px;padding:clamp(22px,3.5vw,30px)}
.kto img{height:30px;width:auto;opacity:.7;margin-bottom:12px}
.kto h2{font-size:clamp(1.2rem,2.4vw,1.45rem);margin:0 0 6px}
.kto p{margin:0;font-size:.95rem;line-height:1.6}
.zaver{text-align:center;color:#3c5553;font-size:.95rem;margin-top:10px}
.zaver a{font-weight:600}
.karta-cas{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:16px}
.karta-cas div{background:var(--salvia-jemna);border-radius:14px;padding:12px;text-align:center}
.karta-cas b{display:block;font-size:1.3rem}
.karta-cas span{font-size:.82rem;color:#557359}
.dohody{margin:12px 0 0;padding-left:20px;line-height:1.6}
.dohody li{margin-bottom:6px}
.kriza{font-size:.88rem;line-height:1.55}
.kriza ul{padding-left:20px;margin:8px 0 0}
.kriza p{margin:0}
textarea.pole{width:100%;min-height:110px;border:1.5px solid #cfdcd2;border-radius:14px;padding:12px 14px;font:inherit;background:var(--krem);margin-top:12px;resize:vertical}
.chyba-kod{background:var(--broskyna);border-radius:18px;padding:20px 22px}
[hidden]{display:none!important}
@media (max-width:520px){.karta-cas{gap:6px}.karta-cas div{padding:10px 4px}.karta-cas b{font-size:1.1rem}}
'''

def stranka(cesta, titul, popis, telo, skript=''):
    hlbka = cesta.count('/')
    html = f'''<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titul} · Kompas Regenerácie</title>
<meta name="description" content="{popis}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#183533">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Ccircle cx='20' cy='20' r='18.5' fill='%23fffbf6' stroke='%23183533' stroke-width='1.5'/%3E%3Cpath d='M20 5l3.4 11.6L35 20l-11.6 3.4L20 35l-3.4-11.6L5 20l11.6-3.4z' fill='%23183533'/%3E%3C/svg%3E">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<!-- Vyrobené cez tools/stranky_gabor.py, texty uprav tam. -->
<link rel="stylesheet" href="/assets/kompas.css?v=0">
<style>{CSS}</style>
<script defer src="https://cloud.umami.is/script.js" data-website-id="b1449ffb-ae8c-48b8-b8af-92217741756c" data-domains="kompasregeneracie.sk,www.kompasregeneracie.sk"></script>
</head>
<body class="stranka-podujatia">
<header class="hlavicka hlavicka--jednoducha">
  <div class="obal">
    <a class="logo" href="/gabor-qa/" aria-label="Späť na stránku večera"><img src="/assets/logo.png?v=2" alt="Kompas Regenerácie" width="705" height="96"></a>
    <span class="cip">17. 12. · 18:00</span>
  </div>
</header>
<main id="obsah">
{telo}
</main>
<div class="tma"><footer class="paticka">
  <div class="obal">
    <a class="logo" href="/"><img src="/assets/logo-svetle.png?v=2" alt="Kompas Regenerácie" width="705" height="96"></a>
    <p class="paticka__kontakt"><a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
  </div>
  <div class="obal paticka__odkazy">
    <nav aria-label="Ďalšie stránky"><a href="/gabor-qa/">Stránka večera</a><a href="/">Úvodná stránka</a></nav>
    <nav class="paticka__pravne" aria-label="Právne informácie"><a href="https://kompasregeneracie.sk/ochrana-sukromia/">Ochrana súkromia</a></nav>
  </div>
</footer></div>
<script>
function kompasKod(){{ try {{ return new URLSearchParams(location.search).get('k') || ''; }} catch(e) {{ return ''; }} }}
function kompasPosli(url, data){{
  var fd = new FormData(); for (var k in data) {{ var v = data[k]; if (Array.isArray(v)) v.forEach(function(x){{ fd.append(k + '[]', x); }}); else fd.append(k, v); }}
  return fetch(url, {{method:'POST', body:fd, headers:{{'Accept':'application/json'}}}}).then(function(r){{ return r.json(); }});
}}
function kompasMeraj(n, d){{ try {{ if (window.umami) umami.track(n, d || {{}}); }} catch(e) {{}} }}
{skript}
</script>
</body>
</html>
'''
    cesta_full = os.path.join(KOREN, cesta)
    os.makedirs(os.path.dirname(cesta_full), exist_ok=True)
    open(cesta_full, 'w', encoding='utf-8').write(html)
    print('hotovo:', cesta)

# ---------------------------------------------------------------- UVÍTACIA STRÁNKA
SIET = '''<div class="nebo" aria-hidden="true">
    <svg viewBox="0 0 1000 200" preserveAspectRatio="none"><g fill="none" stroke="rgba(142,170,147,.32)" stroke-width="1.2">
      <path d="M500 88 C430 70 360 120 260 96 S110 130 0 110"/><path d="M500 88 C580 60 650 120 760 90 S900 70 1000 104"/>
      <path d="M500 88 C470 140 400 170 330 190"/><path d="M500 88 C540 140 620 160 700 196"/><path d="M500 88 C520 40 560 20 610 0"/><path d="M500 88 C470 50 420 30 380 0"/></g></svg>
    <i style="left:8%;top:50%"></i><i style="left:17%;top:30%"></i><i style="left:26%;top:46%"></i><i style="left:33%;top:78%"></i><i style="left:38%;top:20%"></i>
    <i style="left:62%;top:22%"></i><i style="left:69%;top:56%"></i><i style="left:75%;top:40%"></i><i style="left:84%;top:66%"></i><i style="left:92%;top:44%"></i>
    <i style="left:14%;top:72%"></i><i style="left:47%;top:86%"></i><i style="left:56%;top:74%"></i><i style="left:88%;top:18%"></i><i style="left:4%;top:24%"></i>
    <i class="ja"></i>
  </div>'''

sumy = ''.join(f'<a class="tl {"tl--hlavne" if s != "Iná suma" else "tl--druhe"}" href="{u}" data-suma="{s}">{s}</a>' for s, u in STRIPE.items())

VITAJTE = f'''
<section class="tma vitaj">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD</p>
    <h1 id="nadpis">Ste prihlásení.</h1>
    <p class="uvodny">Vo štvrtok 17. decembra o&nbsp;18:00 sa stretneme online. <a href="/gabor-qa/nazivo/" style="color:inherit">Živé vysielanie otvoríte tu.</a> Odkaz vám pošleme aj e-mailom.</p>
    <p class="cislo-svetla" id="svetielko" hidden></p>
    <p class="vysvetlenie" id="svetielko-vysvetlenie" hidden>Každé svetielko je jeden človek, ktorý sa prihlásil na večer, zo Slovenska aj z&nbsp;Česka. To vaše svieti uprostred. Nie ste v&nbsp;tom sami.</p>
  </div>
  {SIET}
</section>

<div class="kroky">
  <div class="myslienka">
    <p class="stitok">Prvá z&nbsp;piatich Gaborových myšlienok pred večerom</p>
    <blockquote>Nie ste svoja diagnóza.</blockquote>
    <p class="zdroj">Myšlienka z&nbsp;knihy Gabora Matého Rozptýlená myseľ</p>
    <p>Gabor hovorí, že ADHD je niečo, čo človek prežíva, nie to, kým je. Diagnóza dobre pomenuje, čo sa s&nbsp;vami deje, ale nepovie prečo a&nbsp;nepovie nič o&nbsp;tom, aký ste človek.</p>
    <p>Za roztržitosťou, nepokojom či zabúdaním vidí citlivého človeka, ktorý sa kedysi prispôsobil svojmu prostrediu tak, ako vedel. A&nbsp;to, čo sa raz vyvinulo, sa môže vyvíjať ďalej, v&nbsp;každom veku.</p>
    <p class="otazka">Čo by sa zmenilo, keby ste sa takto pozreli na seba alebo na svoje dieťa?</p>
    <p class="dalsie">Ďalšie štyri myšlienky vám pošleme e-mailom do štvrtka.</p>
  </div>

  <div class="pribeh">
    <p class="stitok">Ako tento večer vznikol</p>
    <p>V&nbsp;septembri vyšiel v&nbsp;denníku SME článok, ktorý bol voči Gaborovi veľmi kritický. Napísali sme mu, či sa k&nbsp;nemu chce vyjadriť. Nasledovalo veľa mailov a&nbsp;redakcia sa nakoniec rozhodla urobiť s&nbsp;Gaborom veľký rozhovor, ktorý sme pomohli sprostredkovať a&nbsp;ktorý vyšiel začiatkom decembra.</p>
    <p>Keď som na sociálnych sieťach napísal, že pripravujeme Gaborovu reakciu, mnohí z&nbsp;vás sa pýtali najmä na to, ako sa jeho pohľad na ADHD zhoduje s&nbsp;tým, čo dnes hovorí veda. Tak sme sa s&nbsp;Gaborom dohodli, že urobíme večer, kde na tieto otázky bude priestor. Spolu s&nbsp;Gaborom sme chceli, aby sa naň mohol pripojiť každý, koho sa téma týka, preto je zadarmo pre ľudí zo Slovenska aj Česka. Pripravujeme ho spolu so Sergejom Károm a&nbsp;jeho praxou Tu a&nbsp;teraz.</p>
    <p class="podpis">Michal</p>
  </div>

  <div class="kroky__uvod">
    <p class="stitok" style="justify-content:center;margin-bottom:6px">Kým sa stretneme</p>
    <h2 style="font-size:clamp(1.7rem,3.4vw,2.3rem)">Pár malých krokov</h2>
    <p>Každý zaberie pár sekúnd a&nbsp;každý môžete preskočiť.</p>
  </div>

  <div class="krok">
    <span class="krok__c">1</span>
    <h2>Pridajte si večer do kalendára</h2>
    <p>Najľahší spôsob, ako na štvrtok nezabudnúť.</p>
    <div class="tlacidla"><a class="tl tl--hlavne" href="/gabor-qa/gabor-mate-adhd.ics" data-kal="ics">Pridať do kalendára</a></div>
    <div class="male-odkazy"><a href="{GOOGLE}" target="_blank" rel="noopener" data-kal="google">Google Kalendár</a><a href="/gabor-qa/gabor-mate-adhd.ics" data-kal="ics">Apple a&nbsp;Outlook</a></div>
  </div>

  <div class="krok" id="krok-dovody" hidden>
    <span class="krok__c">2</span>
    <h2>Ako sa vás téma ADHD týka?</h2>
    <p>Pomôže nám to pripraviť večer aj ďalšie maily tak, aby vám boli bližšie. Môžete označiť viac možností. Odpoveď uložíme k&nbsp;vašej registrácii.</p>
    <div class="cipy" id="dovody">
      <label class="vol"><input type="checkbox" value="adhd"><span>Mám ADHD alebo sa v&nbsp;jeho prejavoch spoznávam</span></label>
      <label class="vol"><input type="checkbox" value="rodic"><span>Som rodič dieťaťa s&nbsp;ADHD alebo jeho prejavmi</span></label>
      <label class="vol"><input type="checkbox" value="blizky"><span>Som partner/ka alebo blízka osoba človeka s&nbsp;ADHD</span></label>
      <label class="vol"><input type="checkbox" value="odbornik"><span>S&nbsp;ADHD sa stretávam v&nbsp;odbornej práci</span></label>
      <label class="vol"><input type="checkbox" value="ine"><span>Iné</span></label>
    </div>
    <label class="suhlas2" style="display:flex;gap:12px;align-items:flex-start;margin:6px 0 16px;font-size:.9rem;cursor:pointer;text-align:left"><input type="checkbox" id="suhlas-zdravie" style="width:22px;height:22px;flex:none;margin-top:2px;accent-color:var(--les)"><span>Súhlasím, aby Kruh Zeme, o.&nbsp;z., spracúval moju odpoveď, aj keď prezrádza niečo o&nbsp;zdraví môjho blízkeho alebo o&nbsp;mojom, na prípravu večera a&nbsp;mailov k&nbsp;nemu. Odpoveď zmažeme najneskôr 31.&nbsp;1.&nbsp;2027. Súhlas môžem kedykoľvek odvolať na michal@kompasregeneracie.sk. <a href="https://kompasregeneracie.sk/ochrana-sukromia/" target="_blank" rel="noopener">Ochrana súkromia</a></span></label>
    <div class="tlacidla"><button class="tl tl--tmave" type="button" id="uloz-dovody">Uložiť</button></div>
    <span class="stav" id="stav-dovody" role="status"></span>
  </div>

  <div class="krok">
    <span class="krok__c" data-cislo>3</span>
    <h2>Je niekto, komu by tento večer pomohol?</h2>
    <p>Spolu sa to lepšie počúva aj potom lepšie rozpráva. Pošlite pozvánku jednému človeku.</p>
    <div class="sprava">„{POZVANKA}“</div>
    <div class="tlacidla"><a class="tl tl--tmave" href="https://wa.me/?text={urllib.parse.quote(POZVANKA)}" target="_blank" rel="noopener" data-zdielaj="whatsapp">Poslať cez WhatsApp</a><button class="tl tl--druhe" type="button" id="kopiruj">Kopírovať pozvánku</button></div>
    <span class="stav" id="stav-kopia" role="status"></span>
  </div>

  <div class="krok">
    <span class="krok__c" data-cislo>4</span>
    <h2>Podporte tento večer</h2>
    <p>Vstup ostáva zadarmo pre všetkých. Do tohto večera sme vložili veľa energie a&nbsp;srdca. Ak môžete, podporte nás darom. Pomôžete Kompasu Regenerácie v&nbsp;ďalšej práci na spoločnosti, ktorá je k&nbsp;ľuďom citlivejšia a&nbsp;súcitnejšia a&nbsp;rozumie tomu, čo si ľudia nesú.</p>
    <div class="sumy">{sumy}</div>
    <p class="drobne">Platby bezpečne spracúva Stripe. Dary prijíma občianske združenie Kruh Zeme, ktoré stojí za Kompasom Regenerácie.</p>
  </div>

  <div class="krok krok--tichy" id="krok-novinky" hidden>
    <span class="krok__c" data-cislo>5</span>
    <h2>Ostaňme v&nbsp;kontakte</h2>
    <p>Občas vám napíšeme o&nbsp;ďalších večeroch, premietaniach a&nbsp;o&nbsp;tom, čo sa deje v&nbsp;Kompase.</p>
    <label class="suhlas2"><input type="checkbox" id="novinky"><span>Áno, chcem dostávať novinky Kompasu Regenerácie</span></label>
    <span class="stav" id="stav-novinky" role="status"></span>
  </div>

  <div class="posleme" id="posleme">
    <h2>Čo vám pošleme do štvrtka</h2>
    <p>Ešte niekoľko krátkych mailov. Budú v&nbsp;nich Gaborove myšlienky o&nbsp;ADHD, krátke video o&nbsp;tom, čo sa deje v&nbsp;Kruhoch, a&nbsp;praktické veci, aby ste sa vo štvrtok pripojili bez stresu. Radi by sme, aby ste na večer prišli už s&nbsp;kúskom Gaborovho pohľadu v&nbsp;sebe a&nbsp;možno aj s&nbsp;vlastnou otázkou.</p>
    <p class="malo" id="posleme-odkaz" hidden>Ak vám stačí len odkaz na pripojenie a&nbsp;jedna pripomienka v&nbsp;deň večera, <a id="len-odkaz-a" href="/gabor-qa/len-odkaz/">kliknite sem</a>.</p>
  </div>

  <div class="kto">
    <img src="/assets/logo.png?v=2" alt="" width="705" height="96">
    <h2>Kto večer pripravuje</h2>
    <p>Kompas Regenerácie spája ľudí, ktorým záleží na sebe, na druhých aj na prírode. Robíme večery a&nbsp;vzdelávanie a&nbsp;spolu budujeme komunitu. Tento večer pripravujeme spolu so Sergejom Károm a&nbsp;jeho praxou <a href="https://www.tuateraz.life/" target="_blank" rel="noopener">tu a&nbsp;teraz</a>.</p>
  </div>

  <p class="zaver">Všetko o&nbsp;večere nájdete na <a href="/gabor-qa/">stránke večera</a>. Ak niečo nefunguje, napíšte na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>.</p>
</div>
'''

VITAJTE_JS = r'''
(function(){
  var k = kompasKod(), info = {};
  try { info = JSON.parse(sessionStorage.getItem('kompas-vitajte') || '{}') || {}; } catch(e) {}
  if (info.meno) document.getElementById('nadpis').textContent = 'Ste prihlásení, ' + info.meno + '.';
  var sv = document.getElementById('svetielko'), vy = document.getElementById('svetielko-vysvetlenie');
  function ukaz(t){ sv.innerHTML = t; sv.hidden = false; vy.hidden = false; }
  if (info.pocet) ukaz('Rozsvietili ste svetielko č.&nbsp;<b>' + Number(info.pocet).toLocaleString('sk-SK') + '</b>');
  else fetch('/gabor-qa/registracie.json?t=' + Date.now(), {cache:'no-store'}).then(function(r){ return r.ok ? r.json() : null; }).then(function(d){
    if (d && d.pocet) ukaz('Je nás už <b>' + Number(d.pocet).toLocaleString('sk-SK') + '</b> zo Slovenska a&nbsp;Česka');
  }).catch(function(){});
  // otázka a súhlas sa ukážu len vtedy, keď vieme, ku komu ich uložiť
  if (k) document.getElementById('krok-dovody').hidden = false;
  if (k) { document.getElementById('len-odkaz-a').href = '/gabor-qa/len-odkaz/?k=' + encodeURIComponent(k); document.getElementById('posleme-odkaz').hidden = false; }
  // súhlas s novinkami: hneď po registrácii len tým, čo ho vo formulári nedali;
  // z mailu len cez odkaz s ?novinky=1 (pošle sa iba tým, čo súhlas ešte nedali)
  var zMailuNovinky = /[?&]novinky=1/.test(location.search);
  if (k && ((info.pocet && !info.novinky) || zMailuNovinky)) document.getElementById('krok-novinky').hidden = false;
  if (zMailuNovinky) setTimeout(function(){ var el = document.getElementById('krok-novinky'); if (el && !el.hidden) el.scrollIntoView({behavior:'smooth', block:'center'}); }, 400);
  var c = 2; Array.prototype.forEach.call(document.querySelectorAll('.krok'), function(el, i){
    var n = el.querySelector('.krok__c'); if (!n || el.hidden) return; n.textContent = (i === 0 ? 1 : c++);
  });
  document.getElementById('uloz-dovody').addEventListener('click', function(){
    var v = Array.prototype.map.call(document.querySelectorAll('#dovody input:checked'), function(i){ return i.value; });
    var st = document.getElementById('stav-dovody');
    if (!v.length) { st.textContent = 'Označte prosím aspoň jednu možnosť.'; return; }
    if (!document.getElementById('suhlas-zdravie').checked) { st.textContent = 'Bez súhlasu odpoveď neuložíme. Zaškrtnite ho alebo tento krok preskočte.'; return; }
    st.textContent = 'Ukladám…';
    kompasPosli('/gabor-qa/vitajte/odpoved.php', {k:k, dovody:v, suhlas_zdravie:'ano'}).then(function(d){
      st.textContent = d && d.ok ? '✓ Uložené, ďakujeme' : 'Nepodarilo sa uložiť. Skúste to prosím o chvíľu znova.';
      if (d && d.ok) kompasMeraj('vitajte-dovody', {});
    }).catch(function(){ st.textContent = 'Nepodarilo sa uložiť. Skúste to prosím o chvíľu znova.'; });
  });
  document.getElementById('novinky').addEventListener('change', function(){
    if (!this.checked) return;
    var st = document.getElementById('stav-novinky'); st.textContent = 'Ukladám…';
    kompasPosli('/gabor-qa/vitajte/odpoved.php', {k:k, novinky:'ano'}).then(function(d){
      st.textContent = d && d.ok ? '✓ Ďakujeme, ozveme sa.' : 'Nepodarilo sa uložiť. Skúste to prosím o chvíľu znova.';
    }).catch(function(){ st.textContent = 'Nepodarilo sa uložiť.'; });
  });
  var poz = document.querySelector('.sprava').textContent.replace(/^„|“$/g, '');
  document.getElementById('kopiruj').addEventListener('click', function(){
    var st = document.getElementById('stav-kopia');
    (navigator.clipboard ? navigator.clipboard.writeText(poz) : Promise.reject()).then(function(){ st.textContent = '✓ Skopírované, môžete ju vložiť do správy.'; kompasMeraj('vitajte-pozvanka', {kanal:'kopia'}); })
      .catch(function(){ st.textContent = 'Kopírovanie nefunguje, označte prosím text vyššie a skopírujte ho.'; });
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-kal]'), function(a){ a.addEventListener('click', function(){ kompasMeraj('vitajte-kalendar', {typ: a.getAttribute('data-kal')}); }); });
  Array.prototype.forEach.call(document.querySelectorAll('[data-suma]'), function(a){ a.addEventListener('click', function(){ kompasMeraj('vitajte-podpora', {suma: a.getAttribute('data-suma')}); }); });
  var wa = document.querySelector('[data-zdielaj]'); if (wa) wa.addEventListener('click', function(){ kompasMeraj('vitajte-pozvanka', {kanal:'whatsapp'}); });
})();
'''

# ---------------------------------------------------------------- POĎAKOVANIE ZA DAR
DAKUJEME = '''
<section class="tma vitaj vitaj--bez-siete">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD</p>
    <h1>Ďakujeme za vašu podporu.</h1>
    <p class="uvodny">Váš dar nám pomáha robiť ďalšie kroky k&nbsp;spoločnosti, ktorá je k&nbsp;ľuďom citlivejšia a&nbsp;súcitnejšia. Veľmi si to vážime.</p>
  </div>
</section>
<div class="kroky">
  <div class="krok krok--tichy">
    <span class="krok__c">✓</span>
    <h2>Potvrdenie máte v&nbsp;e-maile</h2>
    <p>Potvrdenie o&nbsp;platbe vám poslal Stripe v&nbsp;mene Kompasu Regenerácie. Dar prijíma občianske združenie Kruh Zeme, ktoré stojí za Kompasom Regenerácie.</p>
  </div>
  <p class="zaver">Vidíme sa vo štvrtok 17. decembra o&nbsp;18:00. <a href="/gabor-qa/">Späť na stránku večera</a></p>
</div>
'''

# ---------------------------------------------------------------- KRUH: POTVRDENIE
NEPLATNY = '''<div class="chyba-kod" id="neplatny" hidden><p><strong>Tento odkaz nefunguje.</strong> Otvorte ho prosím priamo z&nbsp;e-mailu, ktorý sme vám poslali, alebo nám napíšte na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>.</p></div>'''

POTVRDIT = f'''
<section class="tma vitaj vitaj--bez-siete">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD · Kruhy</p>
    <h1>Potvrdenie účasti v&nbsp;Kruhu</h1>
    <p class="uvodny">Potvrďte prosím svoje miesto do termínu, ktorý máte v&nbsp;e-maile. Nepotvrdené miesta ponúkneme ďalším ľuďom z&nbsp;čakacej listiny.</p>
  </div>
</section>
<div class="kroky">
  {NEPLATNY}
  <div id="formular-kruh">
    <div class="krok">
      <span class="krok__c">1</span>
      <h2>Kedy</h2>
      <p>Štvrtok 17. decembra, hneď po rozhovore s&nbsp;Gaborom Matém.</p>
      <div class="karta-cas"><div><b>19:30</b><span>pripojiť sa dá od</span></div><div><b>19:40</b><span>Kruh začína</span></div><div><b>21:00</b><span>Kruh končí</span></div></div>
      <p class="pozn">Odkaz na Kruh vám pošleme e-mailom.</p>
    </div>
    <div class="krok" style="margin-top:18px">
      <span class="krok__c">2</span>
      <h2>Ako Kruh funguje</h2>
      <p>Kruh je malá skupina 8 až 12 ľudí, ktorú sprevádza absolvent výcviku Compassionate Inquiry. Je to priestor na zdieľanie a&nbsp;vzájomné vypočutie, nejde o&nbsp;terapiu ani krízovú pomoc.</p>
      <p style="margin-top:14px"><strong>Naše spoločné dohody</strong></p>
      <ul class="dohody">
        <li>Čo zaznie v&nbsp;Kruhu, ostáva v&nbsp;Kruhu. Stretnutie nenahrávame a&nbsp;nerobíme snímky obrazovky.</li>
        <li>Zdieľate len to, čo chcete. Pokojne môžete iba počúvať.</li>
        <li>Hovoríme za seba a&nbsp;počúvame bez hodnotenia a&nbsp;bez rád.</li>
        <li>Čas patrí všetkým rovnako a&nbsp;riadime sa usmerneniami sprievodcu Kruhu.</li>
        <li>Kamera je vítaná, nie povinná. Kedykoľvek si ju môžete vypnúť alebo si dať prestávku.</li>
      </ul>
    </div>
    <div class="krok" style="margin-top:18px">
      <span class="krok__c">3</span>
      <h2>Potvrdenie</h2>
      <label class="suhlas2"><input type="checkbox" id="ucast"><span>Potvrdzujem, že sa zúčastním Kruhu</span></label>
      <label class="suhlas2"><input type="checkbox" id="dohody"><span>Súhlasím so spoločnými dohodami Kruhu</span></label>
      <div class="tlacidla"><button class="tl tl--hlavne" type="button" id="potvrd">Záväzne potvrdiť účasť</button></div>
      <span class="stav" id="stav-potvrd" role="status"></span>
    </div>
  </div>

  <div id="potvrdene" hidden>
    <div class="krok krok--tichy">
      <span class="krok__c">✓</span>
      <h2>Vaše miesto je potvrdené</h2>
      <p>Ďakujeme. Odkaz na Kruh vám pošleme e-mailom. Tešíme sa na vás vo štvrtok 17. decembra o&nbsp;19:30.</p>
    </div>
    <div class="krok" style="margin-top:18px" id="otazky">
      <span class="krok__c">?</span>
      <h2>Dve dobrovoľné otázky</h2>
      <p>Pomôžu nám pripraviť Kruhy podľa toho, kto príde a&nbsp;čo ľudia potrebujú. Odpovede sú anonymné a&nbsp;nespájajú sa s&nbsp;vašou registráciou. Do textu prosím nepíšte mená ani kontakty.</p>
      <p style="margin-top:14px"><strong>Ako sa vás téma ADHD týka?</strong> Môžete označiť viac možností.</p>
      <div class="cipy" id="anon-dovody">
        <label class="vol"><input type="checkbox" value="adhd"><span>Mám diagnostikované ADHD alebo sa v&nbsp;jeho prejavoch spoznávam</span></label>
        <label class="vol"><input type="checkbox" value="rodic"><span>Som rodič dieťaťa, ktoré má ADHD alebo jeho prejavy</span></label>
        <label class="vol"><input type="checkbox" value="blizky"><span>Som partner/ka alebo iná blízka osoba človeka s&nbsp;ADHD</span></label>
        <label class="vol"><input type="checkbox" value="odbornik"><span>S&nbsp;témou ADHD sa stretávam vo svojej odbornej práci</span></label>
        <label class="vol"><input type="checkbox" value="ine"><span>Iné</span></label>
      </div>
      <p style="margin-top:18px"><strong>Čo je pre vás dôležité, aby ste sa v&nbsp;Kruhu cítili dobre a&nbsp;mohli sa zapojiť tak, ako vám vyhovuje?</strong></p>
      <textarea class="pole" id="anon-text" maxlength="1500"></textarea>
      <div class="tlacidla"><button class="tl tl--tmave" type="button" id="anon-posli">Odoslať anonymne</button></div>
      <span class="stav" id="stav-anon" role="status"></span>
    </div>
  </div>

  {KRIZA}
  <p class="zaver">Na rozhovor s&nbsp;Gaborom Matém ste prihlásení stále. <a href="/gabor-qa/">Stránka večera</a></p>
</div>
'''

POTVRDIT_JS = r'''
(function(){
  var k = kompasKod();
  if (!k) { document.getElementById('neplatny').hidden = false; document.getElementById('formular-kruh').hidden = true; return; }
  document.getElementById('potvrd').addEventListener('click', function(){
    var st = document.getElementById('stav-potvrd'), tl = this;
    if (!document.getElementById('ucast').checked || !document.getElementById('dohody').checked) { st.textContent = 'Zaškrtnite prosím obe políčka.'; return; }
    tl.disabled = true; st.textContent = 'Potvrdzujem…';
    kompasPosli('/gabor-qa/kruh/akcia.php', {k:k, akcia:'potvrdit', ucast:'ano', dohody:'ano'}).then(function(d){
      if (d && d.ok) { document.getElementById('formular-kruh').hidden = true; document.getElementById('potvrdene').hidden = false; kompasMeraj('kruh-potvrdene'); window.scrollTo({top:0, behavior:'smooth'}); }
      else if (d && d.kod === 'kod') { document.getElementById('neplatny').hidden = false; document.getElementById('formular-kruh').hidden = true; }
      else { tl.disabled = false; st.textContent = 'Nepodarilo sa potvrdiť. Skúste to prosím o chvíľu znova alebo nám napíšte.'; }
    }).catch(function(){ tl.disabled = false; st.textContent = 'Nepodarilo sa potvrdiť. Skúste to prosím o chvíľu znova.'; });
  });
  document.getElementById('anon-posli').addEventListener('click', function(){
    var st = document.getElementById('stav-anon'), tl = this;
    var v = Array.prototype.map.call(document.querySelectorAll('#anon-dovody input:checked'), function(i){ return i.value; });
    var t = document.getElementById('anon-text').value.trim();
    if (!v.length && !t) { st.textContent = 'Nie je čo odoslať. Otázky sú dobrovoľné.'; return; }
    tl.disabled = true; st.textContent = 'Odosielam…';
    // zámerne bez kódu: odpovede sa nedajú spojiť s registráciou
    kompasPosli('/gabor-qa/kruh/otazky.php', {dovody:v, text:t}).then(function(d){
      st.textContent = d && d.ok ? '✓ Ďakujeme, odoslané.' : 'Nepodarilo sa odoslať.'; if (!(d && d.ok)) tl.disabled = false;
    }).catch(function(){ tl.disabled = false; st.textContent = 'Nepodarilo sa odoslať.'; });
  });
})();
'''

# ---------------------------------------------------------------- KRUH: UVOĽNENIE
UVOLNIT = f'''
<section class="tma vitaj vitaj--bez-siete">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD · Kruhy</p>
    <h1>Uvoľnenie miesta v&nbsp;Kruhu</h1>
    <p class="uvodny">Ďakujeme, že dáte vedieť. Vaše miesto ponúkneme niekomu z&nbsp;čakacej listiny.</p>
  </div>
</section>
<div class="kroky">
  {NEPLATNY}
  <div class="krok" id="formular-kruh">
    <span class="krok__c">1</span>
    <h2>Chcete uvoľniť svoje miesto?</h2>
    <p>Na rozhovor s&nbsp;Gaborom Matém o&nbsp;18:00 ostávate prihlásení. Uvoľníte len miesto v&nbsp;Kruhu po rozhovore.</p>
    <div class="tlacidla"><button class="tl tl--tmave" type="button" id="uvolni">Áno, uvoľniť moje miesto</button></div>
    <span class="stav" id="stav-uvolni" role="status"></span>
  </div>
  <div class="krok krok--tichy" id="uvolnene" hidden>
    <span class="krok__c">✓</span>
    <h2>Miesto je uvoľnené</h2>
    <p>Ďakujeme. Na rozhovor s&nbsp;Gaborom Matém vo štvrtok 17. decembra o&nbsp;18:00 ste prihlásení ďalej a&nbsp;odkaz vám pošleme e-mailom.</p>
  </div>
  <p class="zaver">Prekliklo sa vám to? Napíšte nám na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>.</p>
</div>
'''

UVOLNIT_JS = r'''
(function(){
  var k = kompasKod();
  if (!k) { document.getElementById('neplatny').hidden = false; document.getElementById('formular-kruh').hidden = true; return; }
  document.getElementById('uvolni').addEventListener('click', function(){
    var st = document.getElementById('stav-uvolni'), tl = this; tl.disabled = true; st.textContent = 'Uvoľňujem…';
    kompasPosli('/gabor-qa/kruh/akcia.php', {k:k, akcia:'uvolnit'}).then(function(d){
      if (d && d.ok) { document.getElementById('formular-kruh').hidden = true; document.getElementById('uvolnene').hidden = false; kompasMeraj('kruh-uvolnene'); }
      else if (d && d.kod === 'kod') { document.getElementById('neplatny').hidden = false; document.getElementById('formular-kruh').hidden = true; }
      else { tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova alebo nám napíšte.'; }
    }).catch(function(){ tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova.'; });
  });
})();
'''

# ---------------------------------------------------------------- STAČÍ MI ODKAZ
LEN_ODKAZ = f'''
<section class="tma vitaj vitaj--bez-siete">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD</p>
    <h1>Stačí vám odkaz?</h1>
    <p class="uvodny">Rozumieme. Nie každý chce pred večerom ďalšie maily.</p>
  </div>
</section>
<div class="kroky">
  {NEPLATNY}
  <div class="krok" id="formular-odkaz">
    <span class="krok__c">1</span>
    <h2>Chcem už len odkaz</h2>
    <p>Do štvrtka sme vám chceli poslať ešte niekoľko krátkych mailov:</p>
    <ul class="zoznam-posleme">
      <li>Gaborove myšlienky o&nbsp;ADHD,</li>
      <li>krátke video o&nbsp;tom, čo sa deje v&nbsp;Kruhoch,</li>
      <li>praktické veci, aby ste sa pripojili bez stresu.</li>
    </ul>
    <p style="margin-top:12px">Ak vám stačí len odkaz na pripojenie a&nbsp;jedna pripomienka vo štvrtok 17.&nbsp;decembra, ďalšie maily vám posielať nebudeme.</p>
    <div class="tlacidla tlacidla--pod"><button class="tl tl--tmave" type="button" id="len-odkaz">Áno, stačí mi odkaz</button><a class="odkaz-jemny" id="nechat" href="/gabor-qa/vitajte/">Maily si nechám</a></div>
    <span class="stav" id="stav-odkaz" role="status"></span>
  </div>
  <div class="krok krok--tichy" id="ulozene" hidden>
    <span class="krok__c">✓</span>
    <h2>Zapísané</h2>
    <p>Na večer s&nbsp;Gaborom Matém vo štvrtok 17.&nbsp;decembra o&nbsp;18:00 ste prihlásení ďalej. Odkaz na pripojenie vám pošleme e-mailom v&nbsp;deň večera.</p>
  </div>
  <p class="zaver">Prekliklo sa vám to? Napíšte nám na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>.</p>
</div>
'''

LEN_ODKAZ_JS = r'''
(function(){
  var k = kompasKod();
  if (!k) { document.getElementById('neplatny').hidden = false; document.getElementById('formular-odkaz').hidden = true; return; }
  document.getElementById('nechat').href = '/gabor-qa/vitajte/?k=' + encodeURIComponent(k);
  document.getElementById('len-odkaz').addEventListener('click', function(){
    var st = document.getElementById('stav-odkaz'), tl = this; tl.disabled = true; st.textContent = 'Ukladám…';
    kompasPosli('/gabor-qa/len-odkaz/ulozit.php', {k:k}).then(function(d){
      if (d && d.ok) { document.getElementById('formular-odkaz').hidden = true; document.getElementById('ulozene').hidden = false; kompasMeraj('len-odkaz'); }
      else if (d && d.kod === 'kod') { document.getElementById('neplatny').hidden = false; document.getElementById('formular-odkaz').hidden = true; }
      else { tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova alebo nám napíšte.'; }
    }).catch(function(){ tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova.'; });
  });
})();
'''

# ---------------------------------------------------------------- ČAKACIA LISTINA NA KRUH (jedným klikom z mailu)
CAKACKA = f'''
<section class="tma vitaj vitaj--bez-siete">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD · Kruhy</p>
    <h1>Čakacia listina na Kruh</h1>
    <p class="uvodny">Miesta v&nbsp;Kruhoch sú obsadené. Ak sa niektoré uvoľní, ponúkneme ho ľuďom z&nbsp;čakacej listiny v&nbsp;poradí, v&nbsp;akom sa zapísali.</p>
  </div>
</section>
<div class="kroky">
  {NEPLATNY}
  <div class="krok" id="formular-cakacka">
    <span class="krok__c">1</span>
    <h2>Chcete byť v&nbsp;Kruhu?</h2>
    <p>Kruhy sú vo štvrtok 17.&nbsp;decembra od 19:30 do 21:00, po rozhovore s&nbsp;Gaborom Matém. Sú to malé skupiny, ktoré vedú ľudia vyškolení v&nbsp;Gaborovom prístupe Compassionate Inquiry.</p>
    <div class="tlacidla"><button class="tl tl--tmave" type="button" id="zapisat">Áno, zapíšte ma na čakaciu listinu</button></div>
    <span class="stav" id="stav-cakacka" role="status"></span>
  </div>
  <div class="krok krok--tichy" id="zapisane" hidden>
    <span class="krok__c">✓</span>
    <h2>Ste na čakacej listine</h2>
    <p>Ak sa miesto uvoľní, napíšeme vám e-mailom. Na rozhovor s&nbsp;Gaborom Matém vo štvrtok o&nbsp;18:00 ste prihlásení tak či tak a&nbsp;odkaz vám pošleme v&nbsp;deň večera.</p>
  </div>
  <p class="zaver">Prekliklo sa vám to? Napíšte nám na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>.</p>
</div>
'''

CAKACKA_JS = r'''
(function(){
  var k = kompasKod();
  if (!k) { document.getElementById('neplatny').hidden = false; document.getElementById('formular-cakacka').hidden = true; return; }
  document.getElementById('zapisat').addEventListener('click', function(){
    var st = document.getElementById('stav-cakacka'), tl = this; tl.disabled = true; st.textContent = 'Zapisujem…';
    kompasPosli('/gabor-qa/kruh/cakacka/ulozit.php', {k:k}).then(function(d){
      if (d && d.ok) { document.getElementById('formular-cakacka').hidden = true; document.getElementById('zapisane').hidden = false; kompasMeraj('kruh-cakacka'); }
      else if (d && d.kod === 'kod') { document.getElementById('neplatny').hidden = false; document.getElementById('formular-cakacka').hidden = true; }
      else { tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova alebo nám napíšte.'; }
    }).catch(function(){ tl.disabled = false; st.textContent = 'Nepodarilo sa. Skúste to prosím o chvíľu znova.'; });
  });
})();
'''

ICS = '\r\n'.join([
    'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Kompas Regeneracie//Gabor Mate ADHD//SK', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'BEGIN:VEVENT', 'UID:gabor-mate-adhd-20261217@kompasregeneracie.sk', 'DTSTAMP:20261208T120000Z',
    'DTSTART:20261217T170000Z', 'DTEND:20261217T183000Z',
    'SUMMARY:Gabor Maté: Porozumieť ADHD (online)',
    'DESCRIPTION:Online večer s Gaborom Matém o ADHD. Odkaz na pripojenie vám pošleme e-mailom v deň večera.\\nhttps://kompasregeneracie.sk/gabor-qa/',
    'URL:https://kompasregeneracie.sk/gabor-qa/', 'LOCATION:Online',
    'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Gabor Maté o ADHD začína o 30 minút', 'TRIGGER:-PT30M', 'END:VALARM',
    'END:VEVENT', 'END:VCALENDAR', ''])

if __name__ == '__main__':
    stranka('gabor-qa/vitajte/index.html', 'Ste prihlásení · Gabor Maté: Porozumieť ADHD', 'Ste prihlásení na online večer s Gaborom Matém o ADHD, 17. 12. 2026 o 18:00.', VITAJTE, VITAJTE_JS)
    stranka('gabor-qa/dakujeme-za-podporu/index.html', 'Ďakujeme za podporu', 'Ďakujeme za podporu Kompasu Regenerácie.', DAKUJEME)
    stranka('gabor-qa/kruh/potvrdit/index.html', 'Potvrdenie účasti v Kruhu', 'Potvrdenie miesta v Kruhu po večere s Gaborom Matém.', POTVRDIT, POTVRDIT_JS)
    stranka('gabor-qa/kruh/uvolnit/index.html', 'Uvoľnenie miesta v Kruhu', 'Uvoľnenie miesta v Kruhu po večere s Gaborom Matém.', UVOLNIT, UVOLNIT_JS)
    stranka('gabor-qa/len-odkaz/index.html', 'Stačí mi odkaz · Gabor Maté: Porozumieť ADHD', 'Odhlásenie z mailov pred večerom, odkaz na pripojenie ostáva.', LEN_ODKAZ, LEN_ODKAZ_JS)
    stranka('gabor-qa/kruh/cakacka/index.html', 'Čakacia listina na Kruh', 'Zápis na čakaciu listinu na Kruh po večere s Gaborom Matém.', CAKACKA, CAKACKA_JS)
    open(os.path.join(KOREN, 'gabor-qa', 'gabor-mate-adhd.ics'), 'w', encoding='utf-8', newline='').write(ICS)
    print('hotovo: gabor-qa/gabor-mate-adhd.ics')
