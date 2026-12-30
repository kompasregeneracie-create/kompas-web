# -*- coding: utf-8 -*-
"""
Zabalí web na nahratie na hosting: kompas-novy-web.zip (index.html, cz, en, gabor-qa, komunita, pod-povrchom, obrazky, assets).

  python3 tools/balik.py            # s písmom Blazeface (len ak je overená webová licencia)
  python3 tools/balik.py fraunces   # bez Blazeface, nadpisy v náhradnom písme Fraunces

Pred balením spusti python3 tools/preklad.py, aby boli preklady aktuálne.
"""
import os, sys, re, zipfile

KOREN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIEL = os.path.join(os.path.dirname(KOREN), 'kompas-novy-web.zip')
FRAUNCES = len(sys.argv) > 1 and sys.argv[1] == 'fraunces'

def css():
    s = open(os.path.join(KOREN, 'assets', 'kompas.css'), encoding='utf-8').read()
    if FRAUNCES:
        s = re.sub(r'@font-face\{font-family:"Blazeface[^}]*\}\n', '', s)
        s = s.replace(':root{--pismo-nadpis:"Blazeface 12","Fraunces",Georgia,serif}\n', '')
        if 'Blazeface' in s.split('*/', 1)[1]:
            sys.exit('V kompas.css ostal Blazeface, uprav balik.py')
    return s

with zipfile.ZipFile(CIEL, 'w', zipfile.ZIP_DEFLATED) as z:
    for priecinok in ('', 'cz', 'en', 'gabor-qa', 'komunita', 'kruhy', 'clanky', 'pod-povrchom', 'saman', 'traumality', 'ochrana-sukromia', 'obrazky', 'assets'):
        koren_p = os.path.join(KOREN, priecinok)
        for kde, podpriecinky, subory in os.walk(koren_p):
            if priecinok == '': podpriecinky[:] = []      # z koreňa len index.html
            podpriecinky.sort()
            podpriecinky[:] = [d for d in podpriecinky if d not in ('nastroje', '__pycache__', 'data')]  # jednorazové nástroje na hosting nejdú
            for meno in sorted(subory):
                plna = os.path.join(kde, meno)
                rel = os.path.relpath(plna, KOREN)
                if priecinok == '' and meno != 'index.html': continue
                if meno in ('se-config.php', 'se-config.example.php', '.DS_Store', 'registracie.json', 'odtlacky.dat'): continue  # kľúč ide na hosting zvlášť
                if meno.startswith('verejne-') or meno == '.gitignore': continue  # živé dáta otázok sa neprepisujú
                if FRAUNCES and os.sep + 'fonts' + os.sep in os.sep + rel: continue
                if rel == os.path.join('assets', 'kompas.css'):
                    z.writestr(rel, css()); continue
                z.write(plna, rel)

print('hotovo:', CIEL, '(písmo Fraunces)' if FRAUNCES else '(písmo Blazeface)')
for n in zipfile.ZipFile(CIEL).namelist(): print('  ', n)
