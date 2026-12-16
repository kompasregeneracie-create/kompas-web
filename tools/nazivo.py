# -*- coding: utf-8 -*-
"""Vyrobí stále stránky živého vysielania (SK + CZ, každá so slovenským prekladom a v angličtine),
ktoré presmerujú na YouTube.

YouTube linky sa menia v gabor-qa/nazivo/link.json ("sk" = so slovenským prekladom, "en" = anglický originál). Stránka ho číta z GitHubu
(stačí git push, prejaví sa do ~5 minút) a ak GitHub neodpovie, zo súboru na hostingu.
"""
import os, re
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = re.search(r'/assets/kompas\.css\?v=\w+', open(f'{K}/gabor-qa/vitajte/index.html', encoding='utf-8').read()).group(0)

T = {
 'sk': dict(cesta='gabor-qa/nazivo', domov='/gabor-qa/', znacka='Kompas Regenerácie', stitok='Gabor Maté: Porozumieť ADHD',
   cakame='Tu sa otvorí živé vysielanie.', cakame_p='Začíname vo štvrtok 17. decembra o&nbsp;18:00. Stránku si môžete nechať otvorenú, vysielanie sa na nej objaví samo.',
   ideme='Otvárame vysielanie.', ideme_p='Začíname vo štvrtok 17. decembra o&nbsp;18:00. Ak sa YouTube neotvorí sám, ťuknite na tlačidlo.',
   tl='Otvoriť vysielanie', pomoc='Ak niečo nefunguje, napíšte na', bezjs='Odkaz na vysielanie vám pošleme e-mailom.'),
 'cs': dict(cesta='cz/gabor-qa/nazivo', domov='/cz/gabor-qa/', znacka='Kompas Regenerace', stitok='Gabor Maté: Porozumět ADHD',
   cakame='Tady se otevře živé vysílání.', cakame_p='Začínáme ve čtvrtek 17. prosince v&nbsp;18:00. Stránku si můžete nechat otevřenou, vysílání se na ní objeví samo.',
   ideme='Otevíráme vysílání.', ideme_p='Začínáme ve čtvrtek 17. prosince v&nbsp;18:00. Pokud se YouTube neotevře sám, klepněte na tlačítko.',
   tl='Otevřít vysílání', pomoc='Pokud něco nefunguje, napište na', bezjs='Odkaz na vysílání vám pošleme e-mailem.'),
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
.nazivo{padding:0 0 clamp(48px,8vw,88px);text-align:center}
.nazivo-plagat{display:block;width:100%;height:auto;max-height:calc(100svh - 64px);object-fit:contain;background:#183533;margin:0 0 clamp(28px,5vw,48px)}
.nazivo .stitok{display:flex;justify-content:center;max-width:none;margin-left:auto;margin-right:auto}
.nazivo h1{font-size:clamp(2.2rem,6vw,3.6rem);margin:0 auto 16px;max-width:15ch}
.nazivo .uvodny{color:rgba(255,251,246,.86);max-width:36ch;margin:0 auto}
.nazivo .tl{margin-top:30px}
.nazivo .pomoc{margin:44px auto 0;font-size:.88rem;color:rgba(255,251,246,.7);max-width:36ch}
.nazivo .pomoc a{color:inherit}
[hidden]{display:none!important}
</style>
</head>
<body class="stranka-podujatia">
<header class="hlavicka hlavicka--jednoducha">
  <div class="obal">
    <a class="logo" href="@domov@"><img src="/assets/logo.png?v=2" alt="@znacka@" width="705" height="96"></a>
    <span class="cip">17. 12. · 18:00</span>
  </div>
</header>
<main id="obsah">
<section class="tma nazivo">
  <img class="nazivo-plagat" src="/gabor-qa/plagat-nazivo.jpg?v=1" srcset="/gabor-qa/plagat-nazivo-960.jpg?v=1 960w, /gabor-qa/plagat-nazivo.jpg?v=1 1920w" sizes="100vw" width="1920" height="1005" alt="@znacka@: Gabor Maté, 17. 12. 2026, 18:00">
  <div class="obal obal--uzky">
    <p class="stitok" style="justify-content:center">@stitok@</p>
    <h1 id="h">@cakame@</h1>
    <p class="uvodny" id="p">@cakame_p@</p>
    <a class="tl tl--hlavne" id="tl" hidden rel="noopener">@tl@</a>
    <p class="pomoc"><a href="@druha_url@">@druha@</a></p>
    <noscript><p class="pomoc">@bezjs@</p></noscript>
    <p class="pomoc">@pomoc@ <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
  </div>
</section>
</main>
<script>
(function(){
  var GH = 'https://raw.githubusercontent.com/kompasregeneracie-create/kompas-web/main/gabor-qa/nazivo/link.json';
  var LOK = '/gabor-qa/nazivo/link.json';
  var hotovo = false;
  function citaj(u){
    var c = window.AbortController ? new AbortController() : null;
    if(c) setTimeout(function(){ c.abort(); }, 4000);
    return fetch(u + '?t=' + Date.now(), {cache:'no-store', signal: c && c.signal})
      .then(function(r){ return r.ok ? r.json() : null; })
      .then(function(d){ var y = d && d['@kluc@']; return /^https:\\/\\/((www\\.|m\\.)?youtube\\.com|youtu\\.be)\\//.test(y||'') ? y : ''; })
      .catch(function(){ return ''; });
  }
  function skus(){
    if(hotovo || document.hidden) return;
    Promise.all([citaj(GH), citaj(LOK)]).then(function(v){
      var y = v[0] || v[1];
      if(!y || hotovo) return;
      hotovo = true;
      document.getElementById('h').textContent = @ideme_js@;
      document.getElementById('p').innerHTML = @ideme_p_js@;
      var a = document.getElementById('tl'); a.href = y; a.hidden = false;
      setTimeout(function(){ location.href = y; }, 1800);
    });
  }
  skus();
  setInterval(skus, 30000);
  document.addEventListener('visibilitychange', skus);
})();
</script>
</body>
</html>
'''
import json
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
    t['stitok'] = t['stitok'] + ' · ' + t['verzia']
    s = VZOR
    d = dict(t, lang=lang, css=css, ideme_js=json.dumps(t['ideme'], ensure_ascii=False), ideme_p_js=json.dumps(t['ideme_p'], ensure_ascii=False))
    for k, v in d.items(): s = s.replace('@'+k+'@', v)
    os.makedirs(f"{K}/{t['cesta']}", exist_ok=True)
    open(f"{K}/{t['cesta']}/index.html", 'w', encoding='utf-8').write(s)
    print(t['cesta'])
p = f'{K}/gabor-qa/nazivo/link.json'
if not os.path.exists(p): open(p, 'w').write('{"sk": "", "en": ""}\n')
