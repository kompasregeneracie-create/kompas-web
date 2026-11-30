"""Zostaví jednosúborovú verziu úvodnej stránky pre artefakt na claude.ai.

Vychádza z hotového webu (index.html + assets), štýly a skript vloží priamo do stránky
a navyše pridá scénu „les v reze“ (stromy a ľudia prepojení podhubím), ktorá je zatiaľ len v artefakte.
Odkazy na češtinu, angličtinu a podstránku Gabora vedú na skúšobný web na GitHube.

Spustenie: python3 tools/artefakt.py  →  vytvorí ../kompas-artefakt.html
"""
import os, re
KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKUSOBNY = 'https://kompasregeneracie-create.github.io/kompas-web/'
VYSTUP = os.path.join(os.path.dirname(KOREN), 'kompas-artefakt.html')

def citaj(*cesta): return open(os.path.join(KOREN, *cesta), encoding='utf-8').read()
def nahrad(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:80]); return s.replace(a, b)

s = citaj('index.html')
css, js = citaj('assets', 'kompas.css'), citaj('assets', 'kompas.js')
# písma vložiť priamo do štýlov, artefakt je jeden súbor
import base64
def pismo(m):
    data = open(os.path.join(KOREN, 'assets', 'fonts', m.group(1)), 'rb').read()
    return 'url("data:font/woff2;base64,' + base64.b64encode(data).decode() + '")'
css = re.sub(r'url\("fonts/([^"]+\.woff2)"\)', pismo, css)
s = re.sub(r'<link rel="preload" href="assets/fonts/[^"]+"[^>]*>\n', '', s)
s = re.sub(r'<link rel="stylesheet" href="assets/kompas\.css[^"]*">', lambda m: '<style>\n' + css + '\n</style>', s)
s = re.sub(r'<script src="assets/kompas\.js[^"]*"></script>', lambda m: '<script>\n' + js + '\n</script>', s)

LES = '''
<!-- KOMPONENT: LES V REZE · len v artefakte, na ostrom webe zatiaľ nie je -->
<div class="les" data-les data-ticho>
  <div class="les__scena no-js-skry" role="img" aria-label="Stromy a ľudia stoja vedľa seba. Pod zemou ich korene prepája podhubie a po jeho vláknach putujú svetielka."><canvas></canvas></div>
  <div class="les__popis">
    <p class="stitok">Podhubie</p>
    <p>Pod lesom vedie podhubie a prepája stromy medzi sebou. <strong>Aj ľudia sú si často bližšie, než sa zdá.</strong></p>
  </div>
</div>
'''
# scéna hneď za úvodnou sekciou (prvý </section> v <main>)
i = s.index('</section>', s.index('<main')) + len('</section>')
s = s[:i] + '\n' + LES + s[i:]

# odkazy, ktoré v jednom súbore nefungujú, smerujú na skúšobný web
s = s.replace('href="cz/"', 'href="' + SKUSOBNY + 'cz/"').replace('href="en/"', 'href="' + SKUSOBNY + 'en/"')
s = s.replace('href="gabor-qa/"', 'href="' + SKUSOBNY + 'gabor-qa/"')
s = s.replace('href="./"', 'href="#"')
assert 'assets/kompas' not in re.sub(r'<!--.*?-->', '', s, flags=re.S)
open(VYSTUP, 'w', encoding='utf-8').write(s)
print('hotovo:', VYSTUP, len(s)//1024, 'kB')
