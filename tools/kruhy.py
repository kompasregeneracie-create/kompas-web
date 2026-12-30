# -*- coding: utf-8 -*-
"""Vyrobí kruhy/index.html: samostatné prihlasovanie do Kruhov (nie je viazané na ADHD).
   NÁVRH: kým je UKAZKA = True, stránka sa neindexuje. Spustiť: python3 tools/kruhy.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clanky as C
UKAZKA = False
p = '../'
pas = '<p class="ukazka-pas"><span class="doplnit">Návrh na schválenie · nie je zverejnené</span></p>' if UKAZKA else ''
obsah = f'''<style>#obsah h1,#obsah h2{{margin-bottom:.5em}}#obsah li+li{{margin-top:.45em}}</style>
<section class="clanky-uvod" data-ticho><div class="obal obal--uzky">
  {pas}
  <p class="stitok">Kruhy</p>
  <h1>Sadnite si s nami do kruhu</h1>
  <p class="uvodny">Kruh je malá online skupina, v ktorej sa ľudia navzájom počúvajú. Bez hodnotenia a bez rád. Môžete hovoriť, alebo len počúvať.</p>
  <p><a class="tl tl--hlavne" href="#pozvanka">Chcem pozvánku</a></p>
</div></section>
<section class="sekcia" aria-labelledby="n-prekoho"><div class="obal obal--uzky">
  <h2 id="n-prekoho">Pre koho sú</h2>
  <p>Pre každého, komu chýba miesto, kde sa dá naozaj porozprávať. Nemusíte mať diagnózu ani veľký problém. Stačí chuť povedať, ako sa máte, a vypočuť si to od druhých.</p>
  <p>Kruhy robíme už dlhšie. Naposledy v decembri, po online večere s Gaborom Maté, si do nich chcelo sadnúť vyše 900 ľudí. Preto chceme pokračovať.</p>
</div></section>
<section class="sekcia" aria-labelledby="n-ako"><div class="obal obal--uzky">
  <h2 id="n-ako">Ako to v kruhu chodí</h2>
  <ul>
    <li>V kruhu je asi 8 až 12 ľudí a jeden človek, ktorý ho vedie.</li>
    <li>Stretávame sa online. Kamera je dobrovoľná.</li>
    <li>Každý hovorí za seba, z vlastnej skúsenosti. Keď niekto hovorí, ostatní počúvajú.</li>
    <li>Čo zaznie v kruhu, zostáva v kruhu. Výnimkou je ohrozenie života alebo bezpečia.</li>
    <li>Kruh sa nenahráva a kedykoľvek môžete odísť.</li>
  </ul>
  <p>Kruh nie je terapia, diagnostika ani náhrada odbornej pomoci. Decembrové Kruhy viedli ľudia, ktorí prešli výcvikom Compassionate Inquiry, po slovensky súcitné skúmanie.</p>
</div></section>
<section class="sekcia tma pridat" id="pozvanka" data-tma aria-labelledby="n-pozvanka"><div class="obal obal--uzky">
  <p class="stitok">Pozvánka</p>
  <h2 id="n-pozvanka">Ozveme sa, keď bude termín</h2>
  <p>Najbližšie Kruhy práve pripravujeme. Nechajte nám e-mail a pošleme vám pozvánku s dátumom a so všetkým, čo potrebujete vedieť. K ničomu vás to nezaväzuje.</p>
  <form class="formular prihlaska" id="prihlaska" action="prihlaska.php" method="post"
    data-ok="Ďakujeme. Keď bude termín Kruhu, pošleme vám pozvánku e-mailom."
    data-chyba="Nepodarilo sa to odoslať. Skúste to prosím o chvíľu znova alebo napíšte na michal@kompasregeneracie.sk."
    data-email="Skontrolujte prosím e-mailovú adresu." data-caka="Odosielam…">
    <div class="pasca" aria-hidden="true"><label>Web <input name="web" type="text" tabindex="-1" autocomplete="off"></label></div>
    <label for="k-meno">Meno</label>
    <input id="k-meno" name="meno" type="text" autocomplete="name" required maxlength="120">
    <label for="k-mail">E-mail</label>
    <input id="k-mail" name="email" type="email" autocomplete="email" required maxlength="200">
    <p class="gdpr">E-mail použijeme len na pozvánku do Kruhov a správy k nim. Viac v <a href="{C.WEB}ochrana-sukromia/">zásadách ochrany osobných údajov</a>.</p>
    <button class="tl tl--hlavne" type="submit">Chcem pozvánku do Kruhu</button>
    <p class="formular__sprava" role="status" aria-live="polite"></p>
  </form>
</div></section>
<section class="sekcia" aria-labelledby="n-tazko"><div class="obal obal--uzky">
  <h2 id="n-tazko">Ak je vám ťažko už teraz</h2>
  <p>Nečakajte na Kruh. Na Slovensku je nonstop Linka dôvery Nezábudka <a href="tel:0800800566">0800&nbsp;800&nbsp;566</a> a IPčko <a href="tel:0800500333">0800&nbsp;500&nbsp;333</a>. V Česku Linka první psychické pomoci <a href="tel:116123">116&nbsp;123</a>. V ohrození života volajte <a href="tel:112">112</a>.</p>
  <p>Zaujíma vás téma ADHD, u seba alebo vo vašej rodine? <a href="{p}gabor-qa/">Záznam večera s Gaborom Maté</a> je zadarmo.</p>
</div></section>
<script>
(function(){{var f=document.getElementById('prihlaska'),s=f.querySelector('.formular__sprava'),b=f.querySelector('button');
f.addEventListener('submit',function(e){{e.preventDefault();b.disabled=true;s.textContent=f.dataset.caka;
fetch(f.action,{{method:'POST',body:new FormData(f),headers:{{Accept:'application/json'}}}}).then(function(r){{return r.json()}}).then(function(d){{
if(d.ok){{s.textContent=f.dataset.ok;f.querySelectorAll('label,input,button,.gdpr').forEach(function(x){{x.hidden=true}});if(window.umami)umami.track('kruhy-pozvanka')}}
else{{s.textContent=d.kod==='email'?f.dataset.email:f.dataset.chyba;b.disabled=false}}}}).catch(function(){{s.textContent=f.dataset.chyba;b.disabled=false}})}})}})();
</script>'''
html = C.kostra(p, 'Kruhy', 'Malá online skupina, v ktorej sa ľudia navzájom počúvajú, bez hodnotenia a bez rád. Nechajte si poslať pozvánku.', 'kruhy/',
                'clanky/obrazky/ako-sa-zorientovat-v-2027-og.jpg', obsah, '<meta property="og:type" content="website">', robots=UKAZKA)
html = html.replace(' aria-current="page">Články', '>Články')
open(os.path.join(C.KOREN, 'kruhy', 'index.html'), 'w', encoding='utf-8').write(html); print('hotovo: kruhy/')
