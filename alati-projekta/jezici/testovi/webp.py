from PIL import Image;import glob,os
n=0
for f in glob.glob('/tmp/w/sl/*/*.png'):
  o='/home/user/Milan-i-Arci.github.io/img/'+f[10:-3]+'webp';os.makedirs(os.path.dirname(o),exist_ok=True)
  i=Image.open(f).convert('RGB');w,h=(450,974) if i.width<500 else (600,1298);i=i.crop((0,0,w,min(h,i.height)));i=i if i.size==(w,h) else i.resize((w,h),Image.LANCZOS)
  i.save(o,quality=80,method=6);n+=os.path.getsize(o)
print(n//1024,'KB')
