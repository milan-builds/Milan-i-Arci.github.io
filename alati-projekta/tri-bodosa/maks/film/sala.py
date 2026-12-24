# Maske i fotografija sale u velikoj rezoluciji, pa kadrovi po satu (sala.js)
import re
s=open('../prostor.py').read()
s=s.replace("W,H=2000,1333","W,H=2600,1733").replace("Image.open(F+'.jpg')","Image.open('/tmp/w/k/17056998.jpg')").replace("sajt/assets/fonts","../sajt/assets/fonts")
s=s.replace("ImageFilter.GaussianBlur(r)","ImageFilter.GaussianBlur(r*1.3)").replace("MaxFilter(5)","MaxFilter(7)").replace("(3.4 if px/s>560 else 2.0)","(4.2 if px/s>560 else 2.5)")
s=s[:s.index("O='sajt/assets/img/'")]+"""
# doterana maska: ivice lista po boji svetla iza njih, nameštaj ostaje ceo, tabla sa znakom ravnomerna
np.random.seed(1)
bg=x[...,2]/np.maximum(x[...,1],.02);rb=x[...,2]/np.maximum(x[...,0],.02)
mat=np.clip((l-.20)/.20,0,1)*np.clip((bg-.86)/.10,0,1)*np.clip((rb-.88)/.10,0,1)*(yy<612)
zona=((xx>1060)&(yy<575))|((xx>560)&(xx<1085)&(yy<520))
pr=np.maximum(pr,gl(mat*zona,.7))
red_=np.interp(xx[0],[0,90,240,470,520,640,760,800,1085,1086,1316,1330,1392,1402,1565,1592,1640],[584,588,594,590,598,598,590,597,598,598,592,592,592,587,587,606,612])
pr*=np.clip((red_[None,:]-yy)/2.5+.5,0,1)
zel=((x[...,1]>=x[...,0]*.985)&(l>.10)&(yy>560)&(yy<612)&~((xx>1150)&(xx<1316))).astype(np.float32)
pr=np.maximum(pr,gl(np.asarray(Image.fromarray((zel*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)),dtype=np.float32)/255,.8))
ob=gl(((xx>783)&(xx<1085)&(yy>365)&(yy<512)).astype(np.float32),1.5)
pr*=1-e[...,0]*ob;g=g*(1-e[...,0])+.10*e[...,0]
B=np.where(e[...,0]>.5,ZN*.72,B)

from PIL import ImageFilter as Q
Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).filter(Q.UnsharpMask(1,40,2)).save('sala.jpg',quality=95,subsampling=0)
Image.fromarray((np.stack([pr,g,B],-1)*255).astype('uint8')).save('sala-m.png')
Image.open(F+'-d.png').convert('L').filter(Q.GaussianBlur(1)).save('sala-d.png')"""
exec(s)
