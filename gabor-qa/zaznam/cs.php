<?php if (!defined('BRANA_OK')) { http_response_code(403); exit; } ?>
<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gabor Maté: Porozumět ADHD · Kompas Regenerace</title>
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
    <a class="logo" href="/cz/gabor-qa/"><img src="/assets/logo.png?v=2" alt="Kompas Regenerace" width="705" height="96"></a>
    <span class="cip">Záznam</span>
  </div>
</header>
<main id="obsah">
<section class="tma nazivo">
  <img class="nazivo-plagat" src="/gabor-qa/plagat-nazivo.jpg?v=1" srcset="/gabor-qa/plagat-nazivo-960.jpg?v=1 960w, /gabor-qa/plagat-nazivo.jpg?v=1 1920w" sizes="100vw" width="1920" height="1005" alt="Kompas Regenerace: Gabor Maté, 17. 12. 2026, 18:00">
  <div class="zv" id="zv" data-ticho hidden>
    <div class="zv-prepinac" id="prep">
      <button type="button" data-k="sk" aria-pressed="true">Se slovenským překladem</button>
      <button type="button" data-k="en" aria-pressed="false">V angličtině</button>
    </div>
    <div class="zv-ram"><iframe id="yt" title="Záznam večera" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <p class="zv-yt">Pokud se video nespustí, otevřete ho přímo na <a id="yt-link" href="#" target="_blank" rel="noopener">YouTube</a>.</p>
    <p class="zv-uvod">Záznam si můžete pustit celý najednou nebo po kapitolách ve <a href="#slabikar">slabikáři pod videem</a>.</p>
  </div>
  <div class="obal obal--uzky" id="uvod">
    <p class="stitok" style="justify-content:center">Gabor Maté: Porozumět ADHD</p>
    <h1 id="h">Záznam večera s&nbsp;Gaborem</h1>
    <p class="uvodny" id="p">Záznam se načítá. Pokud se neotevře, podívejte se na něj přímo na YouTube.</p>
    <div class="volby" id="volby" hidden>
      <a class="tl" id="tl-sk" hidden rel="noopener">Sledovat se slovenským překladem</a>
      <a class="tl" id="tl-en" hidden rel="noopener">Sledovat v angličtině, bez překladu</a>
    </div>
    <noscript><p class="pomoc">Záznam na YouTube: <a href="https://www.youtube.com/watch?v=ZYDAi5Ucniw">se slovenským překladem</a> · <a href="https://www.youtube.com/watch?v=omZgdbYBJ4c">v angličtině</a></p></noscript>
    <p class="pomoc">Pokud něco nefunguje, napište na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
  </div>
</section>
<section class="sekcia slab-vchod" id="vase-slova" aria-labelledby="n-vase">
  <div class="obal obal--uzky">
    <p class="stitok">Vaše slova</p>
    <h2 id="n-vase">Co ve vás z&nbsp;večera zůstalo?</h2>
    <p class="uvodny">Byli jste na večeru naživo nebo jste si záznam už pustili? Stačí jedna věta: co vás zasáhlo, co jste pochopili, s&nbsp;čím odcházíte.</p>
    <div class="slab-preco"><p class="slab-preco__h">Proč sbíráme vaše slova</p><p>Mnoho lidí s&nbsp;ADHD a&nbsp;jejich blízkých si dlouho myslí, že jsou v&nbsp;tom sami. Když si někdo přečte, co prožívá jiný člověk, často poprvé ucítí, že mu někdo rozumí. Vaše jedna věta může být přesně to, co potřebuje slyšet. Proto je s&nbsp;vaším souhlasem sdílíme dál, tady na stránce i&nbsp;na sociálních sítích, bez jména. Tak spolu tvoříme svět, ve kterém člověk není se svým trápením sám.</p></div>
    <p class="slab-pocet" hidden>Co v&nbsp;nich zůstalo, už napsalo <b data-pribehov>0</b> lidí.</p>
    <div class="slab-pribeh slab-pribeh--vchod" data-kap="0"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <form class="slab-form" data-kap="0" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p0" class="slab-form__h">Napište jednu větu</label>
            <textarea id="p0" name="text" rows="3" maxlength="900"></textarea>
            <label for="m0">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m0" name="meno" maxlength="40" autocomplete="off">
            
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></div>
  </div>
</section>
<script type="application/json" id="slab-data">{"stopy": "Touto kapitolou už prošlo {n} lidí.", "naj": "Nejvíc {s}.", "skupiny": {"adhd": "lidí s ADHD", "rodic": "rodičů", "partner": "partnerů a blízkých", "zistujem": "těch, kdo zjišťují, jestli se jich to týká"}, "blizky": "Koukám na záznam večera s Gaborem Matém o ADHD. Je v něm otázka, o které bychom si mohli promluvit:", "url": "Záznam je zdarma:", "odkaz": "https://kompasregeneracie.sk/cz/gabor-qa/", "roz": {"1": "V čem je moje citlivost darem a kdy mě bolí?", "2": "Jaké bylo prostředí, ve kterém jsme vyrůstali? Co z něj chceme předat dál a co ne?", "3": "Co nás jako rodiče nejvíc stresuje a kdo by nám mohl pomoct?", "4": "Kdy jsem se jako dítě cítil přijatý jen proto, že jsem byl?", "5": "Na koho se můžeme obrátit, když je toho na nás moc?", "6": "S kým bych se o tomhle rozhodnutí chtěl poradit?"}}</script>
<section class="sekcia slab" id="slabikar" aria-labelledby="n-slab">
  <div class="obal obal--uzky">
    <p class="stitok">Slabikář</p>
    <h2 id="n-slab">Šest kapitol z&nbsp;večera s&nbsp;Gaborem</h2>
    <p class="uvodny">Záznam trvá skoro hodinu a&nbsp;půl. Slabikář ho dělí na šest témat. U&nbsp;každého najdete krátké úseky videa, Gaborovy hlavní myšlenky a&nbsp;otázky, se kterými se dá dál pracovat sám i&nbsp;s&nbsp;někým blízkým.</p>
    <div class="slab-start" data-rast>
      <p class="slab-start__h">Začněte tam, kde jste vy</p>
      <ul class="temy temy--jemne slab-volby"><li><button type="button" data-kap="4" data-kto="adhd">Mám ADHD</button></li><li><button type="button" data-kap="3" data-kto="rodic">Jsem rodič</button></li><li><button type="button" data-kap="5" data-kto="partner">Jsem partner nebo blízký</button></li><li><button type="button" data-kap="1" data-kto="zistujem">Zjišťuji, jestli se mě to týká</button></li></ul>
    </div>
    <p class="slab-stav" hidden>Prošlé kapitoly: <b data-hotovych>0</b> z 6</p>
    <details class="rozbal slab-kap" id="kapitola-1" data-kap="1">
      <summary><span class="slab-c" aria-hidden="true">1</span><span class="slab-sum"><span class="slab-meta">Kapitola 1 · asi 15 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Jiný pohled na ADHD</h3><span class="slab-o">Proč se Gabor neptá, co je s&nbsp;námi špatně, ale co se nám stalo.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="219"><span class="kap-cas">3:39</span><span class="kap-nazov">Tři pohledy na chování dětí a zahradník<span class="klip-dlzka">1:36</span></span></button></li><li><button type="button" data-t="365"><span class="kap-cas">6:05</span><span class="kap-nazov">Diagnóza popisuje, ale nevysvětluje<span class="klip-dlzka">1:07</span></span></button></li><li><button type="button" data-t="1440"><span class="kap-cas">24:00</span><span class="kap-nazov">Odpojení jako způsob, jak zvládnout stres<span class="klip-dlzka">1:48</span></span></button></li><li><button type="button" data-t="1605"><span class="kap-cas">26:45</span><span class="kap-nazov">Citlivost: dar i zranění<span class="klip-dlzka">3:10</span></span></button></li><li><button type="button" data-t="2642"><span class="kap-cas">44:02</span><span class="kap-nazov">ADHD a kreativita<span class="klip-dlzka">3:02</span></span></button></li><li><button type="button" data-t="4232"><span class="kap-cas">1:10:32</span><span class="kap-nazov">Jak se ADHD projevuje<span class="klip-dlzka">4:27</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Na chování dětí se dá dívat jako na problém, který je třeba opravit, jako na nemoc, kterou je třeba léčit, nebo jako na vývoj. Gabor se ptá jako zahradník: co rostlině chybí, aby se jí dařilo?</li><li>Diagnóza popíše, co se děje, ale nevysvětlí proč. „Nikdy si nepleťte popis s&nbsp;vysvětlením.“</li><li>Když stresu nejde uniknout ani ho změnit, organismus se odpojí, aby se chránil. Vypínání je způsob, jak to zvládnout.</li><li>Citlivost je dar i zranění. Citliví lidé cítí víc bolesti a&nbsp;zároveň bývají intuitivnější a&nbsp;tvořivější.</li><li>Tvořivost patří k&nbsp;citlivosti. Když se člověk naučí lépe soustředit, o&nbsp;tvořivost nepřichází.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Kdy se já „vypínám“? Před čím se tím možná chráním?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Všimněte si tento týden jedné chvíle, kdy se odpojíte. Bez odsuzování si zapište, co se dělo těsně před ní.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">V&nbsp;čem je moje citlivost darem a&nbsp;kdy mě bolí?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="1" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        
        
        <div class="slab-pribeh" data-kap="1"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="1" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p1" class="slab-form__h">Kdy se já „vypínám“? Před čím se tím možná chráním?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p1" name="text" rows="3" maxlength="900"></textarea>
            <label for="m1">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m1" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="1" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="1" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-2" data-kap="2">
      <summary><span class="slab-c" aria-hidden="true">2</span><span class="slab-sum"><span class="slab-meta">Kapitola 2 · asi 19 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Odkud se ADHD bere</h3><span class="slab-o">Geny, mozek, vztahy a&nbsp;prostředí, ve kterém rosteme.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="315"><span class="kap-cas">5:15</span><span class="kap-nazov">Co Gabor o genetice a traumatu doopravdy tvrdí<span class="klip-dlzka">0:50</span></span></button></li><li><button type="button" data-t="593"><span class="kap-cas">9:53</span><span class="kap-nazov">Predispozice není předurčení<span class="klip-dlzka">4:40</span></span></button></li><li><button type="button" data-t="873"><span class="kap-cas">14:33</span><span class="kap-nazov">Jak se vyvíjí mozek: geny a zkušenosti<span class="klip-dlzka">6:55</span></span></button></li><li><button type="button" data-t="1288"><span class="kap-cas">21:28</span><span class="kap-nazov">Vztah jako nejdůležitější prostředí<span class="klip-dlzka">2:32</span></span></button></li><li><button type="button" data-t="1548"><span class="kap-cas">25:48</span><span class="kap-nazov">Proč diagnóz přibývá<span class="klip-dlzka">0:57</span></span></button></li><li><button type="button" data-t="1795"><span class="kap-cas">29:55</span><span class="kap-nazov">Mozek se dokáže měnit<span class="klip-dlzka">3:05</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Geny mohou k&nbsp;ADHD přispívat, ale podle Gabora ho neurčují. „Predispozice není předurčení.“</li><li>Se svými geny nic neuděláme. S&nbsp;prostředím ano, proto mu Gabor věnuje pozornost.</li><li>Mozek se vyvíjí od těhotenství do dospělosti v&nbsp;souhře genů a&nbsp;zkušeností. Nejsilnější vliv má citový vztah s&nbsp;blízkými dospělými.</li><li>Stres v&nbsp;těhotenství ovlivňuje vývoj dítěte. Gabor zdůrazňuje, že tím nikoho neobviňuje. Chce, aby těhotné ženy dostaly víc podpory.</li><li>Mozek se dokáže měnit i&nbsp;později. Citlivé děti reagují citlivě i&nbsp;na dobré podmínky.</li></ul>
            <p class="slab-pozn">Toto je Gaborův pohled. Část odborníků klade na genetiku větší důraz.</p>
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Co v&nbsp;mém prostředí mi pomáhá soustředit se a&nbsp;co mě rozhazuje?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Všímejte si během týdne, kde se cítíte nejklidněji. Co tam je?</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">Jaké bylo prostředí, ve kterém jsme vyrůstali? Co z&nbsp;něj chceme předat dál a&nbsp;co ne?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="2" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Pokud chcete číst dál</span> <a class="odkaz" href="https://www.martinus.cz/872735-mytus-normalnosti/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mytus">Mýtus normálnosti</a>. O&nbsp;tom, odkud pocházejí psychické potíže.</p>
        <div class="slab-pribeh" data-kap="2"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="2" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p2" class="slab-form__h">Co v&nbsp;mém prostředí mi pomáhá soustředit se a&nbsp;co mě rozhazuje?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p2" name="text" rows="3" maxlength="900"></textarea>
            <label for="m2">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m2" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="2" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="2" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-3" data-kap="3">
      <summary><span class="slab-c" aria-hidden="true">3</span><span class="slab-sum"><span class="slab-meta">Kapitola 3 · asi 18 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Děti a rodiče</h3><span class="slab-o">Jak dítěti pomoct přes vztah, ne přes tlak.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="1980"><span class="kap-cas">33:00</span><span class="kap-nazov">Stres rodičů a naladění na dítě<span class="klip-dlzka">3:55</span></span></button></li><li><button type="button" data-t="2397"><span class="kap-cas">39:57</span><span class="kap-nazov">Jak posílit sebedůvěru dítěte<span class="klip-dlzka">4:05</span></span></button></li><li><button type="button" data-t="4073"><span class="kap-cas">1:07:53</span><span class="kap-nazov">Vyčerpaný nervový systém dospívajících<span class="klip-dlzka">2:39</span></span></button></li><li><button type="button" data-t="4499"><span class="kap-cas">1:14:59</span><span class="kap-nazov">Když se dítě v pubertě změní<span class="klip-dlzka">2:48</span></span></button></li><li><button type="button" data-t="4755"><span class="kap-cas">1:19:15</span><span class="kap-nazov">Jak pomoct dítěti rozpoznat, že mu někdo ubližuje<span class="klip-dlzka">2:02</span></span></button></li><li><button type="button" data-t="4877"><span class="kap-cas">1:21:17</span><span class="kap-nazov">Impulzivní reakce u dětí<span class="klip-dlzka">2:23</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Rodiče své děti milují a&nbsp;dělají, co můžou. Když jsou ale sami ve stresu, hůř se na dítě naladí. Gabor tím rodiče neobviňuje, chce jim dát nástroj.</li><li>Pochvaly typu „jsi úžasný“ nefungují. Pomáhá mít z&nbsp;dítěte radost, trávit s&nbsp;ním čas a&nbsp;opravdu poslouchat, co cítí.</li><li>Čím víc se dítě cítí spojené s&nbsp;rodičem a&nbsp;v&nbsp;bezpečí, tím méně ho zraní, co o&nbsp;něm říká okolí.</li><li>Jediná skutečná moc rodiče je, že se s&nbsp;ním dítě chce spojovat. Bez vztahu nemá rada kam dopadnout.</li><li>Brzdit impulzy se dítě nenaučí z&nbsp;rad. Tahle schopnost roste v&nbsp;bezpečném a&nbsp;klidném prostředí, začíná se u&nbsp;klidu rodiče.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Kdy moje dítě naposledy cítilo, že z&nbsp;něj mám opravdovou radost?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Dopřejte si tento týden s&nbsp;dítětem aspoň jednu chvíli bez rad a&nbsp;oprav. Jen spolu.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">Co nás jako rodiče nejvíc stresuje a&nbsp;kdo by nám mohl pomoct?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="3" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Pokud chcete číst dál</span> <a class="odkaz" href="https://www.martinus.cz/964609-drzte-si-sve-deti/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="deti">Držte si své děti</a>. S&nbsp;Gordonem Neufeldem, o&nbsp;vztahu rodičů a&nbsp;dětí až po dospívání.</p>
        <div class="slab-pribeh" data-kap="3"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="3" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p3" class="slab-form__h">Kdy moje dítě naposledy cítilo, že z&nbsp;něj mám opravdovou radost?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p3" name="text" rows="3" maxlength="900"></textarea>
            <label for="m3">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m3" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="3" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="3" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-4" data-kap="4">
      <summary><span class="slab-c" aria-hidden="true">4</span><span class="slab-sum"><span class="slab-meta">Kapitola 4 · asi 16 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Já sám se sebou</h3><span class="slab-o">Pro dospělé s&nbsp;ADHD: jak být sám sobě dobrým rodičem.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="432"><span class="kap-cas">7:12</span><span class="kap-nazov">Gaborův vlastní příběh s ADHD<span class="klip-dlzka">2:41</span></span></button></li><li><button type="button" data-t="2215"><span class="kap-cas">36:55</span><span class="kap-nazov">Jak dokončit jednu věc, když vidím pět dalších<span class="klip-dlzka">3:02</span></span></button></li><li><button type="button" data-t="3244"><span class="kap-cas">54:04</span><span class="kap-nazov">Návyky, které mi škodí<span class="klip-dlzka">3:24</span></span></button></li><li><button type="button" data-t="3448"><span class="kap-cas">57:28</span><span class="kap-nazov">Strach, že zklamu druhé<span class="klip-dlzka">3:22</span></span></button></li><li><button type="button" data-t="3650"><span class="kap-cas">1:00:50</span><span class="kap-nazov">ADHD a závislosti<span class="klip-dlzka">3:23</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Diagnóza pomohla Gaborovi porozumět vlastní mysli. Až potom dokázal napsat svou první knihu.</li><li>Dospělý se učí být sám sobě rodičem. Místo otázky, jak dokončit úkol, se Gabor ptá na celý život: spánek, obrazovky, přírodu, jídlo, pohyb, stres a&nbsp;to, s&nbsp;kým o&nbsp;něm mluvíte.</li><li>U&nbsp;návyku, který škodí, se nejdřív zeptejte, co vám dává. Až potom se dá hledat jiná cesta ke stejné potřebě. Se soucitem, bez odsuzování.</li><li>Strach, že zklamu druhé, je víra z&nbsp;dětství, kdy přijetí záviselo na tom, jestli jsme ostatní uspokojili. Dospělý si může vybrat, jestli chce žít ve vlastní kůži, nebo v&nbsp;hlavách druhých.</li><li>Závislosti často souvisí s&nbsp;hledáním dopaminu, tedy pocitu, že jsem živý a&nbsp;soustředěný.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Co mi dává návyk, který bych rád změnil?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Vyberte si na týden jednu věc: spánek, obrazovku, přírodu nebo pohyb. Udělejte pro ni jeden malý krok.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">Kdy jsem se jako dítě cítil přijatý jen proto, že jsem byl?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="4" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        
        <p class="slab-kniha-kap"><span class="stitok">Pokud chcete číst dál</span> <a class="odkaz" href="https://www.martinus.cz/947381-roztekana-mysl/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mysel">Roztěkaná mysl</a>. Gaborova první kniha, o&nbsp;ADHD. Napsal ji krátce poté, co mu ADHD diagnostikovali.</p>
        <div class="slab-pribeh" data-kap="4"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="4" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p4" class="slab-form__h">Co mi dává návyk, který bych rád změnil?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p4" name="text" rows="3" maxlength="900"></textarea>
            <label for="m4">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m4" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="4" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="4" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-5" data-kap="5">
      <summary><span class="slab-c" aria-hidden="true">5</span><span class="slab-sum"><span class="slab-meta">Kapitola 5 · asi 11 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Vztahy a podpora</h3><span class="slab-o">Partneři, matky a&nbsp;to, proč na to nemáme být sami.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="2824"><span class="kap-cas">47:04</span><span class="kap-nazov">Život s partnerem s ADHD<span class="klip-dlzka">3:29</span></span></button></li><li><button type="button" data-t="3033"><span class="kap-cas">50:33</span><span class="kap-nazov">ADHD a mateřství<span class="klip-dlzka">3:31</span></span></button></li><li><button type="button" data-t="3853"><span class="kap-cas">1:04:13</span><span class="kap-nazov">Ženy a muži, cesty léčby<span class="klip-dlzka">3:40</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Ve vztahu s&nbsp;člověkem s&nbsp;ADHD se partner často stane jeho rodičem. Vztahu to škodí a&nbsp;partner při tom vyhoří. Odpovědnost za vlastní uzdravení nese ten, kdo ADHD má.</li><li>Matky dnes často zůstávají samy, nevyspalé a&nbsp;bez podpory. Lidé celá tisíciletí žili v&nbsp;menších společenstvích, kde matky podporovaly jiné matky a&nbsp;o&nbsp;děti se staraly i&nbsp;tety, strýcové a&nbsp;sourozenci.</li><li>„Není to vaše chyba. Vaše děti nejsou ze skla.“ O&nbsp;pomoc je potřeba žádat: partnera, rodinu i&nbsp;přátele.</li><li>Kluci dávají potíže najevo spíš navenek. Dívky se častěji vypnou a&nbsp;zůstanou nepovšimnuté.</li></ul>
            
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Kde ve vztahu přebírám odpovědnost, která není moje?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Požádejte tento týden o&nbsp;pomoc jednoho člověka, se kterým jste o&nbsp;tom dosud nemluvili.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">Na koho se můžeme obrátit, když je toho na nás moc?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="5" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        <p class="slab-kompas">I&nbsp;proto v&nbsp;Kompasu Regenerace budujeme <a class="odkaz" href="/komunita/">komunitu</a>, ve které lidé nemusí být na všechno sami.</p>
        
        <div class="slab-pribeh" data-kap="5"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="5" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p5" class="slab-form__h">Kde ve vztahu přebírám odpovědnost, která není moje?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p5" name="text" rows="3" maxlength="900"></textarea>
            <label for="m5">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m5" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="5" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="5" hidden></p>
      </div>
    </details>
    <details class="rozbal slab-kap" id="kapitola-6" data-kap="6">
      <summary><span class="slab-c" aria-hidden="true">6</span><span class="slab-sum"><span class="slab-meta">Kapitola 6 · asi 4 minut videa<span class="slab-je" hidden> · Prošlé</span></span><h3>Léky a pomoc</h3><span class="slab-o">Kdy zvážit léky, jak je vysadit a&nbsp;kde hledat další pomoc.</span></span></summary>
      <div class="slab-telo">
        <div class="slab-dva">
          <div>
            <p class="stitok">Co si pustit</p>
            <p class="slab-mala">Kliknutí pustí video od tohoto místa.</p>
            <ol class="kap-zoznam klipy"><li><button type="button" data-t="5020"><span class="kap-cas">1:23:40</span><span class="kap-nazov">Kdy zvážit léky<span class="klip-dlzka">1:49</span></span></button></li><li><button type="button" data-t="5129"><span class="kap-cas">1:25:29</span><span class="kap-nazov">Jak přestat brát léky<span class="klip-dlzka">0:57</span></span></button></li><li><button type="button" data-t="4667"><span class="kap-cas">1:17:47</span><span class="kap-nazov">EMDR a hraniční porucha osobnosti<span class="klip-dlzka">1:28</span></span></button></li></ol>
          </div>
          <div>
            <p class="stitok">Co Gabor říká</p>
            <ul class="zoznam slab-mysl"><li>Gabor není proti lékům. Když psal svou první knihu, sám je bral a&nbsp;pomohly mu.</li><li>Pokud děláte, co se dá, pro spánek, pohyb, výživu i&nbsp;emoce, máte terapii a&nbsp;pořád to nestačí, léky se podle něj vyplatí vyzkoušet.</li><li>Pokud léky pomáhají a&nbsp;nedělají problémy, není potřeba na sebe tlačit, abyste je přestali brát. Vysazují se postupně.</li><li>Dítě by do léků nemělo být nuceno. Dá se s&nbsp;ním o&nbsp;nich otevřeně promluvit.</li></ul>
            <p class="slab-pozn">O&nbsp;lécích se vždy rozhodujte se svým lékařem. Gabor mluví o&nbsp;vlastní zkušenosti a&nbsp;svém pohledu.</p>
          </div>
        </div>
        <div class="slab-tri">
          <div class="karta karta--salvia"><p class="stitok">Otázka pro sebe</p><p class="slab-otazka">Co všechno už pro sebe dělám a&nbsp;co mi ještě chybí?</p></div>
          <div class="karta karta--broskyna"><p class="stitok">Pokud chcete, zkuste</p><p>Sepište si otázky, se kterými chcete jít za lékařem nebo terapeutem.</p></div>
          <div class="karta"><p class="stitok">Na rozhovor s&nbsp;blízkým</p><p class="slab-otazka">S&nbsp;kým bych se o&nbsp;tomhle rozhodnutí chtěl poradit?</p><button class="tl tl--druhe tl--male slab-blizky" type="button" data-kap="6" hidden>Poslat otázku blízkému</button><p class="slab-mala slab-blizky-ok" role="status" hidden>Text zprávy je zkopírovaný. Vložte ho do zprávy pro blízkého.</p></div>
        </div>
        
        
        <div class="slab-pribeh" data-kap="6"><div class="slab-ini" hidden><p class="stitok">Jiní odpověděli</p><ul class="slab-citaty" data-anon="anonymně"></ul></div>
          <details class="slab-podel"><summary>Odpovědět i&nbsp;ostatním</summary>
          <form class="slab-form" data-kap="6" data-jazyk="cs" data-dik="Děkujeme. Vaše slova jsme dostali a&nbsp;s&nbsp;úctou je přečteme." data-dik-web="Děkujeme. Vaše slova jsou už na stránce a&nbsp;můžou někomu pomoct." data-chyba="Nepodařilo se odeslat. Zkuste to prosím za chvíli znovu." data-kratke="Napište prosím aspoň pár slov." data-vyber="Vyberte prosím, co s&nbsp;vašimi slovy můžeme udělat." hidden novalidate>
            <label for="p6" class="slab-form__h">Co všechno už pro sebe dělám a&nbsp;co mi ještě chybí?<span class="slab-form__pod">Vaše odpověď, stačí jedna věta:</span></label>
            <textarea id="p6" name="text" rows="3" maxlength="900"></textarea>
            <label for="m6">Jméno nebo přezdívka (nepovinné)</label>
            <input id="m6" name="meno" maxlength="40" autocomplete="off">
            <p class="slab-mala">Proč sbíráme vaše slova, píšeme <a href="#vase-slova">nahoře pod videem</a>.</p>
            <fieldset>
              <legend>Co s&nbsp;tím můžeme udělat?</legend>
              <label class="volba"><input type="radio" name="suhlas" value="web"> <span>Zveřejnit tady na stránce bez jména</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="meno"> <span>Zveřejnit i&nbsp;s&nbsp;mým jménem</span></label>
              <label class="volba"><input type="radio" name="suhlas" value="tim"> <span>Jen si to přečíst v&nbsp;týmu Kompasu a&nbsp;poslat Gaborovi</span></label>
              <label class="volba volba--socky" hidden><input type="checkbox" name="socky" value="ano"> <span>Můžete to použít i&nbsp;na sociálních sítích Kompasu Regenerace. Pokud jste vybrali „bez jména“, i&nbsp;tam bude bez jména.</span></label>
            </fieldset>
            <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="slab-mala">Prosím, nepište jména jiných lidí ani nic, podle čeho by vás někdo poznal. Text se na stránce ukáže hned, nevhodné texty skryjeme. Pokud budete chtít svůj text stáhnout, napište na michal@kompasregeneracie.sk. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>. Když je vám těžko, krizové linky jsou níže na stránce.</p>
            <button class="tl tl--tmave tl--male" type="submit">Odeslat</button>
            <p class="slab-dik" role="status" hidden></p>
          </form></details>
        </div>
        <p class="slab-most">Chcete si o&nbsp;tom promluvit i&nbsp;s&nbsp;dalšími lidmi? <a href="#januar">V&nbsp;lednu se potkáme v&nbsp;Kruzích.</a></p>
        <button class="tl tl--druhe tl--male slab-hotovo" type="button" data-kap="6" data-a="Mám prošlé" data-b="Prošlé ✓" hidden>Mám prošlé</button>
        <p class="slab-stopy" data-kap="6" hidden></p>
      </div>
    </details>
    <div class="karta karta--salvia slab-knihy" data-rast>
      <h3>Knihy, které Gabor na večeru zmínil</h3>
      <ul class="slab-kniznica"><li><a class="slab-kniha__n" href="https://www.martinus.cz/947381-roztekana-mysl/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mysel">Roztěkaná mysl</a><span>Gaborova první kniha, o&nbsp;ADHD. Napsal ji krátce poté, co mu ADHD diagnostikovali.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.cz/964609-drzte-si-sve-deti/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="deti">Držte si své děti</a><span>S&nbsp;Gordonem Neufeldem, o&nbsp;vztahu rodičů a&nbsp;dětí až po dospívání.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.cz/872735-mytus-normalnosti/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="mytus">Mýtus normálnosti</a><span>O&nbsp;tom, odkud pocházejí psychické potíže.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.cz/1012269-v-risi-hladovych-duchu/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="duchovia">V&nbsp;říši hladových duchů</a><span>O&nbsp;závislostech.</span></li><li><a class="slab-kniha__n" href="https://www.martinus.cz/3051969-brainstorm/kniha" target="_blank" rel="sponsored noopener" data-umami-event="kniha" data-umami-event-kniha="brainstorm">Brainstorm</a><span>Od Daniela J. Siegela, o&nbsp;mozku dospívajících. Jen v&nbsp;angličtině.</span></li></ul>
      <p class="slab-mala">Odkazy vedou do knihkupectví Martinus. Když přes ně knihu koupíte, Kompas Regenerace dostane malou provizi a&nbsp;vás to nestojí nic navíc. Knihy si můžete půjčit i&nbsp;v&nbsp;knihovně.</p>
    </div>
    <details class="rozbal slab-cely">
      <summary><h3>Celý záznam po minutách</h3></summary>
      <ol class="kap-zoznam"><li><button type="button" data-t="0"><span class="kap-cas">0:00</span><span class="kap-nazov">Úvod</span></button></li><li><button type="button" data-t="98"><span class="kap-cas">1:38</span><span class="kap-nazov">Proč Gabor mluví o ADHD právě teď</span></button></li><li><button type="button" data-t="219"><span class="kap-cas">3:39</span><span class="kap-nazov">Tři pohledy na chování dětí a zahradník</span></button></li><li><button type="button" data-t="315"><span class="kap-cas">5:15</span><span class="kap-nazov">Co Gabor o genetice a traumatu doopravdy tvrdí</span></button></li><li><button type="button" data-t="365"><span class="kap-cas">6:05</span><span class="kap-nazov">Diagnóza popisuje, ale nevysvětluje</span></button></li><li><button type="button" data-t="432"><span class="kap-cas">7:12</span><span class="kap-nazov">Gaborův vlastní příběh s ADHD</span></button></li><li><button type="button" data-t="593"><span class="kap-cas">9:53</span><span class="kap-nazov">Predispozice není předurčení</span></button></li><li><button type="button" data-t="873"><span class="kap-cas">14:33</span><span class="kap-nazov">Jak se vyvíjí mozek: geny a zkušenosti</span></button></li><li><button type="button" data-t="1288"><span class="kap-cas">21:28</span><span class="kap-nazov">Vztah jako nejdůležitější prostředí</span></button></li><li><button type="button" data-t="1440"><span class="kap-cas">24:00</span><span class="kap-nazov">Odpojení jako způsob, jak zvládnout stres</span></button></li><li><button type="button" data-t="1548"><span class="kap-cas">25:48</span><span class="kap-nazov">Proč diagnóz přibývá</span></button></li><li><button type="button" data-t="1605"><span class="kap-cas">26:45</span><span class="kap-nazov">Citlivost: dar i zranění</span></button></li><li><button type="button" data-t="1795"><span class="kap-cas">29:55</span><span class="kap-nazov">Mozek se dokáže měnit</span></button></li><li><button type="button" data-t="1980"><span class="kap-cas">33:00</span><span class="kap-nazov">Stres rodičů a naladění na dítě</span></button></li></ol><h4 class="kap-pod">Otázky z&nbsp;publika</h4><ol class="kap-zoznam"><li><button type="button" data-t="2215"><span class="kap-cas">36:55</span><span class="kap-nazov">Jak dokončit jednu věc, když vidím pět dalších</span></button></li><li><button type="button" data-t="2397"><span class="kap-cas">39:57</span><span class="kap-nazov">Jak posílit sebedůvěru dítěte</span></button></li><li><button type="button" data-t="2642"><span class="kap-cas">44:02</span><span class="kap-nazov">ADHD a kreativita</span></button></li><li><button type="button" data-t="2824"><span class="kap-cas">47:04</span><span class="kap-nazov">Život s partnerem s ADHD</span></button></li><li><button type="button" data-t="3033"><span class="kap-cas">50:33</span><span class="kap-nazov">ADHD a mateřství</span></button></li><li><button type="button" data-t="3244"><span class="kap-cas">54:04</span><span class="kap-nazov">Návyky, které mi škodí</span></button></li><li><button type="button" data-t="3448"><span class="kap-cas">57:28</span><span class="kap-nazov">Strach, že zklamu druhé</span></button></li><li><button type="button" data-t="3650"><span class="kap-cas">1:00:50</span><span class="kap-nazov">ADHD a závislosti</span></button></li><li><button type="button" data-t="3853"><span class="kap-cas">1:04:13</span><span class="kap-nazov">Ženy a muži, cesty léčby</span></button></li><li><button type="button" data-t="4073"><span class="kap-cas">1:07:53</span><span class="kap-nazov">Vyčerpaný nervový systém dospívajících</span></button></li><li><button type="button" data-t="4232"><span class="kap-cas">1:10:32</span><span class="kap-nazov">Jak se ADHD projevuje<span class="kap-pozn kap-pozn--sk">Asi minutu tu není slyšet tlumočení.</span></span></button></li><li><button type="button" data-t="4499"><span class="kap-cas">1:14:59</span><span class="kap-nazov">Když se dítě v pubertě změní</span></button></li><li><button type="button" data-t="4667"><span class="kap-cas">1:17:47</span><span class="kap-nazov">EMDR a hraniční porucha osobnosti</span></button></li><li><button type="button" data-t="4755"><span class="kap-cas">1:19:15</span><span class="kap-nazov">Jak pomoct dítěti rozpoznat, že mu někdo ubližuje</span></button></li><li><button type="button" data-t="4877"><span class="kap-cas">1:21:17</span><span class="kap-nazov">Impulzivní reakce u dětí</span></button></li><li><button type="button" data-t="5020"><span class="kap-cas">1:23:40</span><span class="kap-nazov">Kdy zvážit léky</span></button></li><li><button type="button" data-t="5129"><span class="kap-cas">1:25:29</span><span class="kap-nazov">Jak přestat brát léky<span class="kap-pozn">O&nbsp;lécích se vždy rozhodujte se svým lékařem. Gabor tu mluví o&nbsp;vlastní zkušenosti.</span></span></button></li><li><button type="button" data-t="5186"><span class="kap-cas">1:26:26</span><span class="kap-nazov">Závěr a poděkování</span></button></li></ol>
    </details>
  </div>
</section>
<section class="sekcia dalej" aria-label="Podpořte tuto práci">
  <div class="obal obal--uzky">
    <div class="karta karta--salvia januar" id="januar" data-rast>
      <h3>Promluvme si o&nbsp;tom spolu</h3>
      <p>V&nbsp;lednu připravujeme společné sledování záznamu a&nbsp;Kruhy, malé skupiny, ve kterých si lidé s&nbsp;podobnou zkušeností navzájem vyslechnou, co v&nbsp;nich Gaborova slova otevřela. Termín vám pošleme e-mailem.</p>
      <form class="januar-form" action="/gabor-qa/kruhy-januar.php" method="post" data-ok="Děkujeme. Termín Kruhů vám pošleme e-mailem." data-chyba="Nepodařilo se to odeslat. Zkuste to prosím za chvíli znovu." data-email="Zkontrolujte prosím e-mailovou adresu.">
        <input type="hidden" name="jazyk" value="cs">
        <label for="j-meno">Jméno</label><input id="j-meno" name="meno" required maxlength="120" autocomplete="name">
        <label for="j-email">E-mail</label><input id="j-email" name="email" type="email" required maxlength="200" autocomplete="email">
        <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="tl tl--tmave" type="submit">Chci pozvánku do Kruhů</button>
        <p class="slab-mala">E-mail použijeme jen na pozvánku do Kruhů a&nbsp;zprávy k&nbsp;nim. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>.</p>
        <p class="januar-sprava" role="status" hidden></p>
      </form>
    </div>
    <div class="karta" data-rast>
      <h3>Podpořte tuto práci</h3>
      <p>Večer byl zdarma a&nbsp;záznam i&nbsp;slabikář zůstávají zdarma pro všechny. Pokud vám něco daly a&nbsp;můžete, podpořte nás darem. Pomůžete Kompasu Regenerace v&nbsp;další práci.</p>
      <div class="sumy"><a class="tl tl--druhe" href="https://donate.stripe.com/4gMdRa9Qt4dH59dcIT6kg05">20 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/6oU3cwgeRaC559d6kv6kg04">10 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/3cIbJ2bYB11v6dh9wH6kg03">5 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/14AeVe2o1h0tbxB5gr6kg02">Jiná částka</a></div>
      <p class="drobne">Platby v&nbsp;eurech bezpečně zpracovává Stripe. Dary přijímá slovenské občanské sdružení Kruh Zeme, které stojí za Kompasem Regenerace.</p>
    </div>
    <div class="karta karta--broskyna" data-rast>
      <h3>Když je vám těžko</h3>
      <ul class="krizove-linky"><li>Česko: Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a> (nonstop)</li><li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, i chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li><li>V&nbsp;ohrožení života volejte <a href="tel:112">112</a>.</li></ul>
    </div>
  </div>
</section>
<section class="sekcia tma svetla" data-tma data-ticho aria-labelledby="n-svetla">
  <div class="obal obal--uzky svetla__text">
    <h2 id="n-svetla">Nejste v&nbsp;tom sami</h2>
    <p class="uvodny">Každé světýlko je jeden člověk, který se přihlásil na večer s&nbsp;Gaborem. Ze Slovenska i&nbsp;z&nbsp;Česka.</p>
    <p class="svetla__pocet" aria-live="polite" hidden>Přihlásilo se nás <b data-pocet>0</b>.</p>
    <p class="svetla__cakame">Světýlka se načítají.</p>
  </div>
  <div class="svetla__siet" data-zdroj="/gabor-qa/registracie.json" aria-hidden="true"><canvas></canvas></div>
  <div class="obal svetla__pata">
    <span aria-hidden="true">Česko</span>
    <button class="svetla__stop" type="button" aria-pressed="false" data-stoj="Zastavit světla" data-pusti="Pustit světla" hidden>Zastavit světla</button>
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
      var moj = document.getElementById('tl-sk'), iny = document.getElementById('tl-en');
      moj.className = 'tl tl--hlavne'; iny.className = 'tl tl--druhe';
      moj.parentNode.insertBefore(moj, moj.parentNode.firstElementChild);
      document.getElementById('volby').hidden = false;
      document.getElementById('h').textContent = "Záznam večera s&nbsp;Gaborem";
      document.getElementById('p').innerHTML = "Vyberte si, jak chcete sledovat.";
      document.querySelector('.nazivo .stitok').textContent = "Gabor Maté: Porozumět ADHD";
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
    var ma = linky['sk'] ? 'sk' : (linky['en'] ? 'en' : '');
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
