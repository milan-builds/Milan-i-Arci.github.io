import random,math
# prostorna kolonizacija: krošnja raste ka tačkama unutar kupole
def tree(cx,base,cy,rx,ry,seed,n=800,step=8):
  R=random.Random(seed);A=[]
  while len(A)<n:
    a=R.random()*2*math.pi;r=math.sqrt(R.random());x=cx+rx*r*math.cos(a);y=cy+ry*r*math.sin(a)
    if y>cy+ry*.62: continue
    # tri režnja, da silueta bude živa
    if math.hypot((x-cx)/rx,(y-cy)/ry)>.86+.14*math.sin(5*math.atan2(y-cy,x-cx)+seed): continue
    A.append((x,y))
  N=[(cx+math.sin(seed)*4,base)];P=[-1]
  y=base
  while y>cy+ry*.55: y-=step;N.append((cx+math.sin((base-y)/60+seed)*4,y));P.append(len(N)-2)
  for _ in range(260):
    pull={}
    for a in A:
      i=min(range(len(N)),key=lambda i:(N[i][0]-a[0])**2+(N[i][1]-a[1])**2)
      d=math.dist(N[i],a);
      if d<rx*.9: pull.setdefault(i,[]).append(((a[0]-N[i][0])/(d+1e-6),(a[1]-N[i][1])/(d+1e-6)))
    if not pull: break
    new=[]
    for i,v in pull.items():
      vx=sum(p[0] for p in v)+R.uniform(-.25,.25);vy=sum(p[1] for p in v)+R.uniform(-.25,.25);m=math.hypot(vx,vy) or 1
      q=(N[i][0]+vx/m*step,N[i][1]+vy/m*step)
      if min((q[0]-b[0])**2+(q[1]-b[1])**2 for b in N)>9: new.append((q,i))
    if not new: break
    for q,i in new: N.append(q);P.append(i)
    A=[a for a in A if min((a[0]-b[0])**2+(a[1]-b[1])**2 for b in N)>(step*1.25)**2]
  C=[[] for _ in N]
  for i,p in enumerate(P):
    if p>=0: C[p].append(i)
  W=[0]*len(N)
  for i in range(len(N)-1,-1,-1): W[i]=1 if not C[i] else sum(W[c] for c in C[i])
  lv={0:'',1:'',2:''};tips=[]
  def f(p): return f'{p[0]:.1f} {p[1]:.1f}'
  st=[(0,None)]
  # lanci
  def chain(i,parent):
    pts=[N[parent]] if parent is not None else [];pts.append(N[i]);w=W[i]
    while C[i]:
      c=max(C[i],key=lambda c:W[c])
      for o in C[i]:
        if o!=c: st.append((o,i))
      i=c;pts.append(N[i])
    tips.append(N[i])
    s=pts[::2]+([pts[-1]] if len(pts)%2==0 else [])
    k=0 if w>60 else 1 if w>6 else 2
    if len(s)>4: s=s[:1]+s[2:-1:2]+s[-1:]
    if len(s)<3: lv[k]+='M'+f(s[0])+'L'+f(s[-1])
    else:
      m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
      lv[k]+='M'+f(s[0])+''.join('Q'+f(s[j])+' '+f(m(s[j],s[j+1]) if j<len(s)-2 else s[-1]) for j in range(1,len(s)-1))
  while st: chain(*st.pop())
  return lv,tips
T=[tree(425,600,315,258,205,1),tree(720,600,235,300,232,4,950),tree(1015,600,315,258,205,9)]
o='<svg class="krosnje" viewBox="0 0 1440 600" aria-hidden="true" focusable="false">'
for n,(l,t) in enumerate(T):
  o+=f'<g class="k k{n+1}">'
  for k in l: o+=f'<path class="g{k}" d="{l[k]}"/>'
  o+='<path class="s" d="'+''.join(f'M{x:.0f} {y:.0f}h0' for x,y in t)+'"/></g>'
o+='</svg>';open('krosnje.svg','w').write(o);print(len(o),[len(t) for _,t in T])
