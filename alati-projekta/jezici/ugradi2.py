import re,os,glob,subprocess
os.chdir('/home/user/Milan-i-Arci.github.io/radovi')
SL='<div data-jezik class="kratko"></div>'
CJ='<div class="jz-cene"><div data-valuta></div><p data-kurs></p></div>'
def rep(t,a,b,n=1):
  assert t.count(a)>=1,a[:90]; return t.replace(a,b,n)
SI='palma lipa polok brica etar gromko giftic hederica ruza juca tropa zaryad nebo kvadrat'.split()
subprocess.run(['git','checkout','-q','4881193','--']+[x for s in SI for x in glob.glob(s+'/*.html')],check=True)
# pre čega u zaglavlju stoji izbor jezika
PRE=dict(lipa='<a class="cart-btn"',brica='<a class="btn btn-red btn-sm" href="#book">',polok='<a class="btn btn-h btn-sm"',gromko='<a class="cart-link"',tropa='<a class="btn btn-d btn-sm" href="#book">',kvadrat='<a class="btn btn-o btn-sm" href="#calc">',etar='<button class="ibtn" id="cartBtn"',giftic='<a class="btn" href="#slozi">Poruči',hederica='<button class="cartbtn"',ruza='<a class="btn p" href="tel:',juca='<button class="burger"',zaryad='<a class="btn btn-v btn-sm" href="#join">',nebo='<a class="btn btn-ink btn-sm" href="kontakty.html#zamer">')
# posle čega stoji izbor valute, uz cene
CENE={'lipa/index':['<div class="tabs" role="tablist" id="tabs"></div></div>'],
'brica/index':['<h2 style="margin-bottom:40px">Cene</h2>'],
'polok/pary':['<h2>Ponedeljak — četvrtak</h2></div>'],'polok/restoran':['<h2>Šta je u peći</h2></div>'],'polok/index':['<p class="muted" id="todayLbl"></p></div>'],
'gromko/index':['<a class="btn btn-white" href="katalog.html">Ceo katalog →</a></div>'],
'etar/index':['asortiman, cene i adrese su primer.</p>'],
'giftic/index':['menjaju se prema sezoni i dogovoru.</p>'],
'hederica/index':['<div class="chips" id="chips" role="group" aria-label="Filter po prilici"></div>'],
'juca/index':['aria-label="Filter kolekcije" id="filters"></div>','Ovo su orijentacione početne cene.</p>'],
'tropa/index':['smeštaj, hrana, prevoz i vodič su već uključeni.</p></div>'],
'zaryad/index':['<small>−20%</small></button></div>'],
'nebo/index':['Cena po kvadratnom metru zajedno sa materijalom i radom.</p>'],
'nebo/vidy':['Svetiljke i osvetljenje računaju se posebno u kalkulatoru.</p>'],
'nebo/kalkulator':['Soba odmah pokazuje kako će to izgledati.</p>'],
'kvadrat/index':['Tačnu cenu fiksiramo u ugovoru posle izlaska na plac.</p>']}
STIL={'lipa': '@media (max-width:860px){.nav>.jezik{margin-left:auto}.nav>.cart-btn{margin-left:0}}@media (max-width:430px){.nav{gap:8px}.cart-btn{padding:8px 12px;font-size:15px}}',
 'brica': 'header .jezik{--jz-r:0px}@media (max-width:960px){.menu{display:none}.nav>.jezik{margin-left:auto}.nav>.btn{margin-left:0}}@media (max-width:430px){.nav{gap:8px}html:not([lang="sr-Latn"]) .nav>.btn{display:none}}@media (max-width:374px){.nav>.btn{display:none}}.tot{flex-wrap:wrap;gap:0 12px}@media (max-width:374px){.nav .logo{font-size:23px;gap:8px}.tot b{font-size:38px}.summary>*{min-width:0}.summary .btn{white-space:normal}}.summary{grid-template-columns:minmax(0,1fr)}@media (max-width:374px){h2{font-size:38px}}@media (max-width:430px){.sty b,.styles b,.svc button>*{overflow-wrap:anywhere}}',
 'polok': 'header .jezik{--jz-r:999px}@media (max-width:920px){.menu{order:3;width:100%;margin:0 0 10px;flex-wrap:nowrap;overflow-x:auto}.menu a{white-space:nowrap;background:var(--pine-2)}.nav>.jezik{margin-left:auto}.nav>.btn{margin-left:0}}@media (max-width:430px){.nav{gap:8px}html:not([lang="sr-Latn"]) .nav>.btn{display:none}}@media (max-width:374px){.nav>.btn{display:none}}@media (max-width:920px){.nav{padding-top:10px}}',
 'gromko': 'header .jezik{--jz-r:999px}.jezik .jezik__b{font-weight:700}@media (max-width:1100px){.menu{order:3;width:100%;min-width:0;margin:0 0 10px;overflow-x:auto;flex-wrap:nowrap}.menu a{white-space:nowrap}.nav>.jezik{margin-left:auto}.nav>.cart-link{margin-left:0}}@media (max-width:430px){.nav{gap:6px 8px}.nav .logo{font-size:20px}.cart-link{padding:7px 11px;font-size:14px;gap:6px}}@media (max-width:480px){html[lang^="sk"] .hero h1{font-size:min(44px,10vw)}}',
 'tropa': 'header .jezik{--jz-r:999px}@media (max-width:950px){.menu{display:none}.nav>.jezik{margin-left:auto}.nav>.btn{margin-left:0}}@media (max-width:430px){.nav{gap:8px}html:not([lang="sr-Latn"]) .nav>.btn{display:none}}@media (max-width:374px){.nav>.btn{display:none}}header .jezik{color:var(--forest)}',
 'kvadrat': 'header .jezik{--jz-r:4px}@media (max-width:920px){.menu{display:none}.nav>.jezik{margin-left:auto}.nav>.btn{margin-left:0}}@media (max-width:430px){.nav{gap:8px}html:not([lang="sr-Latn"]) .nav>.btn{display:none}}@media (max-width:374px){.nav>.btn{display:none}}@media (max-width:480px){.guar div{padding:18px 14px;min-width:0}.guar span{hyphens:auto;overflow-wrap:anywhere}}@media (max-width:374px){.nav{gap:8px}.logo{font-size:19px}}@media (max-width:480px){.guar b{font-size:25px;overflow-wrap:anywhere}}',
 'etar': 'header .jezik{--jz-r:999px}@media (max-width:900px){#nav{gap:12px}}@media (max-width:430px){#nav{gap:6px}}.buy{flex-wrap:wrap;gap:6px 10px}@media (max-width:600px){.buy .add{padding:4px 10px;height:auto;min-height:44px;font-size:13px;line-height:1.2}}@media (max-width:374px){.buy .add{padding:4px 6px;font-size:12px}.buy .add svg{display:none}}',
 'giftic': 'header nav{flex-wrap:nowrap;white-space:nowrap}@media (max-width:1300px){header nav{gap:0}}@media (max-width:1160px){header nav{display:none}header .jezik{margin-left:auto}header .btn{margin-left:0}}@media (max-width:480px){html:not([lang="sr-Latn"]) header .btn{display:none}}@media (max-width:374px){header .wrap{gap:8px}}@media (max-width:374px){.place{padding-inline:18px}.place .row b,.place .row a{overflow-wrap:anywhere}}.set .row{flex-wrap:wrap}',
 'hederica': '@media (max-width:860px){header .jezik{margin-left:auto}header .cartbtn{margin-left:0}}.prow{flex-wrap:wrap;gap:8px}.dbtns .btn,.dfoot .btn{white-space:normal;min-width:0}@media (max-width:374px){header .logo{font-size:22px}}.sizes{flex-wrap:wrap}.sizes button{width:auto;min-width:44px;padding:0 9px}.total{flex-wrap:wrap;gap:4px 14px}@media (max-width:374px){.cartbtn{padding:0 11px;font-size:14px;gap:6px}}html[lang^="en"] .hours tr.today td:first-child::after{content:" (today)"}html[lang^="hu"] .hours tr.today td:first-child::after{content:" (ma)"}html[lang^="de"] .hours tr.today td:first-child::after{content:" (heute)"}html[lang^="ru"] .hours tr.today td:first-child::after{content:" (сегодня)"}html[lang^="sk"] .hours tr.today td:first-child::after{content:" (dnes)"}html[lang^="ro"] .hours tr.today td:first-child::after{content:" (azi)"}',
 'ruza': 'html[lang^="en"] tr.today td:first-child::after{content:" · today"}html[lang^="hu"] tr.today td:first-child::after{content:" · ma"}html[lang^="de"] tr.today td:first-child::after{content:" · heute"}html[lang^="ru"] tr.today td:first-child::after{content:" · сегодня"}html[lang^="sk"] tr.today td:first-child::after{content:" · dnes"}html[lang^="ro"] tr.today td:first-child::after{content:" · azi"}',
 'juca': '@media (max-width:1060px){.hdr .jezik{margin-left:auto}}.row{min-width:0}.row span:first-child{flex:0 1 auto;min-width:0}.row i{min-width:12px}.row b{flex:none}@media (max-width:374px){.row{font-size:14px;gap:8px}}@media (max-width:374px){.topbar{font-size:12.5px}.topbar nav{gap:12px}.badge b{white-space:normal}}.badge b{flex:none}',
 'zaryad': '.hdr .jezik{--jz-r:999px;margin-left:auto}.hdr .btn{margin-left:0}@media (max-width:430px){.hdr__bar{gap:8px}}@media (max-width:340px){.hdr .btn{display:none}}.plans>*{min-width:0}@media (max-width:1060px){.plan{padding:26px 20px}.price{font-size:32px}}',
 'nebo': '.hdr .jezik{--jz-r:999px}@media (max-width:520px){.hdr__end{gap:6px}}@media (max-width:430px){html:not([lang="sr-Latn"]) .hdr__end .btn{display:none}}@media (max-width:374px){.hdr__end .btn{display:none}}'}
EUR=('tropa','nebo','kvadrat')
TRAKA='''<script>/* zaglavlje stoji ispod trake sa napomenom, ma koliko redova ona imala */(function(){var t=document.body.firstElementChild,h=document.querySelector('header'),f=getComputedStyle(h).position==='fixed';function p(){h.style.top=(f?Math.max(0,t.offsetHeight-scrollY):t.offsetHeight)+'px'}p();addEventListener('scroll',p,{passive:true});addEventListener('resize',p);if(window.ResizeObserver)new ResizeObserver(p).observe(t)})()</script>'''
def jaci(c):
  # stilovi u telu strane dolaze kasnije, pa pravila zaglavlja dobijaju prefiks html da važe
  def r(m):
    p,sel=m.group(1),m.group(2)
    return p+','.join(x if x.startswith('html') else 'html '+x for x in sel.split(','))+'{'
  return re.sub(r'(^|[{}])([^{}@]+)\{',r,c)
for s in SI:
  if s=='palma': continue
  for f in sorted(glob.glob(s+'/*.html')):
    h=open(f).read();k=f[:-5]
    h=rep(h,'</head>','<link rel="stylesheet" href="../../js/meni.css">\n%s<script src="../../js/jezik-rano.js" data-sajt="%s"></script>\n</head>'%('<style>/* izbor jezika u zaglavlju */\n%s</style>\n'%jaci(STIL[s]) if STIL[s] else '',s))
    i=h.index('<header');j=h.index('</header>',i);z=h[i:j]
    z=rep(z,PRE[s],SL+PRE[s]);h=h[:i]+z+h[j:]
    if s in('tropa','etar','zaryad','nebo'): h=rep(h,'</header>','</header>\n'+TRAKA)
    ce=''
    if s!='ruza': ce='<script>window.JZ_CENE=%s</script>\n'%("{baza:'EUR'}" if s in EUR else "{}")
    for a in CENE.get(k,[]): h=rep(h,a,a+CJ)
    if k=='gromko/katalog': h=rep(h,'<div class="filters">',CJ+'\n      <div class="filters">')
    if k=='giftic/index': h=rep(h,'<div class="msg" id="msg">','<div class="msg" id="msg" data-ne-prevodi>')
    if k=='juca/index': h=rep(h,'<pre id="msg">','<pre id="msg" data-ne-prevodi>')
    if k=='ruza/index': h=re.sub(r'(<[^>]*id="'+re.search(r"out=[^;]*?['#\"](\w+)['\"]",h).group(1)+'")',r'\1 data-ne-prevodi',h,1)
    if k=='zaryad/index':
      h=rep(h,'id="mani">','id="mani" data-ne-prevodi>')
      a=h.index("  (function split(el){[]");b=h.index('  function mani(){',a)
      h=h[:a]+'''  /* rečenica se deli na reči posle prevoda, za svaki jezik iznova */
  var delovi=[].map.call(m.childNodes,function(n){return [n.textContent,n.nodeType===1]});
  function reci(){m.textContent='';words=[];delovi.forEach(function(d){var t=window.prevedi?prevedi(d[0]):d[0],b=m;if(d[1]){b=document.createElement('em');b.className='v';b.style.fontStyle='normal';m.appendChild(b)}
    t.split(/(\\s+)/).forEach(function(x){if(!x)return;if(/^\\s+$/.test(x)){b.appendChild(document.createTextNode(x));return}var s=document.createElement('span');s.className='w'+(d[1]?' v':'');s.textContent=x;words.push(s);b.appendChild(s)})})}
  reci();document.addEventListener('jezik',function(){reci();mani()});
'''+h[b:]
    if k=='etar/index': h=rep(h,"p.name+' '+p.notes)","p.name+' '+p.notes+' '+(window.prevedi?prevedi(p.notes):''))")
    i=h.rindex('</body>')
    h=h[:i]+'\n'+ce+'<script src="prevodi.js"></script>\n<script src="../../js/jezik.js"></script>\n'+h[i:]
    open(f,'w').write(h)
f='palma/index.html';h=open(f).read()
h=rep(h,'Cene u dinarima, sa PDV-om.','Cene su sa PDV-om.')
i=h.rindex('</head>');h=h[:i]+'<link rel="stylesheet" href="../../js/meni.css">\n<style>header nav>.jezik{margin-left:auto;margin-right:10px;--jz-r:999px}@media (min-width:1024px){header nav>.jezik{margin-left:0}}html:not([lang^="sr"]) dl.hero-fade dt{overflow-wrap:normal;hyphens:none}@media (max-width:480px){html:not([lang^="sr"]) dl.hero-fade dt{font-size:17px}html[lang^="hu"] h1.display-caps{font-size:min(38px,9.7vw)}html[lang^="ro"] h1.display-caps{font-size:min(36px,9.2vw)}}/* kvačice i akcenti na velikim slovima se više ne odsecaju */.display-caps>.overflow-hidden{padding-top:.22em;margin-top:-.22em}</style>\n<script src="../../js/jezik-rano.js" data-sajt="palma"></script>\n'+h[i:]
i=h.rindex('</body>');h=h[:i]+'''<script>window.JZ_CENE={}</script>
<script src="prevodi.js"></script>
<script>
/* stranu iscrtava React, pa se meni za jezik i valutu dodaje kad zaglavlje postoji */
(function(){var n=0,t=setInterval(function(){
  var a=document.querySelector('header nav a[href^="tel:"]'),c=document.querySelector('#cen-h');
  if((!a||!c)&&n++<200)return;clearInterval(t);
  if(a){var d=document.createElement('div');d.className='kratko';d.setAttribute('data-jezik','');a.parentNode.insertBefore(d,a)}
  if(c){var k=document.createElement('div');k.className='jz-cene';k.innerHTML='<div data-valuta></div><p data-kurs></p>';c.parentNode.appendChild(k)}
  var s=document.createElement('script');s.src='../../js/jezik.js';document.body.appendChild(s);
},25)})();
</script>
'''+h[i:]
open(f,'w').write(h)
