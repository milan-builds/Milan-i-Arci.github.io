import sys;from PIL import Image
f=sys.argv[3:];n=int(sys.argv[2]);s=None
for i,x in enumerate(f):
    m=Image.open('kadrovi/'+x+'.webp').convert('RGBA');bg=Image.new('RGBA',m.size,(60,60,120,255));bg.alpha_composite(m);w=1600//n;h=round(w*m.height/m.width)
    if not s:s=Image.new('RGB',(1600,h*((len(f)+n-1)//n)))
    s.paste(bg.convert('RGB').resize((w,h),1),(i%n*w,i//n*h))
s.save(sys.argv[1],quality=88)
