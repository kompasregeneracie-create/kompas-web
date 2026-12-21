# -*- coding: utf-8 -*-
"""Vyrobí stále stránky živého vysielania (SK + CZ, každá so slovenským prekladom a v angličtine),
ktoré presmerujú na YouTube.

YouTube linky sa menia v gabor-qa/nazivo/link.json ("sk" = so slovenským prekladom, "en" = anglický originál). Stránka ho číta z GitHubu
(stačí git push, prejaví sa do ~5 minút) a ak GitHub neodpovie, zo súboru na hostingu.
"""
import os, re
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = re.search(r'/assets/kompas\.css\?v=\w+', open(f'{K}/gabor-qa/vitajte/index.html', encoding='utf-8').read()).group(0)
js = '/assets/' + re.search(r'kompas\.js\?v=\w+', open(f'{K}/gabor-qa/index.html', encoding='utf-8').read()).group(0)

T = {
 'sk': dict(cesta='gabor-qa/nazivo', domov='/gabor-qa/', znacka='Kompas Regenerácie', stitok='Gabor Maté: Porozumieť ADHD',
   cakame='Záznam večera s&nbsp;Gaborom', cakame_p='Záznam sa načítava. Ak sa neotvorí, pozrite si ho priamo na YouTube.',
   ideme='Záznam večera s&nbsp;Gaborom', ideme_p='Vyberte si, ako chcete pozerať.',
   tl_sk='Sledovať so slovenským prekladom', tl_en='Sledovať v angličtine, bez prekladu', pomoc='Ak niečo nefunguje, napíšte na', bezjs='Záznam na YouTube: <a href="https://www.youtube.com/watch?v=ZYDAi5Ucniw">so slovenským prekladom</a> · <a href="https://www.youtube.com/watch?v=omZgdbYBJ4c">v angličtine</a>',
   sv_h='Nie ste v&nbsp;tom sami', sv_p='Každé svetielko je jeden človek, ktorý sa prihlásil na večer s&nbsp;Gaborom. Zo Slovenska aj z&nbsp;Česka.', sv_pocet='Prihlásilo sa nás', sv_cak='Svetielka sa načítavajú.', sv_stoj='Zastaviť svetlá', sv_pusti='Pustiť svetlá',
   pr_sk='So slovenským prekladom', pr_en='V angličtine', yt='Ak sa video nespustí, otvorte ho priamo na', vid='Záznam večera', zaznam='Záznam'),
 'cs': dict(cesta='cz/gabor-qa/nazivo', domov='/cz/gabor-qa/', znacka='Kompas Regenerace', stitok='Gabor Maté: Porozumět ADHD',
   cakame='Záznam večera s&nbsp;Gaborem', cakame_p='Záznam se načítá. Pokud se neotevře, podívejte se na něj přímo na YouTube.',
   ideme='Záznam večera s&nbsp;Gaborem', ideme_p='Vyberte si, jak chcete sledovat.',
   tl_sk='Sledovat se slovenským překladem', tl_en='Sledovat v angličtině, bez překladu', pomoc='Pokud něco nefunguje, napište na', bezjs='Záznam na YouTube: <a href="https://www.youtube.com/watch?v=ZYDAi5Ucniw">se slovenským překladem</a> · <a href="https://www.youtube.com/watch?v=omZgdbYBJ4c">v angličtině</a>',
   sv_h='Nejste v&nbsp;tom sami', sv_p='Každé světýlko je jeden člověk, který se přihlásil na večer s&nbsp;Gaborem. Ze Slovenska i&nbsp;z&nbsp;Česka.', sv_pocet='Přihlásilo se nás', sv_cak='Světýlka se načítají.', sv_stoj='Zastavit světla', sv_pusti='Pustit světla',
   pr_sk='Se slovenským překladem', pr_en='V angličtině', yt='Pokud se video nespustí, otevřete ho přímo na', vid='Záznam večera', zaznam='Záznam'),
}

S = '''<!DOCTYPE html>
<html lang="@lang@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@stitok@ · @znacka@</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#183533">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<!-- Vyrobené cez tools/nazivo.py, texty uprav tam. -->
<link rel="stylesheet" href="@css@">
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
    <a class="logo" href="@domov@"><img src="/assets/logo.png?v=2" alt="@znacka@" width="705" height="96"></a>
    <span class="cip">@zaznam@</span>
  </div>
</header>
<main id="obsah">
<section class="tma nazivo">
  <img class="nazivo-plagat" src="/gabor-qa/plagat-nazivo.jpg?v=1" srcset="/gabor-qa/plagat-nazivo-960.jpg?v=1 960w, /gabor-qa/plagat-nazivo.jpg?v=1 1920w" sizes="100vw" width="1920" height="1005" alt="@znacka@: Gabor Maté, 17. 12. 2026, 18:00">
  <div class="zv" id="zv" data-ticho hidden>
    <div class="zv-prepinac" id="prep">
      <button type="button" data-k="@kluc@" aria-pressed="true">@pr_kluc@</button>
      <button type="button" data-k="@iny@" aria-pressed="false">@pr_iny@</button>
    </div>
    <div class="zv-ram"><iframe id="yt" title="@vid@" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
    <p class="zv-yt">@yt@ <a id="yt-link" href="#" target="_blank" rel="noopener">YouTube</a>.</p>
    <p class="zv-uvod">@uvod_video@</p>
  </div>
  <div class="obal obal--uzky" id="uvod">
    <p class="stitok" style="justify-content:center">@stitok@</p>
    <h1 id="h">@cakame@</h1>
    <p class="uvodny" id="p">@cakame_p@</p>
    <div class="volby" id="volby" hidden>
      <a class="tl" id="tl-sk" hidden rel="noopener">@tl_sk@</a>
      <a class="tl" id="tl-en" hidden rel="noopener">@tl_en@</a>
    </div>
    <noscript><p class="pomoc">@bezjs@</p></noscript>
    <p class="pomoc">@pomoc@ <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
  </div>
</section>
@celkovo@
@slabikar@
@dalej@
<section class="sekcia tma svetla" data-tma data-ticho aria-labelledby="n-svetla">
  <div class="obal obal--uzky svetla__text">
    <h2 id="n-svetla">@sv_h@</h2>
    <p class="uvodny">@sv_p@</p>
    <p class="svetla__pocet" aria-live="polite" hidden>@sv_pocet@ <b data-pocet>0</b>.</p>
    <p class="svetla__cakame">@sv_cak@</p>
  </div>
  <div class="svetla__siet" data-zdroj="/gabor-qa/registracie.json" aria-hidden="true"><canvas></canvas></div>
  <div class="obal svetla__pata">
    <span aria-hidden="true">Česko</span>
    <button class="svetla__stop" type="button" aria-pressed="false" data-stoj="@sv_stoj@" data-pusti="@sv_pusti@" hidden>@sv_stoj@</button>
    <span aria-hidden="true">Slovensko</span>
  </div>
</section>
</main>
<script src="@js@"></script>
<script>
(function(){
  var GH = 'https://raw.githubusercontent.com/kompasregeneracie-create/kompas-web/main/gabor-qa/nazivo/link.json';
  var LOK = '/gabor-qa/nazivo/link.json';
  var hotovo = false;
  function ok(y){ return /^https:\\/\\/((www\\.|m\\.)?youtube\\.com|youtu\\.be)\\//.test(y||'') ? y : ''; }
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
      var moj = document.getElementById('tl-@kluc@'), iny = document.getElementById('tl-@iny@');
      moj.className = 'tl tl--hlavne'; iny.className = 'tl tl--druhe';
      moj.parentNode.insertBefore(moj, moj.parentNode.firstElementChild);
      document.getElementById('volby').hidden = false;
      document.getElementById('h').textContent = @ideme_js@;
      document.getElementById('p').innerHTML = @ideme_p_js@;
      document.querySelector('.nazivo .stitok').textContent = @stitok0_js@;
      if(n == 2) hotovo = true;
    });
  }
  var linky = {}, hra = '';
  function id(y){ var m = /(?:[?&]v=|youtu\\.be\\/|\\/live\\/|\\/embed\\/)([\\w-]{11})/.exec(y||''); return m ? m[1] : ''; }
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
    var ma = linky['@kluc@'] ? '@kluc@' : (linky['@iny@'] ? '@iny@' : '');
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
      var text = SD.blizky + '\\n\\n„' + SD.roz[k] + '“\\n\\n' + SD.url + ' ' + odk;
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
'''
import json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slabikar
DAL = {
 'sk': dict(jan='V&nbsp;januári pripravujeme spoločné pozeranie záznamu a&nbsp;Kruhy. Pozvánku vám pošleme e-mailom.',
  jh='Porozprávajme sa o&nbsp;tom spolu', jp='V&nbsp;januári pripravujeme spoločné pozeranie záznamu a&nbsp;Kruhy, malé skupiny, v&nbsp;ktorých si ľudia s&nbsp;podobnou skúsenosťou navzájom vypočujú, čo v&nbsp;nich Gaborove slová otvorili. Termín vám pošleme e-mailom.',
  jm='Meno', je='E-mail', jt='Chcem pozvánku do Kruhov', jok='Ďakujeme. Termín Kruhov vám pošleme e-mailom.', jch='Nepodarilo sa to odoslať. Skúste to prosím o&nbsp;chvíľu znova.', jem='Skontrolujte prosím e-mailovú adresu.',
  jg='E-mail použijeme len na pozvánku do Kruhov a&nbsp;správy k&nbsp;nim. Viac v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany súkromia</a>.',
  kr='Ak je vám ťažko',
  krl='<li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, aj chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li><li>Česko: Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a> (nonstop)</li><li>V&nbsp;ohrození života volajte <a href="tel:112">112</a>.</li>',
  ph='Podporte túto prácu', pp='Večer bol zadarmo a&nbsp;záznam aj šlabikár ostávajú zadarmo pre všetkých. Ak vám niečo dali a&nbsp;môžete, podporte nás darom. Pomôžete Kompasu Regenerácie v&nbsp;ďalšej práci.',
  ina='Iná suma', pd='Platby bezpečne spracúva Stripe. Dary prijíma občianske združenie Kruh Zeme, ktoré stojí za Kompasom Regenerácie.'),
 'cs': dict(jan='V&nbsp;lednu připravujeme společné sledování záznamu a&nbsp;Kruhy. Pozvánku vám pošleme e-mailem.',
  jh='Promluvme si o&nbsp;tom spolu', jp='V&nbsp;lednu připravujeme společné sledování záznamu a&nbsp;Kruhy, malé skupiny, ve kterých si lidé s&nbsp;podobnou zkušeností navzájem vyslechnou, co v&nbsp;nich Gaborova slova otevřela. Termín vám pošleme e-mailem.',
  jm='Jméno', je='E-mail', jt='Chci pozvánku do Kruhů', jok='Děkujeme. Termín Kruhů vám pošleme e-mailem.', jch='Nepodařilo se to odeslat. Zkuste to prosím za chvíli znovu.', jem='Zkontrolujte prosím e-mailovou adresu.',
  jg='E-mail použijeme jen na pozvánku do Kruhů a&nbsp;zprávy k&nbsp;nim. Víc v&nbsp;<a href="/ochrana-sukromia/">zásadách ochrany soukromí</a>.',
  kr='Když je vám těžko',
  krl='<li>Česko: Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a> (nonstop)</li><li>Slovensko: Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> (nonstop), Krízová linka pomoci IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a> (nonstop, i chat na <a href="https://ipcko.sk">ipcko.sk</a>)</li><li>V&nbsp;ohrožení života volejte <a href="tel:112">112</a>.</li>',
  ph='Podpořte tuto práci', pp='Večer byl zdarma a&nbsp;záznam i&nbsp;slabikář zůstávají zdarma pro všechny. Pokud vám něco daly a&nbsp;můžete, podpořte nás darem. Pomůžete Kompasu Regenerace v&nbsp;další práci.',
  ina='Jiná částka', pd='Platby v&nbsp;eurech bezpečně zpracovává Stripe. Dary přijímá slovenské občanské sdružení Kruh Zeme, které stojí za Kompasem Regenerace.'),
}
def dalej(lang):
    d = DAL[lang]
    return f'''<section class="sekcia dalej" aria-label="{d['ph']}">
  <div class="obal obal--uzky">
    <div class="karta karta--salvia januar" id="januar" data-rast>
      <h3>{d['jh']}</h3>
      <p>{d['jp']}</p>
      <form class="januar-form" action="/gabor-qa/kruhy-januar.php" method="post" data-ok="{d['jok']}" data-chyba="{d['jch']}" data-email="{d['jem']}">
        <input type="hidden" name="jazyk" value="{'cs' if lang == 'cs' else 'sk'}">
        <label for="j-meno">{d['jm']}</label><input id="j-meno" name="meno" required maxlength="120" autocomplete="name">
        <label for="j-email">{d['je']}</label><input id="j-email" name="email" type="email" required maxlength="200" autocomplete="email">
        <input class="pasca" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="tl tl--tmave" type="submit">{d['jt']}</button>
        <p class="slab-mala">{d['jg']}</p>
        <p class="januar-sprava" role="status" hidden></p>
      </form>
    </div>
    <div class="karta" data-rast>
      <h3>{d['ph']}</h3>
      <p>{d['pp']}</p>
      <div class="sumy"><a class="tl tl--druhe" href="https://donate.stripe.com/4gMdRa9Qt4dH59dcIT6kg05">20 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/6oU3cwgeRaC559d6kv6kg04">10 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/3cIbJ2bYB11v6dh9wH6kg03">5 €</a><a class="tl tl--druhe" href="https://donate.stripe.com/14AeVe2o1h0tbxB5gr6kg02">{d['ina']}</a></div>
      <p class="drobne">{d['pd']}</p>
    </div>
    <div class="karta karta--broskyna" data-rast>
      <h3>{d['kr']}</h3>
      <ul class="krizove-linky">{d['krl']}</ul>
    </div>
  </div>
</section>'''
V = {
 ('sk','sk'): dict(verzia='So slovenským prekladom', druha='Chcem radšej sledovať v angličtine, bez prekladu'),
 ('sk','en'): dict(verzia='V angličtine, bez prekladu', druha='Chcem radšej sledovať so slovenským prekladom'),
 ('cs','sk'): dict(verzia='Se slovenským překladem', druha='Chci raději sledovat v angličtině, bez překladu'),
 ('cs','en'): dict(verzia='V angličtině, bez překladu', druha='Chci raději sledovat se slovenským překladem'),
}
VZOR = S
for (lang, kluc), var in V.items():
    t = dict(T[lang], **var)
    zaklad = t['cesta']
    t['cesta'] = zaklad + ('/en' if kluc == 'en' else '')
    t['druha_url'] = '/' + zaklad + ('/' if kluc == 'en' else '/en/')
    t['kluc'] = kluc
    t['iny'] = 'sk' if kluc == 'en' else 'en'
    t['pr_kluc'] = t['pr_' + kluc]; t['pr_iny'] = t['pr_' + t['iny']]
    t['stitok0_js'] = json.dumps(t['stitok'], ensure_ascii=False)
    s = VZOR
    d = dict(t, lang=lang, css=css, js=js, slabikar=slabikar.html(lang), celkovo=slabikar.celkovo(lang), dalej=dalej(lang), uvod_video=slabikar.T[lang]['uvod_video'], ideme_js=json.dumps(t['ideme'], ensure_ascii=False), ideme_p_js=json.dumps(t['ideme_p'], ensure_ascii=False))
    for k, v in d.items(): s = s.replace('@'+k+'@', v)
    # obsah leží v gabor-qa/zaznam/<id>.php a ukáže ho len brána (gabor-qa/brana.php); priamo cez adresu dá 403
    idz = ('cs' if lang == 'cs' else 'sk') + ('-en' if kluc == 'en' else '')
    os.makedirs(f"{K}/gabor-qa/zaznam", exist_ok=True)
    open(f"{K}/gabor-qa/zaznam/{idz}.php", 'w', encoding='utf-8').write(
        "<?php if (!defined('BRANA_OK')) { http_response_code(403); exit; } ?>\n" + s)
    # staré súbory (pred 21. 12. 2026) ostali na hostingu verejné: nahratie ZIP-u ich prepíše prázdnym zástupcom
    open(f"{K}/gabor-qa/zaznam/{idz}.html", 'w', encoding='utf-8').write('')
    os.makedirs(f"{K}/{t['cesta']}", exist_ok=True)
    open(f"{K}/{t['cesta']}/index.html", 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex">'
        '<noscript><meta http-equiv="refresh" content="0;url=index.php"></noscript><title>Záznam</title>'
        '<script>location.replace("index.php" + location.search + location.hash)</script></head>'
        '<body><a href="index.php">Pokračovať na záznam</a></body></html>\n')
    hlbka = t['cesta'].count('/') + 1
    open(f"{K}/{t['cesta']}/index.php", 'w', encoding='utf-8').write(
        "<?php\n// Vyrobené cez tools/nazivo.py. Stránku ukáže brána len registrovaným.\nrequire '" + '/'.join(['..'] * hlbka) + "/gabor-qa/brana.php';\n"
        "brana('" + ('cs' if lang == 'cs' else 'sk') + "', '" + idz + "');\n")
    print(t['cesta'], '→ zaznam/' + idz + '.php')
p = f'{K}/gabor-qa/nazivo/link.json'
if not os.path.exists(p): open(p, 'w').write('{"sk": "", "en": ""}\n')
