"""Sastavi folder sajta Aero kluba iz fajlova koje je read_file sacuvao; uparuje ih po sha256.
python3 -I sastavi.py <spisak.txt: "putanja sha256 (bar 12 znakova)" po redu> <folder sa preuzetim fajlovima> <prazan izlazni folder>"""
import sys,hashlib,pathlib,shutil
sp,src,out=sys.argv[1],pathlib.Path(sys.argv[2]),pathlib.Path(sys.argv[3]).resolve()
if out.exists() and any(out.iterdir()): sys.exit('Izlazni folder nije prazan.')
have=[(hashlib.sha256(p.read_bytes()).hexdigest(),p) for p in src.rglob('*') if p.is_file()]
miss=[];n=0
for l in open(sp,encoding='utf8'):
    if not l.strip(): continue
    path,sha=l.split(); n+=1
    if len(sha)<12: sys.exit('Prekratak sha: '+path)
    m=[p for h,p in have if h.startswith(sha)]
    if not m: miss.append(path); continue
    t=(out/path).resolve()
    if not t.is_relative_to(out): sys.exit('Losa putanja: '+path)
    t.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(m[0],t)
print('fajlova',n,'nedostaje',miss); sys.exit(bool(miss))
