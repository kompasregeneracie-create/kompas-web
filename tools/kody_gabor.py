# -*- coding: utf-8 -*-
"""
Osobné kódy pre už prihlásených na Gaborov večer (pre odkazy v mailoch M1A a M1B).

  python3 tools/kody_gabor.py export.csv TAJNY_KLUC  > kody-na-import.csv

export.csv  = export kontaktov zo SmartEmailingu (stačí stĺpec s e-mailom; oddeľovač , alebo ;)
TAJNY_KLUC  = ten istý 'tajny_kluc', ktorý je v gabor-qa/se-config.php na hostingu

Výstup: e-mail;kod_webu  → importuj do SmartEmailingu do kontaktného poľa kod_webu.
Kód je zašifrovaný e-mail (AES-256-GCM), rovnaký formát, aký číta gabor-qa/kod.php.
"""
import sys, csv, os, base64, hashlib, re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def kod(email: str, kluc: bytes) -> str:
    iv = os.urandom(12)
    sifra = AESGCM(kluc).encrypt(iv, email.strip().lower().encode(), None)  # šifra + tag (16 B)
    c, tag = sifra[:-16], sifra[-16:]
    return base64.urlsafe_b64encode(iv + tag + c).decode().rstrip('=')

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    kluc = hashlib.sha256(sys.argv[2].strip().encode()).digest()
    text = open(sys.argv[1], encoding='utf-8-sig').read()
    oddelovac = ';' if text.count(';') > text.count(',') else ','
    riadky = list(csv.reader(text.splitlines(), delimiter=oddelovac))
    hlavicka = [h.strip().lower() for h in riadky[0]]
    stlpec = next((i for i, h in enumerate(hlavicka) if h in ('emailaddress', 'email', 'e-mail', 'emailová adresa', 'e-mailová adresa')), None)
    zaciatok = 1
    if stlpec is None:  # bez hlavičky: nájdi stĺpec, kde je e-mail
        stlpec = next((i for i, v in enumerate(riadky[0]) if '@' in v), 0); zaciatok = 0
    w = csv.writer(sys.stdout, delimiter=';', lineterminator='\n')
    w.writerow(['emailaddress', 'kod_webu'])
    videne = set()
    for r in riadky[zaciatok:]:
        if stlpec >= len(r): continue
        e = r[stlpec].strip().lower()
        if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', e) or e in videne: continue
        videne.add(e)
        w.writerow([e, kod(e, kluc)])
    print(f'hotovo: {len(videne)} kontaktov', file=sys.stderr)

if __name__ == '__main__':
    main()
