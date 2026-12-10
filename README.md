# Ossa – test latinských názvů kostí

Interaktivní kvíz na latinské názvy kostí podle obrázků k zápočtu (dolní a horní končetina, pánev, hrudník, lebka).

Režimy: Atlas (učení), Vyber název, Najdi na obrázku, Napiš latinsky, Bleskovka 60 s. Body, série, známka 1–5, procvičení chyb.

Druhý test **Lingua** (`latina.html`) procvičuje lékařskou latinu podle zápočtového testu: kartičky, kvíz, psaní latinsky a zkoušku nanečisto.

Stačí otevřít `index.html` nebo `latina.html` v prohlížeči – vše (obrázky i skripty) je v jednom souboru.

## Úpravy
Data (názvy, souřadnice bodů, zajímavosti) jsou v `src/build.py`, vzhled a logika v `src/template.html`.
Po úpravě spusť z kořene repozitáře `python3 src/build.py` – vygeneruje nové `index.html` a `latina.html`. Otázky z latiny jsou přímo v `src/latina.html`.
