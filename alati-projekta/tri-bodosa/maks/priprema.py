# Priprema fotografija: ista boja senki na svima, isecanje, mape dubine.
import numpy as np,base64,json
from PIL import Image,ImageFilter
F='/home/user/foto/v/';O='sajt/assets/img/'
def boje(a,plavo=0,svetlo=1.0,zelene=.5,toplo=0,zas=1):
    x=np.asarray(a.convert('RGB'),dtype=np.float32)/255
    if plavo: # plavi tanjir i zid prelaze u tamnozeleno
        r,g,b=x[...,0],x[...,1],x[...,2];m=np.clip((b-np.maximum(r,g*.92))*9,0,1)*plavo
        x=np.stack([r*(1-.08*m),g+(b-g)*.62*m,b-(b-g)*.78*m],-1)
    x=x**(1/svetlo)
    l=x@np.array([.3,.6,.1],dtype=np.float32);
    if toplo:x=x*np.array([1+toplo,1,1-toplo])
    if zas!=1:x=l[...,None]+(x-l[...,None])*zas
    k=np.clip(1-l/.30,0,1)[...,None]**1.6
    x=x*(1-k*zelene*.55)+k*zelene*.55*l[...,None]*np.array([.55,1.0,.80])+k*np.array([.012,.036,.027])
    return Image.fromarray((np.clip(x,0,1)*255+.5).astype('uint8'))
S={'biftek':('1639563',dict(plavo=1,svetlo=1.22,zelene=.8,toplo=.085,zas=1.12)),
   'corba':('39927805',dict(svetlo=1.12,zelene=.4,zas=1.05)),
   'biftek-blizu':('1639561',dict(plavo=1,svetlo=1.12,zelene=.8,toplo=.085,zas=1.12)),
   'krempita':('11922700',dict(svetlo=1.12,zelene=.8,toplo=.02,zas=1.04)),
   'perkelt':('31372370',dict(svetlo=1.04,zelene=.3))}
for n,(i,p) in S.items():
    a=Image.open(F+i+'.jpg').convert('RGB');d=Image.open(F+i+'-d.png')
    a=a.resize((2000,round(2000*a.height/a.width)) if a.width>a.height else (1500,2250),Image.LANCZOS)
    a=boje(a,**p);a.save(O+n+'.webp',quality=80,method=6)
    a.resize((round(a.width*.62),round(a.height*.62)),Image.LANCZOS).save(O+n+'-m.webp',quality=76,method=6)
    if n!='perkelt': d.resize((d.width*3//4,d.height*3//4),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1)).save(O+n+'-dubina.webp',quality=88,method=6)
b={n+s:'data:image/webp;base64,'+base64.b64encode(open(O+n+s+'.webp','rb').read()).decode() for n in S if n not in('perkelt','biftek') for s in('','-dubina')}
for n in('sala','sala-dubina','sala-maska'):b[n]='data:image/webp;base64,'+base64.b64encode(open(O+n+'.webp','rb').read()).decode()
open('sajt/assets/js/slike-lokalno.js','w').write('/* Iste fotografije za otvaranje dvoklikom (file://). Na internetu se ovaj fajl ne učitava. */\nwindow.SLIKE_LOKALNO='+json.dumps(b)+';')
