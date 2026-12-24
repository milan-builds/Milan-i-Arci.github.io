# Fotografije uz jela: 640x800 za prikaz pored menija, 176x176 za sličicu
import sys
from PIL import Image,ImageFilter
import re
src=open('../priprema.py').read();exec(src[:src.index("S={'biftek'")])
K='/tmp/w/k/';P='/home/user/foto/v/';I='../sajt/assets/img/'
# ime: (fajl, središte x,y u udelu, visina isečka u udelu visine, boje)
S={'supa':('k10172749',(.36,.60),.92,dict(svetlo=1.12,zas=1.08)),'corba':('k39927805',(.43,.46),.92,dict(svetlo=1.12,zelene=.4)),'paprika':('k26756796',(.50,.52),.68,dict(svetlo=1.05,zelene=.3)),
'perkelt':('k31372370',(.55,.50),.86,dict(svetlo=1.06,zelene=.3)),'patka':('k7474077',(.50,.50),.82,dict(svetlo=1.06,zelene=.5,toplo=.05)),'punjena':('k15747862',(.47,.50),.96,dict(zelene=.3,toplo=.02)),
'smudj':('k29168408',(.52,.45),.66,dict(svetlo=1.1,zelene=.6)),'biftek':('k1639561',(.60,.53),.98,dict(plavo=1,svetlo=1.18,zelene=.8,toplo=.085,zas=1.12)),'krempita':('k11922700',(.47,.60),.66,dict(svetlo=1.12,zelene=.8,toplo=.02))}
S.update({'pogacice':('k10976467',(.44,.60),.56,dict(svetlo=1.12,toplo=.03)),'daska':('k12281236',(.44,.56),.62,dict(svetlo=1.12)),'sataras':('k7439978',(.38,.24),.40,dict(svetlo=1.08,toplo=.02))})
t=Image.new('RGB',(12*200,250))
for n,(f,c,v,p) in S.items():
    a=Image.open(K+f[1:]+'.jpg').convert('RGB');W,H=a.size;h=v*H;w=h*.8
    if w>W:w=W;h=w/.8
    x=min(max(c[0]*W-w/2,0),W-w);y=min(max(c[1]*H-h/2,0),H-h)
    b=boje(a.crop((int(x),int(y),int(x+w),int(y+h))).resize((640,800),Image.LANCZOS),**p).filter(ImageFilter.UnsharpMask(.8,50,2))
    b.save(I+'jelo-'+n+'.webp',quality=76,method=6);b.crop((40,120,600,680)).resize((176,176),Image.LANCZOS).save(I+'jelo-'+n+'-s.webp',quality=74,method=6)
    t.paste(b.resize((200,250)),(list(S).index(n)*200,0))
t.save('/tmp/w/t2.jpg')
a=Image.open(K+'31372370.jpg').convert('RGB').resize((2600,1733),Image.LANCZOS);a=boje(a,svetlo=1.04,zelene=.3).filter(ImageFilter.UnsharpMask(1,45,2))
a.save(I+'perkelt.webp',quality=74,method=6);a.resize((1300,867),Image.LANCZOS).save(I+'perkelt-m.webp',quality=74,method=6)
b=Image.open(K+'9843184.jpg').convert('RGB').resize((2000,1333),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1,45,2));b.save(I+'basta.webp',quality=72,method=6)
