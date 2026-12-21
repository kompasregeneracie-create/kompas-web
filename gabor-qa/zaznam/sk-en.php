<?php if (!defined('BRANA_OK')) { http_response_code(403); exit; } ?>
<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gabor Maté: Porozumieť ADHD · Kompas Regenerácie</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#183533">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<!-- Vyrobené cez tools/nazivo.py, texty uprav tam. -->
<link rel="stylesheet" href="/assets/kompas.css?v=c90ec179">
<style>
.hlavicka--jednoducha .obal{display:flex;justify-content:space-between;align-items:center;gap:12px}
.hlavicka--jednoducha .cip{white-space:nowrap}
.nazivo{padding:0 0 clamp(24px,4vw,40px);text-align:center}
.nazivo + .svetla{padding-top:clamp(24px,4vw,40px);border-top:1px solid rgba(255,251,246,.12)}
.nazivo-plagat{display:block;width:100%;height:auto;max-height:calc(100svh - 64px);object-fit:contain;background:#183533;margin:0 0 clamp(28px,5vw,48px)}
.nazivo .stitok{display:flex;justify-content:center;max-width:none;margin-left:auto;margin-right:auto}
.nazivo h1{font-size:clamp(2.2rem,6vw,3.6rem);margin:0 auto 16px;max-width:15ch}
.nazivo .uvodny{color:rgba(255,251,246,.86);max-width:36ch;margin:0 auto}
.nazivo .volby{display:flex;flex-direction:column;gap:12px;max-width:360px;margin:30px auto 0}
.nazivo .volby .tl{justify-content:center;text-align:center}
.nazivo .volby .tl--druhe{background:transparent;color:#fffbf6;border:1.5px solid #8eaa93}
.nazivo .pomoc{margin:44px auto 0;font-size:.88rem;color:rgba(255,251,246,.7);max-width:36ch}
.nazivo .pomoc a{color:inherit}
.zv{max-width:1100px;margin:0 auto clamp(20px,4vw,32px)}
.zv-prepinac{display:flex;gap:8px;padding:10px 12px;justify-content:center}
.zv-prepinac button{flex:1;max-width:260px;min-height:42px;border-radius:999px;border:1.5px solid #8eaa93;background:transparent;color:#fffbf6;font:600 .8rem Sora,sans-serif;cursor:pointer}
.zv-prepinac button[aria-pressed=true]{background:#8eaa93;color:#183533}
.zv-ram{position:relative;aspect-ratio:16/9;background:#0e2120}
.zv-ram iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.zv-yt{margin:10px 16px 0;text-align:center;font-size:.8rem;color:rgba(255,251,246,.7)}.zv-yt a{color:inherit}
@media(min-width:760px){.zv-ram{border-radius:18px;overflow:hidden;margin:0 16px}}
.zv-uvod{margin:18px auto 0;max-width:40ch;padding:0 16px;text-align:center;color:rgba(255,251,246,.86);font-size:.95rem}
.zv-uvod a{color:#fffbf6}
.slab{position:relative;z-index:2}
.slab h2{margin-bottom:12px}
.slab-start{margin:28px 0 8px}
.slab-start__h{font-weight:600;margin:0 0 4px}
.slab-volby li{padding:0}
.slab-volby button{all:unset;box-sizing:border-box;display:block;padding:9px 18px;cursor:pointer;border-radius:999px;font:inherit;font-weight:600}
.slab-volby button:focus-visible{outline:2px solid var(--les);outline-offset:2px}
.slab-volby li:hover,.slab-volby li.je{background:var(--salvia-jemna)}
.slab-stav{margin:0 0 4px;color:var(--salvia-text);font-size:.92rem}
.slab-kap>summary{display:flex;gap:16px;align-items:flex-start;padding-top:22px;padding-bottom:22px}
.slab-c{flex:none;width:44px;height:44px;border-radius:50%;background:var(--salvia-jemna);color:var(--les);display:flex;align-items:center;justify-content:center;font-family:var(--pismo-nadpis);font-size:1.25rem;transition:background .6s var(--krivka,ease)}
.slab-kap.prejdena .slab-c{background:var(--salvia);color:var(--krem)}
.slab-sum{display:flex;flex-direction:column;gap:2px}
.slab-kap>summary h3{font-size:clamp(1.3rem,2.4vw,1.6rem)}
.slab-meta{font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:var(--salvia-text);font-weight:600}
.slab-o{color:var(--salvia-text);font-size:.98rem;line-height:1.5}
.slab-telo{padding:4px 0 8px}
.slab-dva{display:grid;gap:clamp(18px,3vw,36px);grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));margin-bottom:22px}
.slab-mala{font-size:.85rem;color:var(--salvia-text);margin:0 0 6px}
.slab .kap-zoznam button{color:var(--les)}
.slab .kap-zoznam button:hover,.slab .kap-zoznam button:focus-visible{background:var(--salvia-jemna)}
.slab .kap-zoznam button[aria-current=true]{background:var(--salvia-hlbsia)}
.slab .kap-cas{color:var(--salvia-text)}
.klip-dlzka{display:block;font-size:.78rem;color:var(--salvia-text);margin-top:2px}
.slab-mysl li{line-height:1.55}
.slab-pozn{font-size:.88rem;background:var(--broskyna);border-radius:14px;padding:10px 14px;margin:4px 0 0}
.slab-tri{display:grid;gap:clamp(12px,2vw,18px);grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr))}
.slab-tri .karta{padding:20px 22px}
.slab-tri .karta p:last-child{margin-bottom:0}
.slab-otazka{font-family:var(--pismo-nadpis);font-size:1.15rem!important;line-height:1.35!important}
.slab-kompas{margin:20px 0 0;font-size:.98rem}
.slab-hotovo{margin-top:22px;color:var(--les)}
.slab-hotovo[aria-pressed=true]{background:var(--salvia-jemna);border-color:var(--salvia)}
.slab-pribeh{margin-top:26px;padding-top:22px;border-top:1px solid var(--salvia-hlbsia)}
.slab-most{margin:22px 0 0;font-size:.98rem}
.slab-most a{color:var(--les);font-weight:600}
.slab-stopy{margin:10px 0 0;font-size:.9rem;color:var(--salvia-text)}
.slab-blizky{margin-top:12px}
.slab-form__pod{display:block;font-family:var(--pismo-text);font-size:.9rem;font-weight:400;margin-top:6px}
.januar h3{margin-top:0}
.januar-form{margin-top:16px;display:grid;gap:8px;max-width:440px}
.januar-form label{font-weight:600;font-size:.92rem}
.januar-form input:not([type=hidden]):not(.pasca){padding:12px 14px;border-radius:12px;border:1px solid var(--salvia);font:inherit;background:var(--krem)}
.januar-form button{justify-self:start;margin-top:8px}
.januar-sprava{font-weight:600;margin:6px 0 0}
.slab-citaty{list-style:none;margin:6px 0 22px;padding:0;display:grid;gap:12px}
.slab-citaty li{background:var(--salvia-jemna);border-radius:16px;padding:14px 18px;font-family:var(--pismo-nadpis);font-size:1.08rem;line-height:1.45}
.slab-citaty small{display:block;margin-top:6px;font-family:var(--pismo-text);font-size:.8rem;color:var(--salvia-text)}
.slab-form{display:flex;flex-direction:column;gap:6px;max-width:620px}
.slab-form label{font-size:.92rem}
.slab-form .slab-form__h{font-family:var(--pismo-nadpis);font-size:1.2rem;line-height:1.35;margin-bottom:4px}
.slab-form textarea,.slab-form input[name=meno]{width:100%;box-sizing:border-box;border:1.5px solid var(--salvia-hlbsia);border-radius:14px;background:#fff;padding:12px 14px;font:400 16px/1.5 var(--pismo-text);color:var(--les)}
.slab-form textarea{min-height:96px;resize:vertical}
.slab-form textarea:focus,.slab-form input[name=meno]:focus{outline:2px solid var(--salvia);outline-offset:1px}
.slab-preco{background:var(--salvia-jemna);border-radius:16px;padding:16px 18px;margin:14px 0 4px;font-size:.95rem;line-height:1.6}
.slab-preco p{margin:0}
.slab-preco__h{font-family:var(--pismo-nadpis);font-size:1.1rem;margin-bottom:6px!important}
.slab-form fieldset{border:0;margin:10px 0 0;padding:0;display:grid;gap:8px}
.slab-form legend{font-weight:600;font-size:.92rem;margin-bottom:6px}
.slab-form .volba{display:flex;gap:10px;align-items:flex-start;line-height:1.45}
.slab-form .volba input{margin-top:.3em;accent-color:var(--les);width:18px;height:18px;flex:none}
.slab-form .pasca{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.slab-form .tl{align-self:flex-start;margin-top:6px}
.slab-dik{background:var(--salvia-jemna);border-radius:14px;padding:12px 16px;margin:6px 0 0}
.slab-pocet{margin:0 0 4px;color:var(--salvia-text);font-size:.92rem}
.slab-knihy{margin-top:clamp(28px,4vw,44px)}
.slab-kniznica{list-style:none;margin:6px 0 14px;padding:0;display:grid;gap:12px}
.slab-kniznica li{display:flex;flex-direction:column;gap:2px;line-height:1.45}
.slab-kniha__n{font-family:var(--pismo-nadpis);font-size:1.12rem;color:var(--les);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.slab-kniha__n::after{content:" ↗";font-size:.85em}
.slab-kniha__n:hover{text-decoration-thickness:2px}
.slab-kniznica span{font-size:.93rem}
.slab-kniha-kap{margin:20px 0 0;font-size:.95rem;line-height:1.5}
.slab-kniha-kap .stitok{display:flex;margin-bottom:4px}
.slab-vchod{padding-bottom:clamp(20px,3vw,32px)}
.slab-vchod .slab-preco{margin:18px 0 22px}
.slab-pribeh--vchod{margin:0;padding:0;border:0}
.slab-podel{margin-top:6px}
.slab-podel>summary{list-style:none;cursor:pointer;display:inline-block;padding:10px 0;font-weight:600;color:var(--les);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.slab-podel>summary::-webkit-details-marker{display:none}
.slab-podel>summary::before{content:"+ ";font-weight:400}
.slab-podel[open]>summary::before{content:"– "}
.slab-podel>summary:focus-visible{outline:2px solid var(--les);outline-offset:3px}
.slab-podel .slab-form{margin-top:8px}
.slab-cely>summary h3{font-size:1.15rem}
.kap-pod{font-family:var(--pismo-nadpis);font-size:1.1rem;margin:22px 0 4px}
.kap-zoznam{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-direction:column;gap:2px}
.kap-zoznam button{display:flex;gap:14px;align-items:baseline;width:100%;text-align:left;background:transparent;border:0;border-radius:12px;padding:9px 12px;font:400 .95rem/1.4 var(--pismo-text,Sora),sans-serif;cursor:pointer}
.kap-cas{flex:none;min-width:4.2em;font-weight:600;font-variant-numeric:tabular-nums}
.kap-pozn{display:block;margin-top:4px;font-size:.8rem;color:#8a4b2a}
.dalej{padding-top:0}
.dalej .karta+.karta,.dalej .karta+.rozbal{margin-top:clamp(14px,2vw,20px)}
.dalej h3{margin-bottom:8px}
.sumy{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.sumy .tl{min-width:84px;justify-content:center}
.drobne{font-size:.82rem;color:var(--salvia-text);margin-top:12px!important;line-height:1.5}
#otazky{max-width:620px;margin:0 auto;padding:8px 16px 40px;text-align:left}
.oq-nadpis{font-family:var(--pismo-nadpis,Fraunces),Fraunces,Georgia,serif;color:#fffbf6;font-size:1.7rem;margin:0 0 6px;font-weight:500}
.oq-uvod{margin:0;color:rgba(255,251,246,.8);font-size:.9rem}
.oq-zostava{margin:10px 0 0;font-size:.78rem;color:#ffe6db;min-height:1.2em}
.oq-zoznam{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:8px}
.oq-otazka{display:flex;gap:12px;align-items:center;background:#fffbf6;color:#183533;border-radius:16px;padding:12px 12px 12px 16px}
.oq-text{flex:1;font-size:.92rem;line-height:1.4;overflow-wrap:anywhere}
.oq-hlas{flex:none;min-width:58px;min-height:58px;border-radius:14px;border:1.5px solid #8eaa93;background:transparent;color:#183533;display:flex;flex-direction:column;align-items:center;justify-content:center;font:600 .8rem Sora,sans-serif;cursor:pointer}
.oq-hlas.je{background:#ffe6db;border-color:#ffe6db}
.oq-hlas:disabled{opacity:.5;cursor:default}
.oq-srdce{font-size:1.25rem;line-height:1.1}
.oq-prazdne{color:rgba(255,251,246,.7);font-size:.9rem}
.oq-viac{margin-top:10px;width:100%;min-height:44px;border-radius:999px;border:1.5px solid #8eaa93;background:transparent;color:#fffbf6;font:600 .82rem Sora,sans-serif}
.oq-form{margin-top:28px;display:flex;flex-direction:column}
.oq-label{font-weight:600;margin-bottom:8px}
.oq-form textarea{width:100%;box-sizing:border-box;border-radius:16px;border:0;padding:12px 14px;font:400 16px Sora,sans-serif;background:#fffbf6;color:#183533;resize:vertical}
.oq-pocet{margin:6px 4px 0;text-align:right;font-size:.72rem;color:rgba(255,251,246,.6)}
.oq-podobne{margin:4px 0 14px}
.oq-podobne p{margin:0;font-size:.82rem;color:#ffe6db}
.oq-poslat{margin-top:6px;min-height:50px;border-radius:999px;border:0;background:#ff9c00;color:#183533;font:600 .95rem Sora,sans-serif;cursor:pointer}
.oq-poslat:disabled{opacity:.6}
.oq-pozn{margin:10px 4px 0;font-size:.75rem;color:rgba(255,251,246,.65);text-align:center}
.oq-sprava{margin:18px 0 0;background:rgba(142,170,147,.22);border-radius:16px;padding:14px 16px;font-size:.88rem}
[hidden]{display:none!important}
</style>
</head>
<body class="stranka-podujatia">
<canvas id="podhubie" class="dych-jas" aria-hidden="true"></canvas>
<header class="hlavicka hlavicka--jednoducha">
  <div class="obal">
    <a class="logo" href="/gabor-qa/"><img src="/assets/logo.png?v=2" alt="Kompas Regenerácie" width="705" height="96"></a>
    <span class="cip">Záznam</span>
  </div>
</header>
<main id="obsah">
<section class="tma nazivo">
  <img class="nazivo-plagat" src="/gabor-qa/plagat-nazivo.jpg?v=1" srcset="/gabor-qa/plagat-nazivo-960.jpg?v=1 960w, /gabor-qa/plagat-nazivo.jpg?v=1 1920w" sizes="100vw" width="1920" height="1005" alt="Kompas Regenerácie: Gabor Maté, 17. 12. 2026, 18:00">
  <div class="zv" id="zv" data-ticho hidden>
    <div class="zv-prepinac" id="prep">
      <button type="button" data-k="en" aria-pressed="true">V angličtine</button>
      <button type="button" data-k="sk" aria-pressed="false">So slovenským prekladom</button>
    </div>
    <div class="zv-ram"><iframe id="yt" title="Záznam večera" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <p class="zv-yt">Ak sa video nespustí, otvorte ho priamo na <a id="yt-link" href="#" target="_blank" rel="noopener">YouTube</a>.</p>
    <p class="zv-uvod">Záznam si môžete pozrieť celý naraz alebo po kapitolách v&nbsp;<a href="#slabikar">šlabikári pod videom</a>.</p>
  </div>
  <div class="obal obal--uzky" id="uvod">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumieť ADHD</p>
    <h1 id="h">Záznam večera s&nbsp;Gaborom</h1>
    <p class="uvodny" id="p">Záznam sa načítava. Ak sa neotvorí, pozrite si ho priamo na YouTube.</p>
    <div class="volby" id="volby" hidden>
      <a class="tl" id="tl-sk" hidden rel="noopener">Sledovať so slovenským prekladom</a>
      <a class="tl" id="tl-en" hidden rel="noopener">Sledovať v angličtine, bez prekladu</a>
    </div>
    <noscript><p class="pomoc">Záznam na YouTube: <a href="https://www.youtube.com/watch?v=ZYDAi5Ucniw">so slovenským prekladom</a> · <a href="https://www.youtube.com/watch?v=omZgdbYBJ4c">v angličtine</a></p></noscript>
    <p class="pomoc">Ak niečo nefunguje, napíšte na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
  </div>
</section>
<section class="sekcia slab-vchod" id="vase-slova" aria-labelledby="n-vase">
  <div class="obal obal--uzky">
    <p class="stitok">Vaše slová</p>
    <h2 id="n-vase">Čo vo vás z&nbsp;večera ostalo?</h2>
    <p class="uvodny">Boli ste na večere naživo alebo ste si záznam už pozreli? Stačí jedna veta: čo vás zasiahlo, čo ste pochopili, s&nbsp;čím odchádzate.</p>
    <div class="slab-preco"><p class="slab-preco__h">Prečo zbierame vaše slová</p><p>Mnohí ľudia s&nbsp;ADHD a&nbsp;ich blízki si dlho myslia, že sú v&nbsp;tom sami. Keď si niekto prečíta, čo prežíva iný človek, často prvýkrát pocíti, že mu niekto rozumie. Vaša jedna veta môže byť presne to, čo potrebuje počuť. Preto ich s&nbsp;vaším súhlasom zdieľame ďalej, tu na stránke aj na sociálnych sieťach, bez mena. Tak spolu tvoríme svet, v&nbsp;ktorom človek nie je so svojím trápením sám.</p></div>
    <p class="slab-pocet" hidden>Čo v&nbsp;nich ostalo, už napísalo <b data-pribehov>0</b> ľudí.</p>
    <div class="slab-pribeh slab-pribeh--vchod" data-kap="0"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <form class="slab-form" data-kap="0" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p0" class="slab-form__h">Napíšte jednu vetu</label>
            <textarea id="p0" name="text" rows="3" maxlength="900"></textarea>
            <label for="m0">Meno alebo prezývka (nepovinné)</label>
            <input id="m0" name="meno" maxlength="40" autocomplete="off">
            
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></div>
  </div>
</section>
<script type="application/json" id="slab-data">{"stopy": "Touto kapitolou už prešlo {n} ľudí.", "naj": "Najviac {s}.", "skupiny": {"adhd": "ľudí s ADHD", "rodic": "rodičov", "partner": "partnerov a blízkych", "zistujem": "tých, ktorí zisťujú, či sa ich to týka"}, "blizky": "Pozerám záznam večera s Gaborom Matém o ADHD. Je v ňom otázka, o ktorej by sme sa mohli porozprávať:", "url": "Záznam je zadarmo:", "odkaz": "https://kompasregeneracie.sk/gabor-qa/", "roz": {"1": "V čom je moja citlivosť darom a kedy ma bolí?", "2": "Aké bolo prostredie, v ktorom sme vyrastali? Čo z neho chceme odovzdať ďalej a čo nie?", "3": "Čo nás ako rodičov najviac stresuje a kto by nám mohol pomôcť?", "4": "Kedy som sa ako dieťa cítil prijatý len preto, že som bol?", "5": "Na koho sa môžeme obrátiť, keď je toho na nás priveľa?", "6": "S kým by som sa o tomto rozhodnutí chcel poradiť?"}}</script>
<section class="sekcia slab" id="slabikar" aria-labelledby="n-slab">
  <div class="obal obal--uzky">
    <p class="stitok">Šlabikár</p>
    <h2 id="n-slab">Šesť kapitol z&nbsp;večera s&nbsp;Gaborom</h2>
    <p class="uvodny">Záznam trvá skoro hodinu a&nbsp;pol. Šlabikár ho delí na šesť tém. Pri každej nájdete krátke úseky videa, Gaborove hlavné myšlienky a&nbsp;otázky, s&nbsp;ktorými sa dá ďalej pracovať sám aj s&nbsp;niekým blízkym.</p>
    <div class="slab-start" data-rast>
      <p class="slab-start__h">Začnite tam, kde ste vy</p>
      <ul class="temy temy--jemne slab-volby"><li><button type="button" data-kap="4" data-kto="adhd">Mám ADHD</button></li><li><button type="button" data-kap="3" data-kto="rodic">Som rodič</button></li><li><button type="button" data-kap="5" data-kto="partner">Som partner alebo blízky</button></li><li><button type="button" data-kap="1" data-kto="zistujem">Zisťujem, či sa ma to týka</button></li></ul>
    </div>
    <p class="slab-stav" hidden>Prejdené kapitoly: <b data-hotovych>0</b> zo 6</p>
    <details class="rozbal slab-kap" id="kapitola-1" data-kap="1">
      <summary><span class="slab-c" aria-hidden="true">1</span><span class="slab-sum"><span class="slab-meta">Kapitola 1 · asi 15 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Iný pohľad na ADHD</h3><span class="slab-o">Prečo sa Gabor nepýta, čo je s&nbsp;nami zle, ale čo sa nám stalo.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="219"><span class="kap-cas">3:39</span><span class="kap-nazov">Tri pohľady na správanie detí a záhradník<span class="klip-dlzka">1:36</span></span></button></li><li><button type="button" data-t="365"><span class="kap-cas">6:05</span><span class="kap-nazov">Diagnóza opisuje, ale nevysvetľuje<span class="klip-dlzka">1:07</span></span></button></li><li><button type="button" data-t="1440"><span class="kap-cas">24:00</span><span class="kap-nazov">Odpojenie ako spôsob, ako zvládnuť stres<span class="klip-dlzka">1:48</span></span></button></li><li><button type="button" data-t="1605"><span class="kap-cas">26:45</span><span class="kap-nazov">Citlivosť: dar aj zranenie<span class="klip-dlzka">3:10</span></span></button></li><li><button type="button" data-t="2642"><span class="kap-cas">44:02</span><span class="kap-nazov">ADHD a kreativita<span class="klip-dlzka">3:02</span></span></button></li><li><button type="button" data-t="4232"><span class="kap-cas">1:10:32</span><span class="kap-nazov">Ako sa ADHD prejavuje<span class="klip-dlzka">4:27</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Na správanie detí sa dá pozerať ako na problém, ktorý treba opraviť, ako na chorobu, ktorú treba liečiť, alebo ako na vývin. Gabor sa pýta ako záhradník: čo rastline chýba, aby sa jej darilo?</li><li>Diagnóza opíše, čo sa deje, ale nevysvetlí prečo. „Nikdy si nemýľte opis s&nbsp;vysvetlením.“</li><li>Keď sa stresu nedá uniknúť ani ho zmeniť, organizmus sa odpojí, aby sa chránil. Vypínanie je spôsob, ako to zvládnuť.</li><li>Citlivosť je dar aj zranenie. Citliví ľudia cítia viac bolesti a&nbsp;zároveň bývajú intuitívnejší a&nbsp;tvorivejší.</li><li>Tvorivosť patrí k&nbsp;citlivosti. Keď sa človek naučí lepšie sústrediť, o&nbsp;tvorivosť neprichádza.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Kedy sa ja „vypínam“? Pred čím sa tým možno chránim?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Všimnite si tento týždeň jednu chvíľu, keď sa odpojíte. Bez súdenia si zapíšte, čo sa dialo tesne pred ňou.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">V&nbsp;čom je moja citlivosť darom a&nbsp;kedy ma bolí?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="1" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        
        
        <div class="slab-pribeh" data-kap="1"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="1" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p1" class="slab-form__h">Kedy sa ja „vypínam“? Pred čím sa tým možno chránim?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p1" name="text" rows="3" maxlength="900"></textarea>
            <label for="m1">Meno alebo prezývka (nepovinné)</label>
            <input id="m1" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="1" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="1" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-2" data-kap="2">
      <summary><span class="slab-c" aria-hidden="true">2</span><span class="slab-sum"><span class="slab-meta">Kapitola 2 · asi 19 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Odkiaľ sa ADHD berie</h3><span class="slab-o">Gény, mozog, vzťahy a&nbsp;prostredie, v&nbsp;ktorom rastieme.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="315"><span class="kap-cas">5:15</span><span class="kap-nazov">Čo Gabor o genetike a traume naozaj tvrdí<span class="klip-dlzka">0:50</span></span></button></li><li><button type="button" data-t="593"><span class="kap-cas">9:53</span><span class="kap-nazov">Predispozícia nie je predurčenie<span class="klip-dlzka">4:40</span></span></button></li><li><button type="button" data-t="873"><span class="kap-cas">14:33</span><span class="kap-nazov">Ako sa vyvíja mozog: gény a skúsenosti<span class="klip-dlzka">6:55</span></span></button></li><li><button type="button" data-t="1288"><span class="kap-cas">21:28</span><span class="kap-nazov">Vzťah ako najdôležitejšie prostredie<span class="klip-dlzka">2:32</span></span></button></li><li><button type="button" data-t="1548"><span class="kap-cas">25:48</span><span class="kap-nazov">Prečo diagnóz pribúda<span class="klip-dlzka">0:57</span></span></button></li><li><button type="button" data-t="1795"><span class="kap-cas">29:55</span><span class="kap-nazov">Mozog sa dokáže meniť<span class="klip-dlzka">3:05</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Gény môžu k&nbsp;ADHD prispievať, no podľa Gabora ho neurčujú. „Predispozícia nie je predurčenie.“</li><li>So svojimi génmi nič neurobíme. S&nbsp;prostredím áno, preto mu Gabor venuje pozornosť.</li><li>Mozog sa vyvíja od tehotenstva do dospelosti v&nbsp;súhre génov a&nbsp;skúseností. Najsilnejší vplyv má citový vzťah s&nbsp;blízkymi dospelými.</li><li>Stres v&nbsp;tehotenstve ovplyvňuje vývin dieťaťa. Gabor zdôrazňuje, že tým nikoho neobviňuje. Chce, aby tehotné ženy dostali viac podpory.</li><li>Mozog sa dokáže meniť aj neskôr. Citlivé deti reagujú citlivo aj na dobré podmienky.</li></ul>
            <p class="slab-pozn">Toto je Gaborov pohľad. Časť odborníkov kladie na genetiku väčší dôraz.</p>
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Čo v&nbsp;mojom prostredí mi pomáha sústrediť sa a&nbsp;čo ma rozhadzuje?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Všímajte si počas týždňa, kde sa cítite najpokojnejšie. Čo také tam je?</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">Aké bolo prostredie, v&nbsp;ktorom sme vyrastali? Čo z&nbsp;neho chceme odovzdať ďalej a&nbsp;čo nie?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="2" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Ak chcete čítať ďalej</span> <a class="odkaz" href="https://www.martinus.sk/2329547-mytus-normalnosti/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mytus">Mýtus normálnosti</a>. O&nbsp;tom, odkiaľ pochádzajú psychické ťažkosti.</p>
        <div class="slab-pribeh" data-kap="2"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="2" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p2" class="slab-form__h">Čo v&nbsp;mojom prostredí mi pomáha sústrediť sa a&nbsp;čo ma rozhadzuje?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p2" name="text" rows="3" maxlength="900"></textarea>
            <label for="m2">Meno alebo prezývka (nepovinné)</label>
            <input id="m2" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="2" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="2" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-3" data-kap="3">
      <summary><span class="slab-c" aria-hidden="true">3</span><span class="slab-sum"><span class="slab-meta">Kapitola 3 · asi 18 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Deti a rodičia</h3><span class="slab-o">Ako dieťaťu pomôcť cez vzťah, nie cez tlak.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="1980"><span class="kap-cas">33:00</span><span class="kap-nazov">Stres rodičov a naladenie na dieťa<span class="klip-dlzka">3:55</span></span></button></li><li><button type="button" data-t="2397"><span class="kap-cas">39:57</span><span class="kap-nazov">Ako posilniť sebaistotu dieťaťa<span class="klip-dlzka">4:05</span></span></button></li><li><button type="button" data-t="4073"><span class="kap-cas">1:07:53</span><span class="kap-nazov">Vyčerpaný nervový systém dospievajúcich<span class="klip-dlzka">2:39</span></span></button></li><li><button type="button" data-t="4499"><span class="kap-cas">1:14:59</span><span class="kap-nazov">Keď sa dieťa v puberte zmení<span class="klip-dlzka">2:48</span></span></button></li><li><button type="button" data-t="4755"><span class="kap-cas">1:19:15</span><span class="kap-nazov">Ako pomôcť dieťaťu rozpoznať, že mu niekto ubližuje<span class="klip-dlzka">2:02</span></span></button></li><li><button type="button" data-t="4877"><span class="kap-cas">1:21:17</span><span class="kap-nazov">Impulzívne reakcie u detí<span class="klip-dlzka">2:23</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Rodičia svoje deti ľúbia a&nbsp;robia, čo môžu. Keď sú však sami vystresovaní, ťažšie sa na dieťa naladia. Gabor tým rodičov neobviňuje, chce im dať nástroj.</li><li>Pochvaly typu „si úžasný“ nefungujú. Pomáha tešiť sa z&nbsp;dieťaťa, tráviť s&nbsp;ním čas a&nbsp;naozaj počúvať, čo cíti.</li><li>Čím viac sa dieťa cíti spojené s&nbsp;rodičom a&nbsp;v&nbsp;bezpečí, tým menej ho zraní, čo o&nbsp;ňom hovorí okolie.</li><li>Jediná skutočná moc rodiča je, že sa s&nbsp;ním dieťa chce spájať. Bez vzťahu nemá rada kam dopadnúť.</li><li>Brzdiť impulzy sa dieťa nenaučí z&nbsp;rád. Táto schopnosť rastie v&nbsp;bezpečnom a&nbsp;pokojnom prostredí, začína sa pri pokoji rodiča.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Kedy moje dieťa naposledy cítilo, že sa z&nbsp;neho naozaj teším?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Doprajte si tento týždeň s&nbsp;dieťaťom aspoň jednu chvíľu bez rád a&nbsp;opráv. Len spolu.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">Čo nás ako rodičov najviac stresuje a&nbsp;kto by nám mohol pomôcť?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="3" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Ak chcete čítať ďalej</span> <a class="odkaz" href="https://www.martinus.sk/830061-drzte-sa-svojich-deti/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="deti">Držte sa svojich detí</a>. S&nbsp;Gordonom Neufeldom, o&nbsp;vzťahu rodičov a&nbsp;detí až po dospievanie.</p>
        <div class="slab-pribeh" data-kap="3"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="3" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p3" class="slab-form__h">Kedy moje dieťa naposledy cítilo, že sa z&nbsp;neho naozaj teším?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p3" name="text" rows="3" maxlength="900"></textarea>
            <label for="m3">Meno alebo prezývka (nepovinné)</label>
            <input id="m3" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="3" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="3" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-4" data-kap="4">
      <summary><span class="slab-c" aria-hidden="true">4</span><span class="slab-sum"><span class="slab-meta">Kapitola 4 · asi 16 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Ja sám so sebou</h3><span class="slab-o">Pre dospelých s&nbsp;ADHD: ako byť sám sebe dobrým rodičom.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="432"><span class="kap-cas">7:12</span><span class="kap-nazov">Gaborov vlastný príbeh s ADHD<span class="klip-dlzka">2:41</span></span></button></li><li><button type="button" data-t="2215"><span class="kap-cas">36:55</span><span class="kap-nazov">Ako dokončiť jednu vec, keď vidím päť ďalších<span class="klip-dlzka">3:02</span></span></button></li><li><button type="button" data-t="3244"><span class="kap-cas">54:04</span><span class="kap-nazov">Návyky, ktoré mi škodia<span class="klip-dlzka">3:24</span></span></button></li><li><button type="button" data-t="3448"><span class="kap-cas">57:28</span><span class="kap-nazov">Strach, že sklamem druhých<span class="klip-dlzka">3:22</span></span></button></li><li><button type="button" data-t="3650"><span class="kap-cas">1:00:50</span><span class="kap-nazov">ADHD a závislosti<span class="klip-dlzka">3:23</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Diagnóza pomohla Gaborovi porozumieť vlastnej mysli. Až potom dokázal napísať svoju prvú knihu.</li><li>Dospelý sa učí byť sám sebe rodičom. Namiesto otázky, ako dokončiť úlohu, sa Gabor pýta na celý život: spánok, obrazovky, prírodu, jedlo, pohyb, stres a&nbsp;to, s&nbsp;kým o&nbsp;ňom hovoríte.</li><li>Pri návyku, ktorý škodí, sa najprv opýtajte, čo vám dáva. Až potom sa dá hľadať iná cesta k&nbsp;tej istej potrebe. So súcitom, bez súdenia.</li><li>Strach, že sklamem druhých, je viera z&nbsp;detstva, keď prijatie záviselo od toho, či sme ostatných uspokojili. Dospelý si môže vybrať, či chce žiť vo vlastnej koži, alebo v&nbsp;hlavách iných.</li><li>Závislosti často súvisia s&nbsp;hľadaním dopamínu, teda pocitu, že som živý a&nbsp;sústredený.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Čo mi dáva návyk, ktorý by som rád zmenil?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Vyberte si na týždeň jednu vec: spánok, obrazovku, prírodu alebo pohyb. Urobte pre ňu jeden malý krok.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">Kedy som sa ako dieťa cítil prijatý len preto, že som bol?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="4" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Ak chcete čítať ďalej</span> <a class="odkaz" href="https://www.martinus.sk/870799-rozptylena-mysel/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mysel">Rozptýlená myseľ</a>. Gaborova prvá kniha, o&nbsp;ADHD. Napísal ju krátko po tom, ako mu ADHD diagnostikovali.</p>
        <div class="slab-pribeh" data-kap="4"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="4" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p4" class="slab-form__h">Čo mi dáva návyk, ktorý by som rád zmenil?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p4" name="text" rows="3" maxlength="900"></textarea>
            <label for="m4">Meno alebo prezývka (nepovinné)</label>
            <input id="m4" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="4" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="4" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-5" data-kap="5">
      <summary><span class="slab-c" aria-hidden="true">5</span><span class="slab-sum"><span class="slab-meta">Kapitola 5 · asi 11 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Vzťahy a podpora</h3><span class="slab-o">Partneri, matky a&nbsp;to, prečo na to nemáme byť sami.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="2824"><span class="kap-cas">47:04</span><span class="kap-nazov">Život s partnerom s ADHD<span class="klip-dlzka">3:29</span></span></button></li><li><button type="button" data-t="3033"><span class="kap-cas">50:33</span><span class="kap-nazov">ADHD a materstvo<span class="klip-dlzka">3:31</span></span></button></li><li><button type="button" data-t="3853"><span class="kap-cas">1:04:13</span><span class="kap-nazov">Ženy a muži, cesty liečby<span class="klip-dlzka">3:40</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Vo vzťahu s&nbsp;človekom s&nbsp;ADHD sa partner často stane jeho rodičom. Vzťahu to škodí a&nbsp;partner pri tom vyhorí. Zodpovednosť za vlastné uzdravenie nesie ten, kto ADHD má.</li><li>Matky dnes často zostávajú samy, nevyspaté a&nbsp;bez podpory. Ľudia celé tisícročia žili v&nbsp;menších spoločenstvách, kde matky podporovali iné matky a&nbsp;o&nbsp;deti sa starali aj tety, strýkovia a&nbsp;súrodenci.</li><li>„Nie je to vaša chyba. Vaše deti nie sú zo skla.“ Pomoc treba žiadať: od partnera, rodiny aj priateľov.</li><li>Chlapci dávajú ťažkosti najavo skôr navonok. Dievčatá sa častejšie vypnú a&nbsp;ostanú nepovšimnuté.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Kde vo vzťahu preberám zodpovednosť, ktorá nie je moja?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Požiadajte tento týždeň o&nbsp;pomoc jedného človeka, s&nbsp;ktorým ste sa o&nbsp;tom doteraz nerozprávali.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">Na koho sa môžeme obrátiť, keď je toho na nás priveľa?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="5" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        <p class="slab-kompas">Aj preto v&nbsp;Kompase Regenerácie budujeme <a class="odkaz" href="/komunita/">komunitu</a>, v&nbsp;ktorej ľudia nemusia byť na všetko sami.</p>
        
        <div class="slab-pribeh" data-kap="5"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="5" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p5" class="slab-form__h">Kde vo vzťahu preberám zodpovednosť, ktorá nie je moja?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p5" name="text" rows="3" maxlength="900"></textarea>
            <label for="m5">Meno alebo prezývka (nepovinné)</label>
            <input id="m5" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="5" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="5" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-6" data-kap="6">
      <summary><span class="slab-c" aria-hidden="true">6</span><span class="slab-sum"><span class="slab-meta">Kapitola 6 · asi 4 minút videa<span class="slab-je" hidden> · Prejdené</span></span><h3>Lieky a pomoc</h3><span class="slab-o">Kedy zvážiť lieky, ako ich vysadiť a&nbsp;kde hľadať ďalšiu pomoc.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Čo si pozrieť</p>
            <p class="slab-mala">Klik pustí video od tohto miesta.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="5020"><span class="kap-cas">1:23:40</span><span class="kap-nazov">Kedy zvážiť lieky<span class="klip-dlzka">1:49</span></span></button></li><li><button type="button" data-t="5129"><span class="kap-cas">1:25:29</span><span class="kap-nazov">Ako prestať brať lieky<span class="klip-dlzka">0:57</span></span></button></li><li><button type="button" data-t="4667"><span class="kap-cas">1:17:47</span><span class="kap-nazov">EMDR a hraničná porucha osobnosti<span class="klip-dlzka">1:28</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Čo Gabor hovorí</p>
            <ul class="zoznam slab-mysl"><li>Gabor nie je proti liekom. Keď písal svoju prvú knihu, sám ich bral a&nbsp;pomohli mu.</li><li>Ak robíte, čo sa dá, pre spánok, pohyb, výživu aj emócie, máte terapiu a&nbsp;stále to nestačí, lieky sa podľa neho oplatí vyskúšať.</li><li>Ak lieky pomáhajú a&nbsp;nerobia problémy, netreba na seba tlačiť, aby ste ich prestali brať. Vysadzujú sa postupne.</li><li>Dieťa by do liekov nemalo byť nútené. Dá sa s&nbsp;ním o&nbsp;nich otvorene porozprávať.</li></ul>
            <p class="slab-pozn">O&nbsp;liekoch sa vždy rozhodujte so svojím lekárom. Gabor hovorí o&nbsp;vlastnej skúsenosti a&nbsp;svojom pohľade.</p>
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pre seba</p><p class="slab-otazka">Čo všetko už pre seba robím a&nbsp;čo mi ešte chýba?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Ak chcete, skúste</p><p>Spíšte si otázky, s&nbsp;ktorými chcete ísť za lekárom alebo terapeutom.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkym</p><p class="slab-otazka">S&nbsp;kým by som sa o&nbsp;tomto rozhodnutí chcel poradiť?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="6" hidden>Poslať otázku blízkemu</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text správy je skopírovaný. Vložte ho do správy pre blízkeho.</p></div>
        </div>
        
        
        <div class="slab-pribeh" data-kap="6"><div class="slab-ini" hidden><p class="stitok">Iní odpovedali</p><ul class="slab-citaty" data-anon="anonymne"></ul></div>
          <details class="slab-podel"><summary>Odpovedať aj ostatným</summary>
          <form class="slab-form" data-kap="6" data-jazyk="sk" data-dik="Ďakujeme. Vaše slová sme dostali a&nbsp;s&nbsp;úctou ich prečítame." data-dik-web="Ďakujeme. Vaše slová sú už na stránke a&nbsp;môžu niekomu pomôcť." data-chyba="Nepodarilo sa odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-kratke="Napíšte prosím aspoň pár slov." data-vyber="Vyberte prosím, čo s&nbsp;vašimi slovami môžeme urobiť." hidden novalidate>
            <label for="p6" class="slab-form__h">Čo všetko už pre seba robím a&nbsp;čo mi ešte chýba?<span class="slab-form__pod">Vaša odpoveď, stačí jedna veta:</span></label>
            <textarea id="p6" name="text" rows="3" maxlength="900"></textarea>
            <label for="m6">Meno alebo prezývka (nepovinné)</label>
            <input id="m6" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Prečo zbierame vaše slová, píšeme <a href="#vase-slova">hore pod videom</a>.</p>
            <fieldset>
              <legend>Čo s&nbsp;tým môžeme urobiť?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zverejniť tu na stránke bez mena</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zverejniť aj s&nbsp;mojím menom</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Len si to prečítať v&nbsp;tíme Kompasu a&nbsp;poslať Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Môžete to použiť aj na sociálnych sieťach Kompasu Regenerácie. Ak ste vybrali „bez mena“, aj tam bude bez mena.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepíšte mená iných ľudí ani nič, podľa čoho by vás niekto spoznal. Text sa na stránke ukáže hneď, nevhodné texty skryjeme. Ak budete chcieť svoj text stiahnuť, napíšte na michal@kompasregeneracie.sk. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>. Ak je vám ťažko, krízové linky sú nižšie na stránke.</p>
            <button class="tl tl--tmave tl--male" type="submit">Poslať</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete sa o&nbsp;tom porozprávať aj s&nbsp;ďalšími ľuďmi? <a href="#januar">V&nbsp;januári sa stretneme v&nbsp;Kruhoch.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="6" data-a="Mám prejdené" data-b="Prejdené ✓" hidden>Mám prejdené</button>
        <p class="slab-stopy" data-kap="6" hidden></p>
      </div>
    </details>
    <div class="karta karta--salvia slab-knihy" data-rast>
      <h3>Knihy, ktoré Gabor na večere spomenul</h3>
      <ul class="slab-kniznica"><li><a class="slab-kniha__n" href="https://www.martinus.sk/870799-rozptylena-mysel/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mysel">Rozptýlená myseľ</a><span>Gaborova prvá kniha, o&nbsp;ADHD. Napísal ju krátko po tom, ako mu ADHD diagnostikovali.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.sk/830061-drzte-sa-svojich-deti/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="deti">Držte sa svojich detí</a><span>S&nbsp;Gordonom Neufeldom, o&nbsp;vzťahu rodičov a&nbsp;detí až po dospievanie.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.sk/2329547-mytus-normalnosti/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mytus">Mýtus normálnosti</a><span>O&nbsp;tom, odkiaľ pochádzajú psychické ťažkosti.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.sk/803419-v-risi-hladnych-duchov/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="duchovia">V&nbsp;ríši hladných duchov</a><span>O&nbsp;závislostiach.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.sk/3051969-brainstorm/kniha?z=BNRSIG&utm_source=z%3DBNRSIG&utm_medium=url&utm_campaign=partner" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="brainstorm">Brainstorm</a><span>Od Daniela J. Siegela, o&nbsp;mozgu dospievajúcich. Len v&nbsp;angličtine.</span></li></ul>
      <p class="slab-mala">Odkazy vedú do kníhkupectva Martinus. Keď cez ne knihu kúpite, Kompas Regenerácie dostane malú províziu a&nbsp;vás to nestojí nič navyše. Knihy si môžete požičať aj v&nbsp;knižnici.</p>
    </div>
    <details class="rozbal slab-cely">
      <summary><h3>Celý záznam po minútach</h3></summary>
      <ol class="kap-zoznam"><li><button type="button" data-t="0"><span class="kap-cas">0:00</span><span class="kap-nazov">Úvod</span></button></li><li><button type="button" data-t="98"><span class="kap-cas">1:38</span><span class="kap-nazov">Prečo Gabor hovorí o ADHD práve teraz</span></button></li><li><button type="button" data-t="219"><span class="kap-cas">3:39</span><span class="kap-nazov">Tri pohľady na správanie detí a záhradník</span></button></li><li><button type="button" data-t="315"><span class="kap-cas">5:15</span><span class="kap-nazov">Čo Gabor o genetike a traume naozaj tvrdí</span></button></li><li><button type="button" data-t="365"><span class="kap-cas">6:05</span><span class="kap-nazov">Diagnóza opisuje, ale nevysvetľuje</span></button></li><li><button type="button" data-t="432"><span class="kap-cas">7:12</span><span class="kap-nazov">Gaborov vlastný príbeh s ADHD</span></button></li><li><button type="button" data-t="593"><span class="kap-cas">9:53</span><span class="kap-nazov">Predispozícia nie je predurčenie</span></button></li><li><button type="button" data-t="873"><span class="kap-cas">14:33</span><span class="kap-nazov">Ako sa vyvíja mozog: gény a skúsenosti</span></button></li><li><button type="button" data-t="1288"><span class="kap-cas">21:28</span><span class="kap-nazov">Vzťah ako najdôležitejšie prostredie</span></button></li><li><button type="button" data-t="1440"><span class="kap-cas">24:00</span><span class="kap-nazov">Odpojenie ako spôsob, ako zvládnuť stres</span></button></li><li><button type="button" data-t="1548"><span class="kap-cas">25:48</span><span class="kap-nazov">Prečo diagnóz pribúda</span></button></li><li><button type="button" data-t="1605"><span class="kap-cas">26:45</span><span class="kap-nazov">Citlivosť: dar aj zranenie</span></button></li><li><button type="button" data-t="1795"><span class="kap-cas">29:55</span><span class="kap-nazov">Mozog sa dokáže meniť</span></button></li><li><button type="button" data-t="1980"><span class="kap-cas">33:00</span><span class="kap-nazov">Stres rodičov a naladenie na dieťa</span></button></li></ol><h4 class="kap-pod">Otázky z&nbsp;publika</h4><ol class="kap-zoznam"><li><button type="button" data-t="2215"><span class="kap-cas">36:55</span><span class="kap-nazov">Ako dokončiť jednu vec, keď vidím päť ďalších</span></button></li><li><button type="button" data-t="2397"><span class="kap-cas">39:57</span><span class="kap-nazov">Ako posilniť sebaistotu dieťaťa</span></button></li><li><button type="button" data-t="2642"><span class="kap-cas">44:02</span><span class="kap-nazov">ADHD a kreativita</span></button></li><li><button type="button" data-t="2824"><span class="kap-cas">47:04</span><span class="kap-nazov">Život s partnerom s ADHD</span></button></li><li><button type="button" data-t="3033"><span class="kap-cas">50:33</span><span class="kap-nazov">ADHD a materstvo</span></button></li><li><button type="button" data-t="3244"><span class="kap-cas">54:04</span><span class="kap-nazov">Návyky, ktoré mi škodia</span></button></li><li><button type="button" data-t="3448"><span class="kap-cas">57:28</span><span class="kap-nazov">Strach, že sklamem druhých</span></button></li><li><button type="button" data-t="3650"><span class="kap-cas">1:00:50</span><span class="kap-nazov">ADHD a závislosti</span></button></li><li><button type="button" data-t="3853"><span class="kap-cas">1:04:13</span><span class="kap-nazov">Ženy a muži, cesty liečby</span></button></li><li><button type="button" data-t="4073"><span class="kap-cas">1:07:53</span><span class="kap-nazov">Vyčerpaný nervový systém dospievajúcich</span></button></li><li><button type="button" data-t="4232"><span class="kap-cas">1:10:32</span><span class="kap-nazov">Ako sa ADHD prejavuje<span class="kap-pozn kap-pozn--sk">Asi minútu tu nie je počuť tlmočenie.</span></span></button></li><li><button type="button" data-t="4499"><span class="kap-cas">1:14:59</span><span class="kap-nazov">Keď sa dieťa v puberte zmení</span></button></li><li><button type="button" data-t="4667"><span class="kap-cas">1:17:47</span><span class="kap-nazov">EMDR a hraničná porucha osobnosti</span></button></li><li><button type="button" data-t="4755"><span class="kap-cas">1:19:15</span><span class="kap-nazov">Ako pomôcť dieťaťu rozpoznať, že mu niekto ubližuje</span></button></li><li><button type="button" data-t="4877"><span class="kap-cas">1:21:17</span><span class="kap-nazov">Impulzívne reakcie u detí</span></button></li><li><button type="button" data-t="5020"><span class="kap-cas">1:23:40</span><span class="kap-nazov">Kedy zvážiť lieky</span></button></li><li><button type="button" data-t="5129"><span class="kap-cas">1:25:29</span><span class="kap-nazov">Ako prestať brať lieky<span class="kap-pozn">O&nbsp;liekoch sa vždy rozhodujte so svojím lekárom. Gabor tu hovorí o&nbsp;vlastnej skúsenosti.</span></span></button></li><li><button type="button" data-t="5186"><span class="kap-cas">1:26:26</span><span class="kap-nazov">Záver a poďakovanie</span></button></li></ol>
    </details>
  </div>
</section>
<section class="sekcia dalej" aria-label="Podporte túto prácu">
  <div class="obal obal--uzky">
    <div class="karta karta--salvia januar" id="januar" data-rast>
      <h3>Porozprávajme sa o&nbsp;tom spolu</h3>
      <p>V&nbsp;januári pripravujeme spoločné pozeranie záznamu a&nbsp;Kruhy, malé skupiny, v&nbsp;ktorých si ľudia s&nbsp;podobnou skúsenosťou navzájom vypočujú, čo v&nbsp;nich Gaborove slová otvorili. Termín vám pošleme e-mailom.</p>
      <form class="januar-form" action="/gabor-qa/kruhy-januar.php" method="post" data-ok="Ďakujeme. Termín Kruhov vám pošleme e-mailom." data-chyba="Nepodarilo sa to odoslať. Skúste to prosím o&nbsp;chvíľu znova." data-email="Skontrolujte prosím e-mailovú adresu.">
        <input type="hidden" name="jazyk" value="sk">
        <label for="j-meno">Meno</label><input id="j-meno" name="meno" required maxlength="120" autocomplete="name">
        <label for="j-email">E-mail</label><input id="j-email" name="email" type="email" required maxlength="200" autocomplete="email">
        <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="tl tl--tmave" type="submit">Chcem pozvánku do Kruhov</button>
        <p class="slab-mala">E-mail použijeme len na pozvánku do Kruhov a&nbsp;správy k&nbsp;nim. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>.</p>
        <p class="januar-sprava" role="status" hidden></p>
      </form>
    </div>
    <div class="karta" data-rast>
      <h3>Podporte túto prácu</h3>
      <p>Večer bol zadarmo a&nbsp;záznam aj šlabikár ostávajú zadarmo pre všetkých. Ak vám niečo dali a&nbsp;môžete, podporte nás darom. Pomôžete Kompasu Regenerácie v&nbsp;ďalšej práci.</p>
      <div class="sumy"><a class="tl tl--druhe" href="https://donate.stripe.com/4gMdRa9Qt4dH59dcIT6kg05">20 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/6oU3cwgeRaC559d6kv6kg04">10 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/3cIbJ2bYB11v6dh9wH6kg03">5 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/14AeVe2o1h0tbxB5gr6kg02">Iná suma</a></div>
      <p class="drobne">Platby bezpečne spracúva Stripe. Dary prijíma občianske združenie Kruh Zeme, ktoré stojí za Kompasom Regenerácie.</p>
    </div>
    <div class="karta karta--broskyna" data-rast>
      <h3>Ak je vám ťažko</h3>
      <ul class="krizove-linky"><li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, aj chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li><li>Česko: Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a> (nonstop)</li><li>V&nbsp;ohrození života volajte <a href="tel:112">112</a>.</li></ul>
    </div>
  </div>
</section>
<section class="sekcia tma svetla" data-tma data-ticho aria-labelledby="n-svetla">
  <div class="obal obal--uzky svetla__text">
    <h2 id="n-svetla">Nie ste v&nbsp;tom sami</h2>
    <p class="uvodny">Každé svetielko je jeden človek, ktorý sa prihlásil na večer s&nbsp;Gaborom. Zo Slovenska aj z&nbsp;Česka.</p>
    <p class="svetla__pocet" aria-live="polite" hidden>Prihlásilo sa nás <b data-pocet>0</b>.</p>
    <p class="svetla__cakame">Svetielka sa načítavajú.</p>
  </div>
  <div class="svetla__siet" data-zdroj="/gabor-qa/registracie.json" aria-hidden="true"><canvas></canvas></div>
  <div class="obal svetla__pata">
    <span aria-hidden="true">Česko</span>
    <button class="svetla__stop" type="button" aria-pressed="false" data-stoj="Zastaviť svetlá" data-pusti="Pustiť svetlá" hidden>Zastaviť svetlá</button>
    <span aria-hidden="true">Slovensko</span>
  </div>
</section>
</main>
<script src="/assets/kompas.js?v=80e1710c"></script>
<script>
(function(){
  var GH = 'https://raw.githubusercontent.com/kompasregeneracie-create/kompas-web/main/gabor-qa/nazivo/link.json';
  var LOK = '/gabor-qa/nazivo/link.json';
  var hotovo = false;
  function ok(y){ return /^https:\/\/((www\.|m\.)?youtube\.com|youtu\.be)\//.test(y||'') ? y : ''; }
  function citaj(u){
    var c = window.AbortController ? new AbortController() : null;
    if(c) setTimeout(function(){ c.abort(); }, 4000);
    return fetch(u + '?t=' + Date.now(), {cache:'no-store', signal: c && c.signal})
      .then(function(r){ return r.ok ? r.json() : null; })
      .then(function(d){ return d || {}; })
      .catch(function(){ return {}; });
  }
  function skus(){
    if(hotovo || document.hidden) return;
    Promise.all([citaj(GH), citaj(LOK)]).then(function(v){
      var n = 0;
      ['sk','en'].forEach(function(k){
        var y = ok(v[0][k]) || ok(v[1][k]);
        var a = document.getElementById('tl-' + k);
        if(y){ a.href = y; a.hidden = false; }
        if(!a.hidden) n++;
      });
      if(!n) return;
      if(!hotovo && hraj(v)) return;
      var moj = document.getElementById('tl-en'), iny = document.getElementById('tl-sk');
      moj.className = 'tl tl--hlavne'; iny.className = 'tl tl--druhe';
      moj.parentNode.insertBefore(moj, moj.parentNode.firstElementChild);
      document.getElementById('volby').hidden = false;
      document.getElementById('h').textContent = "Záznam večera s&nbsp;Gaborom";
      document.getElementById('p').innerHTML = "Vyberte si, ako chcete pozerať.";
      document.querySelector('.nazivo .stitok').textContent = "Gabor Maté: Porozumieť ADHD";
      if(n == 2) hotovo = true;
    });
  }
  var linky = {}, hra = '';
  function id(y){ var m = /(?:[?&]v=|youtu\.be\/|\/live\/|\/embed\/)([\w-]{11})/.exec(y||''); return m ? m[1] : ''; }
  function pust(k, t){
    if(!linky[k] || (hra === k && t === undefined)) return;
    hra = k;
    document.getElementById('yt').src = 'https://www.youtube-nocookie.com/embed/' + id(linky[k]) + '?playsinline=1&rel=0' + (t === undefined ? '' : '&autoplay=1&start=' + t);
    [].forEach.call(document.querySelectorAll('.kap-pozn--sk'), function(x){ x.hidden = k !== 'sk'; });
    document.getElementById('yt-link').href = linky[k];
    [].forEach.call(document.querySelectorAll('#prep button'), function(b){ b.setAttribute('aria-pressed', b.dataset.k === k); });
  }
  function hraj(v){
    ['sk','en'].forEach(function(k){ var y = ok(v[0][k]) || ok(v[1][k]); if(y && id(y)) linky[k] = y; });
    var ma = linky['en'] ? 'en' : (linky['sk'] ? 'sk' : '');
    if(!ma) return false;
    [].forEach.call(document.querySelectorAll('#prep button'), function(b){ b.hidden = !linky[b.dataset.k]; b.onclick = function(){ pust(b.dataset.k); sleduj('video', {jazyk:b.dataset.k}); }; });
    document.getElementById('prep').hidden = !(linky.sk && linky.en);
    if(!hra){
      document.querySelector('.nazivo-plagat').hidden = true;
      document.getElementById('uvod').hidden = true;
      document.getElementById('zv').hidden = false;
      pust(ma);
    }
    if(linky.sk && linky.en) hotovo = true;
    return true;
  }
  /* Meranie (Umami, anonymne): ako ľudia prechádzajú šlabikár */
  function sleduj(n, d){ if(window.umami) try{ umami.track(n, d || {}); }catch(e){} }
  var SD = {}; try{ SD = JSON.parse(document.getElementById('slab-data').textContent); }catch(e){}
  var KTO = ''; try{ KTO = localStorage.getItem('kompas-slabikar-kto') || ''; }catch(e){}
  [].forEach.call(document.querySelectorAll('.slab-kap'), function(d){ var raz = false; d.addEventListener('toggle', function(){ if(d.open && !raz){ raz = true; sleduj('kapitola', {kap:d.dataset.kap}); } }); });
  /* Šlabikár: úseky videa, kde začať, prejdené kapitoly (pamätá si to len tento prehliadač) */
  [].forEach.call(document.querySelectorAll('button[data-t]'), function(b){ b.onclick = function(){
    if(!hra) return;
    [].forEach.call(document.querySelectorAll('button[data-t]'), function(x){ x.removeAttribute('aria-current'); });
    b.setAttribute('aria-current', 'true');
    pust(hra, Math.max(0, +b.dataset.t - (hra === 'en' ? 5 : 0)));
    sleduj('klip', {t:b.dataset.t});
    document.getElementById('zv').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block:'start'});
  }; });
  [].forEach.call(document.querySelectorAll('.slab-volby button'), function(b){ b.onclick = function(){
    [].forEach.call(document.querySelectorAll('.slab-volby li'), function(x){ x.classList.remove('je'); });
    b.parentNode.classList.add('je');
    KTO = b.dataset.kto || ''; try{ localStorage.setItem('kompas-slabikar-kto', KTO); }catch(e){}
    sleduj('start', {kto:KTO});
    var d = document.getElementById('kapitola-' + b.dataset.kap);
    d.open = true;
    d.scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block:'start'});
  }; });
  var KLUC = 'kompas-slabikar-gabor', hot = {};
  try{ hot = JSON.parse(localStorage.getItem(KLUC) || '{}') || {}; }catch(e){}
  function stav(){
    var n = 0;
    [].forEach.call(document.querySelectorAll('.slab-hotovo'), function(b){
      var je = !!hot[b.dataset.kap], d = document.getElementById('kapitola-' + b.dataset.kap);
      b.hidden = false; b.setAttribute('aria-pressed', je); b.textContent = je ? b.dataset.b : b.dataset.a;
      d.classList.toggle('prejdena', je); d.querySelector('.slab-je').hidden = !je;
      if(je) n++;
    });
    var s = document.querySelector('.slab-stav'); s.hidden = !n; s.querySelector('[data-hotovych]').textContent = n;
  }
  [].forEach.call(document.querySelectorAll('.slab-hotovo'), function(b){ b.onclick = function(){
    hot[b.dataset.kap] = !hot[b.dataset.kap];
    try{ localStorage.setItem(KLUC, JSON.stringify(hot)); }catch(e){}
    stav();
    if(hot[b.dataset.kap]){
      var st = {}; try{ st = JSON.parse(localStorage.getItem('kompas-slabikar-stopy') || '{}') || {}; }catch(e){}
      sleduj('prejdene', {kap:b.dataset.kap});
      if(!st[b.dataset.kap]){
        st[b.dataset.kap] = 1; try{ localStorage.setItem('kompas-slabikar-stopy', JSON.stringify(st)); }catch(e){}
        fetch(PR + 'api.php', {method:'POST', body:new URLSearchParams({akcia:'stopa', kap:b.dataset.kap, kto:KTO})}).catch(function(){});
      }
    }
  }; });
  stav();
  /* Príbehy: formulár pri kapitole a schválené príbehy z verejne.json */
  var PR = '/gabor-qa/pribehy/';
  function citaty(){
    fetch(PR + 'verejne.json?t=' + Date.now(), {cache:'no-store'}).then(function(r){ return r.ok ? r.json() : null; }).then(function(v){
      if(!v) return;
      if(v.pocet > 2){ var e = document.querySelector('.slab-pocet'); e.hidden = false; e.querySelector('[data-pribehov]').textContent = v.pocet; }
      [].forEach.call(document.querySelectorAll('.slab-stopy'), function(p){
        var x = (v.stopy || {})[p.dataset.kap]; if(!x || x.spolu < 5 || !SD.stopy) return;
        var t = SD.stopy.replace('{n}', x.spolu), sk = x.skupiny || {}, naj = '', max = 0;
        Object.keys(sk).forEach(function(k){ if(k !== 'iny' && SD.skupiny[k] && sk[k] > max){ max = sk[k]; naj = k; } });
        if(naj && max >= 3) t += ' ' + SD.naj.replace('{s}', SD.skupiny[naj]);
        p.textContent = t; p.hidden = false;
      });
      [].forEach.call(document.querySelectorAll('.slab-pribeh'), function(d){
        var zoz = d.querySelector('.slab-citaty'), moje = (v.pribehy || []).filter(function(x){ return String(x.kap) === d.dataset.kap; }).slice(0, 3);
        zoz.textContent = '';
        moje.forEach(function(x){ var li = document.createElement('li'); li.textContent = '„' + x.text + '“'; var m = document.createElement('small'); m.textContent = x.meno || zoz.dataset.anon; li.appendChild(m); zoz.appendChild(li); });
        d.querySelector('.slab-ini').hidden = !moje.length;
      });
    }).catch(function(){});
  }
  [].forEach.call(document.querySelectorAll('.slab-form'), function(f){
    f.hidden = false;
    var soc = f.querySelector('.volba--socky'), dik = f.querySelector('.slab-dik');
    [].forEach.call(f.querySelectorAll('input[name=suhlas]'), function(r){ r.onchange = function(){ soc.hidden = f.suhlas.value === 'tim'; dik.hidden = true; if(soc.hidden) f.socky.checked = false; }; });
    f.onsubmit = function(e){
      e.preventDefault();
      var text = f.text.value.trim();
      if(text.length < 10){ dik.hidden = false; dik.textContent = f.dataset.kratke; f.text.focus(); return; }
      if(!f.suhlas.value){ dik.hidden = false; dik.innerHTML = f.dataset.vyber; f.querySelector('fieldset input').focus(); return; }
      var b = f.querySelector('button'); b.disabled = true;
      var data = new URLSearchParams({akcia:'pribeh', kap:f.dataset.kap, jazyk:f.dataset.jazyk, text:text, meno:f.meno.value, suhlas:f.suhlas.value, socky:f.socky.checked ? 'ano' : '', web:f.web.value});
      fetch(PR + 'api.php', {method:'POST', body:data}).then(function(r){ return r.json(); }).then(function(x){
        if(!x.ok) throw 0;
        var verejne = f.suhlas.value !== 'tim';
        dik.hidden = false; dik.innerHTML = verejne ? f.dataset.dikWeb : f.dataset.dik;
        if(verejne){
          var ob = f.closest('.slab-pribeh'), zz = ob.querySelector('.slab-citaty'), li = document.createElement('li'), mm = document.createElement('small');
          li.textContent = '„' + text + '“'; mm.textContent = (f.suhlas.value === 'meno' && f.meno.value.trim()) || zz.dataset.anon; li.appendChild(mm);
          zz.insertBefore(li, zz.firstChild); ob.querySelector('.slab-ini').hidden = false;
        }
        [].forEach.call(f.querySelectorAll('textarea,input,fieldset,label,.slab-mala,button'), function(x){ x.hidden = true; });
        if(window.umami) try{ umami.track('pribeh', {kap:f.dataset.kap}); }catch(e){}
        var pd = f.closest('.slab-podel'); if(pd){ pd.querySelector('summary').hidden = true; }
      }).catch(function(){ dik.hidden = false; dik.textContent = f.dataset.chyba; b.disabled = false; });
    };
  });
  /* Poslať otázku blízkemu: zdieľanie z mobilu, inak skopírovaný text */
  [].forEach.call(document.querySelectorAll('.slab-blizky'), function(b){
    if(!SD.roz) return;
    b.hidden = false;
    b.onclick = function(){
      var k = b.dataset.kap, odk = SD.odkaz + '?utm_source=blizky&utm_medium=slabikar&utm_campaign=kapitola-' + k;
      var text = SD.blizky + '\n\n„' + SD.roz[k] + '“\n\n' + SD.url + ' ' + odk;
      sleduj('blizky', {kap:k});
      var ok = b.parentNode.querySelector('.slab-blizky-ok');
      if(navigator.share){ navigator.share({text:text}).catch(function(){}); return; }
      var hotovo = function(){ ok.hidden = false; };
      if(navigator.clipboard) navigator.clipboard.writeText(text).then(hotovo, function(){ prompt('', text); });
      else prompt('', text);
    };
  });
  /* Január: záujem o Kruhy */
  var jf = document.querySelector('.januar-form');
  if(jf){
    var js = jf.querySelector('.januar-sprava');
    var q = new URLSearchParams(location.search).get('kruhy');
    if(q){ js.hidden = false; js.textContent = q === 'ok' ? jf.dataset.ok : (q === 'email' ? jf.dataset.email : jf.dataset.chyba); }
    jf.onsubmit = function(e){
      e.preventDefault();
      var tl = jf.querySelector('button'); tl.disabled = true;
      fetch(jf.action, {method:'POST', body:new FormData(jf), headers:{'Accept':'application/json'}}).then(function(r){ return r.json(); }).then(function(x){
        js.hidden = false;
        if(x.ok){ js.textContent = jf.dataset.ok; [].forEach.call(jf.querySelectorAll('label,input,button,.slab-mala'), function(el){ el.hidden = true; }); sleduj('kruhy-januar'); }
        else { js.textContent = x.kod === 'email' ? jf.dataset.email : jf.dataset.chyba; tl.disabled = false; }
      }).catch(function(){ js.hidden = false; js.textContent = jf.dataset.chyba; tl.disabled = false; });
    };
  }
  citaty();
  skus();
  setInterval(skus, 30000);
  document.addEventListener('visibilitychange', skus);
})();
</script>
</body>
</html>
