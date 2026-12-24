# Alati za održavanje sajta milan-i-arci.github.io

Ova grana je samo ostava za alate. **Nikad je ne spajati u main.**

- `alati-projekta/jezici/`: prevodi i provere. Skripte `gradi*.py`, `ugradi*.py`, `meki.py` i folderi `t`, `t2` su istorija prvog prevođenja (22.12.2026) i **ne pokreću se ponovo**: `ugradi2.py` vraća HTML na stari commit i briše kasnije izmene.
- `alati-projekta/jezici/testovi/`: provere koje se i dalje koriste (server `srv.sh` na portu 8123):
  - `ov.js <strane,zarezom> <širine,zarezom>`: prelivanje i odsečen tekst na 7 jezika
  - `log.js`: pravila izbora jezika između glavne strane i sajtova
  - `sat2.js <sajtovi>`: tekstovi koji zavise od sata („otvoreno sada“)
  - `slicice.js <sajt|sve> <jezici>`, pa `webp.py`: sličice kartica
  - `full.js`: snimak cele strane; `ziv.js`: provera živog sajta i kursa
- `alati-projekta/aeroklub/`: `sastavi.py` (slaže preuzete fajlove po sha256) i `proba.js` (provera sajta kluba). Skripta za zamenu je u main: `alati/aeroklub.py`.
- `alati-projekta/tri-bodosa/`: promptovi i izvor HTML-a za Osnovni (`osnovni/build.py`), Pro (`pro/tekst.py`, `pro/build_pro.py`) i Maks (`maks/`, završno stanje od 24.12.2026. u 18:15; HTML prave `pravi.py` i `privatnost.py`, a originalne fotografije nisu ovde zbog veličine).

Putanje u skriptama su upisane ručno (`/home/user/Milan-i-Arci.github.io`, `/tmp/w`, `/home/user/prevod`, `/home/user/maks`): pre pokretanja ih prilagoditi. Pre izgradnje iz izvora uporediti rezultat sa HTML-om na main: ako se razlikuju, važi main.
