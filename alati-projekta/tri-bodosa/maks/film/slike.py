# Velike, obojene fotografije za film i za mirne kadrove (izvor: originali od 6000 tačaka)
import sys;sys.path.insert(0,'..')
from PIL import Image,ImageFilter
import re,os
src=open('../priprema.py').read();exec(src[:src.index("S={'biftek'")])
K='/tmp/w/k/';P='/home/user/foto/v/'
S={'corba':('39927805',dict(svetlo=1.12,zelene=.4,zas=1.05),4000),'biftek':('1639561',dict(plavo=1,svetlo=1.16,zelene=.8,toplo=.085,zas=1.12),4400),'krempita':('11922700',dict(svetlo=1.14,zelene=.8,toplo=.02,zas=1.04),2133)}
for n,(i,p,w) in S.items():
    a=Image.open(K+i+'.jpg').convert('RGB');a=a.resize((w,round(w*a.height/a.width)),Image.LANCZOS) if a.width!=w else a
    a=boje(a,**p).filter(ImageFilter.UnsharpMask(1.6,45,2));a.save(n+'.jpg',quality=94,subsampling=0)
    Image.open(P+i+'-d.png').convert('L').filter(ImageFilter.GaussianBlur(1.4)).save(n+'-d.png');print(n,a.size)
