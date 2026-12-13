# -*- coding: utf-8 -*-
"""Vyrobí ochrana-sukromia/index.html. Text zásad sa mení TU, potom: python3 tools/ochrana.py && python3 tools/preklad.py"""
import os
KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = r'''<h1>Ochrana súkromia a cookies</h1>
<p>Platí od 14. 12. 2026. Týka sa webu kompasregeneracie.sk, našich podujatí, registrácií, vstupeniek, noviniek a vzdelávacích produktov.</p>
<h2>1. Kto spracúva vaše údaje</h2>
<div class="pr-karta"><h3>Kruh Zeme, o. z. (predtým Svet tvorivo)</h3><p>J. Bánika 1990/14, 960 01 Zvolen, IČO 53772270, registrácia MV SR č. VVS/1-900/90-61582.<br>Prevádzkuje web a zodpovedá za podujatia, registrácie, vstupenky na podujatia, newsletter, komunitu a dary.</p></div>
<div class="pr-karta"><h3>Alnilam s.r.o.</h3><p>Majorháza 2, 900 44 Tomášov, IČO 54 290 660, Obchodný register Mestského súdu Bratislava III, vložka č. 158349/B.<br>Zodpovedá za predaj vzdelávacích produktov (napríklad webinárov) a doklady k nim.</p></div>
<p>Kontakt pre obe organizácie vo veciach osobných údajov: <b><a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></b> alebo poštou na uvedené sídla. Zodpovednú osobu (DPO) sme neurčili.</p>
<h2>2. Čo spracúvame, prečo a ako dlho</h2>
<div class="pr-tab"><table><tr><th style="width:30%">Účel a údaje</th><th>Právny základ</th><th style="width:30%">Doba uchovávania</th></tr>
<tr><td><b>Registrácia na online večer</b><br>meno, e-mail, krajina; nepovinne mesto, telefón, záujem o Kruh; údaj, cez ktorého partnera ste prišli</td><td>Dohoda o účasti, čl. 6 ods. 1 písm. b) GDPR. Telefón používame na SMS pripomienku.</td><td>12 mesiacov od podujatia</td></tr>
<tr><td><b>Kruhy zdieľania</b><br>meno, e-mail, potvrdenie alebo uvoľnenie miesta, súhlas s dohodami</td><td>Dohoda o účasti, čl. 6 ods. 1 písm. b)</td><td>12 mesiacov od podujatia</td></tr>
<tr><td><b>Otázka „Ako sa vás téma ADHD týka?“</b><br>odpoveď môže prezrádzať údaj o zdraví</td><td>Váš výslovný súhlas, čl. 9 ods. 2 písm. a). Odpovedať nemusíte.</td><td>Do odvolania súhlasu, najneskôr do 31. 1. 2027</td></tr>
<tr><td><b>Anonymné otázky po potvrdení Kruhu</b><br>odpovede a dátum, bez mena, e-mailu a IP adresy</td><td>Neslúžia na vašu identifikáciu. Do voľného textu nepíšte údaje, podľa ktorých by vás bolo možné spoznať.</td><td>Do 31. 1. 2027</td></tr>
<tr><td><b>Vstupenky na podujatia</b><br>meno, e-mail, údaje o objednávke a platbe</td><td>Zmluva, čl. 6 ods. 1 písm. b); účtovné predpisy, písm. c)</td><td>Účtovné doklady 10 rokov</td></tr>
<tr><td><b>Vzdelávacie produkty (Alnilam)</b><br>meno, e-mail, fakturačné údaje, prístup k obsahu</td><td>Zmluva, písm. b); zákonná povinnosť, písm. c)</td><td>Počas poskytovania produktu; doklady 10 rokov</td></tr>
<tr><td><b>Pozvánky na podobné podujatia</b><br>meno, e-mail</td><td>Oprávnený záujem, písm. f), a § 116 zákona č. 452/2021 Z. z. Odmietnuť môžete pri registrácii aj v každom e-maile.</td><td>Najviac 1 rok po skončení zmluvného vzťahu</td></tr>
<tr><td><b>Záujem o ďalšie premietanie</b><br>meno, e-mail, vybrané mestá</td><td>Vaša žiadosť, písm. b)</td><td>Do oznámenia termínu, najviac 12 mesiacov</td></tr>
<tr><td><b>Newsletter a novinky</b><br>meno, e-mail, údaje o otvorení a kliknutí v e-maile</td><td>Súhlas, písm. a)</td><td>Do odvolania súhlasu</td></tr>
<tr><td><b>Novinky od partnera</b> (Body Mind Unity Academy)<br>meno, e-mail</td><td>Súhlas s odovzdaním, písm. a)</td><td>U nás do odvolania; partner potom postupuje podľa vlastných zásad</td></tr>
<tr><td><b>Dary</b><br>meno, e-mail, údaje o platbe</td><td>Darovacia zmluva, písm. b); zákonná povinnosť, písm. c)</td><td>10 rokov</td></tr>
<tr><td><b>Správy, ktoré nám pošlete</b></td><td>Oprávnený záujem odpovedať, písm. f)</td><td>Najviac 2 roky od poslednej správy</td></tr>
<tr><td><b>Bezpečnosť a návštevnosť</b><br>IP adresa (ochrana formulárov pred zneužitím), štatistiky bez cookies</td><td>Oprávnený záujem, písm. f)</td><td>Záznamy o pokusoch krátkodobo; štatistiky najviac 2 roky</td></tr>
<tr><td><b>Záznam o súhlase</b></td><td>Preukázanie súladu, písm. c) a f)</td><td>4 roky po odvolaní súhlasu</td></tr></table></div>
<p>Údaje potrebné na registráciu alebo nákup sú podmienkou účasti či dodania. Všetky ostatné sú dobrovoľné. Nerobíme automatizované rozhodnutia s právnymi účinkami.</p>
<h2>3. Kto sa k údajom dostane</h2>
<ul><li><b>SmartEmailing</b> (SmartSelling a.s., Brno, IČO 29210372): kontakty a e-maily</li><li><b>Inviton s.r.o.</b> (Bratislava, IČO 47420537): predaj vstupeniek</li><li><b>FAPI Business s.r.o.</b> (ČR): predaj vzdelávacích produktov</li><li><b>Stripe</b> (Stripe Payments Europe, Írsko): platby a dary</li><li><b>Umami Software, Inc.</b>: meranie návštevnosti bez cookies</li><li><b>Meta Platforms Ireland Ltd.</b>: meta pixel, len s vaším súhlasom</li><li><b>Google Ireland Ltd.</b>: e-mail, ukladanie dokumentov, písma na webe (Google dostane IP adresu)</li><li>poskytovateľ webhostingu, správca webu, poskytovateľ online prenosu, účtovník a právny poradca</li><li>organizátori a facilitátori Kruhov, len v rozsahu potrebnom na ich organizáciu, viazaní mlčanlivosťou</li><li>partner, len ak ste na to dali samostatný súhlas</li><li>štátne orgány, ak to ukladá zákon</li></ul>
<p>Niektorí poskytovatelia (Meta, Google, Stripe, Umami) môžu spracúvať údaje aj mimo EÚ, najmä v USA. Prenos sa opiera o rozhodnutie o primeranosti (EU-US Data Privacy Framework) alebo o štandardné zmluvné doložky.</p>
<h2>4. Cookies a podobné technológie</h2>
<div class="pr-tab pr-cookies"><table><tr><th>Názov</th><th>Na čo slúži</th><th>Platnosť</th></tr>
<tr><td>kompas_suhlas, kompas-suhlas</td><td>Pamätá si vašu voľbu v cookie lište (nevyhnutné)</td><td>180 dní</td></tr>
<tr><td>Dočasné úložisko prehliadača (kompas-…)</td><td>Fungovanie registrácie, nastavenie animácií</td><td>Do zatvorenia karty; nastavenie animácií do vymazania</td></tr>
<tr><td>_fbp, _fbc (Meta)</td><td>Meranie, či vás priviedla naša reklama. Len po súhlase.</td><td>Najviac 90 dní</td></tr></table></div>
<p>Súhlas môžete kedykoľvek zmeniť cez „Nastavenia cookies“ v pätičke stránky. Umami nepoužíva cookies.</p>
<h2>5. Vaše práva</h2>
<p>Máte právo na prístup k údajom, ich opravu, vymazanie, obmedzenie spracúvania, prenosnosť a právo namietať, najmä proti priamemu marketingu. Súhlas môžete kedykoľvek odvolať; zákonnosť predchádzajúceho spracúvania tým nie je dotknutá. Stačí napísať na <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a>. Odpovieme do jedného mesiaca.</p>
<p>Sťažnosť môžete podať na Úrad na ochranu osobných údajov SR, Námestie 1. mája 18, 811 06 Bratislava (dataprotection.gov.sk), alebo na dozorný úrad v krajine, kde žijete.</p>
<h2>6. Znenia súhlasov (verzia 1, od 14. 12. 2026)</h2>
<div class="pr-karta"><h3>Novinky pri registrácii na večer</h3><p>„Chcem dostávať aj novinky, ponuky kurzov a programov Kompasu Regenerácie a tipy na podujatia spriatelených organizácií. Súhlas môžem kedykoľvek odvolať.“</p>
<h3>Novinky po registrácii a pri záujme o premietanie</h3><p>„Áno, chcem dostávať novinky Kompasu Regenerácie“, prípadne „…a pozvánky na ďalšie podujatia“.</p>
<h3>Partner</h3><p>„Chcem dostávať novinky od Body Mind Unity Academy. Súhlasím s odovzdaním svojho mena a e-mailu Body Mind Unity Academy na tento účel.“</p>
<h3>Otázka o ADHD</h3><p>„Súhlasím, aby Kruh Zeme, o. z., spracúval moju odpoveď, aj keď prezrádza niečo o zdraví môjho blízkeho alebo o mojom, na prípravu večera a mailov k nemu. Odpoveď zmažeme najneskôr 31. 1. 2027. Súhlas môžem kedykoľvek odvolať.“</p>
<h3>Cookies</h3><p>„Aby sme vedeli, koľko ľudí k nám priviedla reklama na Facebooku a Instagrame, radi by sme použili Meta pixel. Spustí sa len s vaším súhlasom.“</p></div>'''
HLAVA = r'''<!DOCTYPE html>
<html lang="sk" data-mobil-ticho>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ochrana súkromia a cookies · Kompas Regenerácie</title>
<link rel="canonical" href="https://kompasregeneracie.sk/ochrana-sukromia/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Ccircle cx='20' cy='20' r='18.5' fill='%23fffbf6' stroke='%23183533' stroke-width='1.5'/%3E%3Cpath d='M20 5l3.4 11.6L35 20l-11.6 3.4L20 35l-3.4-11.6L5 20l11.6-3.4z' fill='%23183533'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/kompas.css?v=dba73901">
<style>
.pravne{max-width:780px;margin:0 auto;padding:36px 20px 64px;overflow-wrap:break-word}
.pravne h1{font-size:clamp(1.9rem,6vw,2.6rem)} .pravne h2{font-size:clamp(1.3rem,4vw,1.6rem);margin-top:36px} .pravne h3{font-size:1rem;margin:14px 0 4px}
.pravne li{margin-bottom:6px} .pr-logo img{height:34px;width:auto}
.pr-karta{background:#fff;border-radius:16px;padding:6px 18px;margin:12px 0}
.pr-tab table{width:100%;border-collapse:collapse;background:#fff;font-size:.9rem;margin:12px 0}
.pr-tab th,.pr-tab td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid #e4ebe5}
@media(max-width:640px){.pr-tab tr{display:block;padding:8px 0;border-bottom:8px solid var(--krem)}.pr-tab td{display:block;border:0;padding:4px 14px}.pr-tab th{display:none}}
</style>
<script defer src="https://cloud.umami.is/script.js" data-website-id="b1449ffb-ae8c-48b8-b8af-92217741756c" data-domains="kompasregeneracie.sk,www.kompasregeneracie.sk"></script>
</head>
<body>
<main class="pravne">
<p><a class="pr-logo" href="../"><img src="../assets/logo.png?v=2" alt="Kompas Regenerácie" width="705" height="96"></a></p>
'''
PATA = r'''
</main>
  <footer class="paticka">
    <div class="obal">
      <a class="logo" href="../"><img src="../assets/logo.png?v=2" alt="Kompas Regenerácie" width="705" height="96"></a>
      <p class="tagline">Smerom k&nbsp;regeneratívnej budúcnosti a&nbsp;vnútornej rovnováhe.</p>
      <p class="paticka__kontakt"><a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a> · <a href="tel:+421911830903">0911&nbsp;830&nbsp;903</a></p>
    </div>
    <div class="obal paticka__odkazy">
      <nav aria-label="Ďalšie stránky">
        <a href="../">Úvodná stránka</a>
      </nav>
      <nav class="paticka__pravne" aria-label="Právne informácie">
        <a href="https://kompasregeneracie.sk/ochrana-sukromia/">Ochrana súkromia</a>
      </nav>
    </div>
  </footer>
</body>
</html>
'''
os.makedirs(os.path.join(KOREN, 'ochrana-sukromia'), exist_ok=True)
open(os.path.join(KOREN, 'ochrana-sukromia', 'index.html'), 'w', encoding='utf-8').write(HLAVA + TEXT + PATA)
print('hotovo: ochrana-sukromia/index.html')
