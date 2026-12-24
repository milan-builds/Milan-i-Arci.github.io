# Kadrovi u konačnoj veličini fajla
from PIL import Image
import glob,os
from concurrent.futures import ProcessPoolExecutor
O='../sajt/assets/';os.makedirs(O+'film',exist_ok=True)
def j(f):
    n=os.path.basename(f);m='-m' in n or n[0]=='m'
    a=Image.open(f)
    if n.startswith('sala'):a.convert('RGB').save(O+'img/'+n,quality=70 if not m else 68,method=6);return
    if n[:-5] in('corba','biftek','krempita','corba-m','biftek-m','krempita-m'):a.convert('RGB').save(O+'img/'+n,quality=80 if not m else 76,method=6);return
    v=n.lstrip('m')[0];a=a if v=='v' else a.convert('RGB')
    a.save(O+'film/'+n,quality={'v':54,'p':54,'s':36}[v]-(4 if m else 0),alpha_quality=40,method=6)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as x:list(x.map(j,glob.glob('kadrovi/*.webp')))
