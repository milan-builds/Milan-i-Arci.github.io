import re,os
os.chdir('/home/user/Milan-i-Arci.github.io/radovi')
SL='<div data-jezik class="kratko"></div>'
BP=dict(joza=900,jacimovic=880,petricevic=1120,stambolic=1140,stanic=1000,bukonja=1060,vasojevic=1120)
def rep(t,a,b,n=1):
  assert t.count(a)>=1,a[:80]; return t.replace(a,b,n)
def glava(h,s,css):
  h=rep(h,css,css+'\n<link rel="stylesheet" href="../../js/meni.css">\n<script src="../../js/jezik-rano.js" data-sajt="%s"></script>'%s)
  js='<script src="%s.js" defer></script>'%s
  return rep(h,js,'<script src="prevodi.js"></script>\n<script src="../../js/jezik.js"></script>\n'+js)
for s in list(BP)+['miskov','mitrovic','budovalcev']:
  fs=['index.html']+(['oblasti.html','kancelarija.html','kontakt.html'] if s=='miskov' else [])
  for f in fs:
    h=open(s+'/'+f).read()
    if 'data-jezik' in h: raise SystemExit(s)
    h=glava(h,s,'<link rel="stylesheet" href="%s.css">'%s)
    if s in BP:
      h,n=re.subn(r'\s*<div class="lsw">.*?</div></div>','',h,flags=re.S);assert n==1
      h=rep(h,'<button class="menu" type="button"',SL+'\n    <button class="menu" type="button"')
    elif s=='miskov': h=rep(h,'<button class="burger"',SL+'\n    <button class="burger"')
    elif s=='budovalcev':
      h,n=re.subn(r'<nav class="lang".*?</nav>',SL,h,flags=re.S);assert n==1
    else: h=rep(h,'</nav>\n  </div>\n</header>','</nav>\n    '+SL+'\n  </div>\n</header>')
    h=h.replace('<div data-jezik','<div data-jezik data-cirilica')
    if s=='stanic': h=h.replace('<span class="l">','<span class="l" data-pocetno>')
    open(s+'/'+f,'w').write(h)
  c=open(s+'/%s.css'%s).read().rstrip()+'\n\n/* izbor jezika u zaglavlju */\n'
  if s in BP: c+='.bar>.jezik{order:2}\n@media (max-width:%dpx){.bar>.jezik{margin-left:auto}.bar>.menu{margin-left:0;order:3}}\n@media (max-width:480px){.bar{gap:10px}}\n'%BP[s]
  elif s=='miskov': c+='.nav>.jezik{order:2}\n@media (max-width:900px){.nav{gap:10px}.nav>.jezik{margin-left:auto}.nav>.burger{margin-left:0;order:3}}\n'
  elif s=='budovalcev': c+='@media (max-width:960px){.nav>.jezik{margin-left:auto}}\n'
  else: c+='@media (max-width:760px){.top>.jezik{margin-left:auto}}\n'
  if s=='joza': c+='/* na mađarskom se ne ponavljaju mađarski dodaci uz srpski tekst */\nhtml[lang="hu"] :is(.kicker,.logo,.card,h1,.lead) [lang="hu"],html[lang="hu"] .pane[lang="hu"]{display:none}\nhtml[lang="hu"] .about{grid-template-columns:1fr}\n'
  open(s+'/%s.css'%s,'w').write(c)
  j=open(s+'/%s.js'%s).read()
  if s in BP:
    a=j.index("  /* ---------- izbor jezika ---------- */");b=j.index("  /* ---------- harmonike")
    j=j[:a]+"  D.addEventListener('keydown',function(e){if(e.key==='Escape')closeMenu()});\n\n"+j[b:]
    j=rep(j,"L=(H.lang||'sr').slice(0,2)","L=window.JZ?'sr':(H.lang||'sr').slice(0,2)")
  if s=='budovalcev': j=rep(j,"var EN=document.documentElement.lang==='en'","var EN=!window.JZ&&document.documentElement.lang==='en'")
  open(s+'/%s.js'%s,'w').write(j)
  for l in('en','hu'):
    p='%s/%s/index.html'%(s,l)
    if os.path.exists(p):
      h=open(p).read();h=re.sub(r'(<head>)',r"\1<script>/* jezik se sada bira na jednoj strani; stari linkovi rade i dalje */location.replace('../?lang=%s'+location.hash)</script>"%l,h,1);open(p,'w').write(h)
