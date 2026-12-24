import json,re,html
from tekst import *
R='/home/user/Milan-i-Arci.github.io/radovi/tri-bodosa-pro/'
BAZA='https://milan-i-arci.github.io/radovi/tri-bodosa-pro/'
LJ=['sr','en','hu'];HL=['sr-Latn','en','hu'];PUT=['','en/','hu/']
b=open('/tmp/w/build.py').read()
exec('\n'.join(l for l in b.split('\n') if re.match(r'(znak|tel|vib|pin)=',l)))
mejl='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/></svg>'
kal='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
str_='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
lev='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
iks='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
glob='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.500 12h17M12 3.500c5 5.200 5 11.800 0 17M12 3.500c-5 5.200-5 11.800 0 17"/></svg>'.replace('00 ',' ').replace('.500','.5')
glob='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c4.6 5 4.6 12 0 17M12 3.5c-4.6 5-4.6 12 0 17"/></svg>'
list_='<svg class="list" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19C4 10 9 5 20 4c0 11-5 16-13 14M5 21c1-5 4-9 9-11"/></svg>'
TEL='tel:+38125000333';VIB='viber://chat?number=%2B381600000333';MAP='https://www.google.com/maps/search/?api=1&amp;query=Sombor%2C%20centar'

def gradi(L):
  P='' if L==0 else '../'
  t=lambda k:T[k][L]
  def url(s,do=None):
    d=L if do is None else do
    f=STR[s][d]
    if d==L: return f
    return P+PUT[d]+f
  def cena(n):
    s=f'{n:,}'
    return [s.replace(',','.')+' din',s+' RSD',(str(n) if n<10000 else s.replace(',',' '))+' dinár'][L]
  def sl(n,w,h,alt,sz='(max-width:820px) 100vw, 50vw',lazy=True,cls=''):
    return f'<img src="{P}img/{n}.webp" srcset="{P}img/{n}-m.webp {min(800,round(w*min(1,800/w)))}w, {P}img/{n}.webp {w}w" sizes="{sz}" width="{w}" height="{h}" alt="{html.escape(alt)}"'+(' loading="lazy"' if lazy else '')+(f' class="{cls}"' if cls else '')+'>'
  def glava(s):
    n,o=SEO[s][L]
    alt=''.join(f'<link rel="alternate" hreflang="{["sr","en","hu"][i]}" href="{BAZA}{PUT[i]}{STR[s][i] if STR[s][i]!="index.html" else ""}">\n' for i in range(3))
    kan=BAZA+PUT[L]+(STR[s][L] if STR[s][L]!='index.html' else '')
    js=json.dumps({k:v[L] for k,v in JS.items()}|{'jezik':LJ[L],'put':P},ensure_ascii=False)
    pismo='<script>try{if(/[?&]pismo=(cir|lat)/.test(location.search))localStorage.setItem("tri-bodosa:pismo",RegExp.$1);if(localStorage.getItem("tri-bodosa:pismo")==="cir"){document.documentElement.classList.add("ceka");setTimeout(function(){document.documentElement.classList.remove("ceka")},2000)}}catch(e){}</script>\n' if L==0 else ''
    ik="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-6 -10 60 60'%3E%3Crect x='-6' y='-10' width='60' height='60' rx='13' fill='%230f2a20'/%3E%3Cpath d='M3 21a9 9 0 0 1 11.5-8.6M45 21a9 9 0 0 0-11.5-8.6M3 21h9M36 21h9M12 21a12 12 0 0 1 24 0zM24 21v11M9 21v11M39 21v11' fill='none' stroke='%23d9ae62' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E"
    return f'''<!DOCTYPE html>
<html lang="{HL[L]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(n)}</title>
<meta name="description" content="{html.escape(o)}">
<link rel="canonical" href="{kan}">
{alt}<meta property="og:title" content="{html.escape(n)}">
<meta property="og:description" content="{html.escape(o)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{kan}">
<meta property="og:locale" content="{['sr_RS','en_GB','hu_HU'][L]}">
<meta property="og:image" content="{BAZA}img/deljenje.jpg">
<meta name="theme-color" content="#0f2a20">
<link rel="icon" href="{ik}">
<link rel="stylesheet" href="{P}pro.css">
<script>document.documentElement.classList.add("js")</script>
{pismo}<script>window.TB={js}</script>
</head>
'''
  def zaglavlje(s):
    nav=''.join(f'<a href="{url(k)}"'+(' aria-current="page"' if k==s else '')+f'>{NAV[k][L]}</a>' for k in STR)
    if L==0: j=f'<button type="button" data-pismo="lat" lang="sr-Latn" data-ostavi>Srpski, latinica</button><button type="button" data-pismo="cir" lang="sr-Cyrl" data-ostavi>Српски, ћирилица</button>'
    else: j=f'<a href="{url(s,0)}?pismo=lat" lang="sr-Latn">Srpski, latinica</a><a href="{url(s,0)}?pismo=cir" lang="sr-Cyrl">Српски, ћирилица</a>'
    for d,nm in((1,'English'),(2,'Magyar')):
      j+=f'<a href="{url(s,d)}" lang="{HL[d]}" data-ostavi'+(' aria-current="true"' if d==L else '')+f'>{nm}</a>'
    return f'''<body class="s-{s}">
<a class="preskoci" href="#sadrzaj">{t('sadrzaj')}</a>
<header class="vrh">
  <a class="logo" href="{url('pocetna')}">{znak}<span>Tri bođoša</span></a>
  <nav class="glavni" id="nav" aria-label="{t('navig')}">{nav}</nav>
  <details class="jez"><summary aria-label="{t('jezik')}">{glob}<span data-ostavi data-kod>{['Lat','EN','HU'][L]}</span></summary><div>{j}</div></details>
  <a class="cta" href="{url('kontakt')}">{t('upit')}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t('otvorin')}"><i></i><i></i></button>
</header>
<main id="sadrzaj">
'''
  def podnozje():
    return f'''</main>
<footer>
  <div class="f-vrh"><a class="logo" href="{url('pocetna')}">{znak}<span>Tri bođoša</span></a><nav aria-label="{t('navig')} 2">{''.join(f'<a href="{url(k)}">{NAV[k][L]}</a>' for k in STR)}</nav></div>
  <div class="f-dno"><span>{t('demo')} <span data-ostavi>Burst</span></span><span>{t('dizajn')} <a href="{P}../../index.html">{t('autori')}</a></span></div>
</footer>
<div class="traka"><a class="dugme puno" href="{TEL}">{tel}{t('pozovite')}</a><a class="dugme vib" href="{VIB}">{vib}Viber</a><a class="dugme" href="{url('kontakt')}">{kal}{t('upitk')}</a></div>
<script src="{P}krosnje.js"></script>
<script src="{P}pro.js"></script>
</body>
</html>
'''
  def sati():
    u=['h','',''][L]
    v=[('9–23 h','9–24 h','10–22 h'),('9:00–23:00','9:00–24:00','10:00–22:00'),('9–23 óra','9–24 óra','10–22 óra')][L]
    return f'''<p class="radi"><i></i><span data-radi>{t('satinacin')}</span></p>
    <dl class="sati"><div data-dani="1,2,3,4"><dt>{t('d1')}</dt><dd>{v[0]}</dd></div><div data-dani="5,6"><dt>{t('d2')}</dt><dd>{v[1]}</dd></div><div data-dani="0"><dt>{t('d3')}</dt><dd>{v[2]}</dd></div></dl>'''
  def dugmad(upit=True):
    return f'<div class="dugmad"><a class="dugme puno" href="{TEL}">{tel}{t("pozovite")}</a><a class="dugme vib" href="{VIB}">{vib}Viber</a>'+(f'<a class="dugme" href="{url("kontakt")}">{kal}{t("upit")}</a>' if upit else '')+f'<a class="dugme" href="{MAP}" target="_blank" rel="noopener">{pin}{t("mapa")}</a></div>'
  def kontaktblok():
    return f'''<section class="kontakt"><div class="ploca"><h2>{t('radno')}</h2>{sati()}</div>
<div class="ploca zlatna"><h2>{t('zoviteh')}</h2><a class="broj" href="{TEL}">025 000 333</a><p>{t('zovitet')}</p>{dugmad()}</div></section>
'''
  # --- početna
  J=t('jela3').split('|')
  jd={x[0][L]:x for g in MENI for x in g[2]}
  js3=''
  for n,im,w,h in((J[0],'pacetina',1200,1404),(J[1],'biftek',1200,1100),(J[2],'gomboce',1200,1557)):
    x=jd[n];js3+=f'<li><a href="{url("meni")}"><div class="okvir" data-otkrij>{sl(im,w,h,n,"(max-width:820px) 100vw, 33vw")}</div><h3>{n}</h3><p>{x[1][L]}</p><span class="cena">{cena(x[2])}</span></a></li>'
  kb=''.join(f'<li><button type="button" data-kutak="{i}" aria-pressed="{"true" if i==0 else "false"}"><b>{k[1][L]}</b><span>{k[2][L]}</span></button></li>' for i,k in enumerate(KUTCI))
  ks=''.join(f'<div class="kslika" data-kslika="{i}"{"" if i==0 else " hidden"}>{sl(k[3],k[4],k[5],k[1][L],"(max-width:820px) 100vw, 55vw")}<a class="dugme puno" href="{url("kontakt")}?kutak={k[0]}">{kal}{t("kutakd")}</a></div>' for i,k in enumerate(KUTCI))
  pocetna=f'''<section class="ulaz" data-ulaz>
  <div class="scena">
    <div class="sala" data-sala>{sl('sala',2200,1238,t('altsala'),'100vw',False)}</div>
    <canvas data-krosnje aria-hidden="true"></canvas>
    <div class="naslov" data-naslov>
      <h1>Tri bođoša</h1>
      <p class="slogan">{t('slogan')}</p>
      <p class="gde">{t('gde')}</p>
      <p class="radi"><i></i><span data-radi>{t('satinacin')}</span></p>
      <div class="dugmad"><a class="dugme puno" href="{url('kontakt')}">{kal}{t('upit')}</a><a class="dugme" href="{url('meni')}">{t('vidimeni')}{str_}</a></div>
    </div>
    <div class="pod" data-pod><h2>{t('pod')}</h2><p>{t('podt')}</p></div>
  </div>
</section>
<section class="kutci">
  <div class="uvodni"><h2>{t('kutakh')}</h2><p>{t('kutakt')}</p></div>
  <div class="kbirac"><ul>{kb}</ul><div class="kslike">{ks}</div></div>
</section>
<section class="kuhinja">
  <div class="uvodni"><h2>{t('kuhh')}</h2><p>{t('kuht')}</p></div>
  <ul class="tri">{js3}</ul>
  <a class="dugme tamno" href="{url('meni')}">{t('ceomeni')}{str_}</a>
</section>
<section class="proslave">
  <div class="okvir" data-otkrij>{sl('proslava',1200,1425,t('altpro'))}</div>
  <div><h2>{t('proh')}</h2><p>{t('prot')}</p><a class="dugme puno" href="{url('kontakt')}?povod=proslava">{kal}{t('prod')}</a></div>
</section>
{kontaktblok()}'''
  # --- meni
  cip=''.join(f'<a href="#{g[0]}">{g[1][L]}</a>' for g in MENI)
  slm={'pocetak':('sto-2',1600,1200),'glavna':('pacetina',1200,1404),'slatko':('gomboce',1200,1557),'pice':('sank-4',1600,1067)}
  alt={'pocetak':GAL[15][4][L],'glavna':J[0],'slatko':J[2],'pice':GAL[13][4][L]}
  mg=''
  for g in MENI:
    im=slm[g[0]]
    li=''.join(f'<li><div class="red"><span>{x[0][L]}'+(f'&nbsp;<span class="bez" title="{t("bezmesa")}">{list_}<span class="sr">{t("bezmesa")}</span></span>' if x[3]==1 else '')+f'</span><span class="cena">{cena(x[2])}</span></div>'+(f'<p>{x[1][L]}</p>' if x[1] else '')+'</li>\n' for x in g[2])
    mg+=f'<section class="grupa" id="{g[0]}"><div class="okvir" data-otkrij>{sl(im[0],im[1],im[2],alt[g[0]],"(max-width:820px) 100vw, 38vw")}</div><div><h2>{g[1][L]}</h2><ul class="jela">{li}</ul></div></section>\n'
  meni=f'''<div class="papir"><section class="strana-vrh"><h1>{t('menih')}</h1><p>{t('menit')}</p></section>
<nav class="cipovi" aria-label="{t('grupe')}" data-cipovi><div>{cip}</div></nav>
{mg}<section class="znati"><h2>{t('znati')}</h2><ul><li>{t('zn1')}</li><li>{t('zn2')}</li><li>{t('zn3')}</li><li class="leg">{list_}{t('bezmesa')}</li></ul></section>
<div class="poziv"><p>{t('izabrali')}</p><a class="dugme tamno" href="{url('kontakt')}">{kal}{t('upit')}</a></div></div>
{kontaktblok()}'''
  # --- o nama
  dan=''.join(f'<li class="karta k{i}"><div class="kt"><span class="sat">{d[L]}</span><h3>{d[3][L]}</h3><p>{d[4][L]}</p></div>{sl(d[5],d[6],d[7],d[3][L])}</li>' for i,d in enumerate(DAN))
  tim=''.join(f'<li><h3>{x[0][L]}</h3><p>{x[1][L]}</p></li>' for x in TIM)
  onama=f'''<section class="on-vrh"><div class="on-slika" data-paralaksa>{sl('krosnja',1800,1350,t('altkro'),'100vw',False)}</div><h1>{t('onh')}</h1></section>
<section class="prica"><p>{t('on1')}</p><p>{t('on2')}</p></section>
<section class="dan"><h2>{t('danh')}</h2><ol>{dan}</ol></section>
<section class="tim"><h2>{t('timh')}</h2><ul>{tim}</ul></section>
<section class="dodjite"><canvas data-krosnje="mirno" aria-hidden="true"></canvas><h2>{t('dodjite')}</h2><p class="radi"><i></i><span data-radi>{t('satinacin')}</span></p>{dugmad()}</section>
'''
  # --- galerija
  fl=f'<button type="button" data-filter="sve" aria-pressed="true">{t("sve")}</button>'+''.join(f'<button type="button" data-filter="{k[0]}" aria-pressed="false">{k[1][L]}</button>' for k in KUTCI)+f'<button type="button" data-filter="sto" aria-pressed="false">{t("zasto")}</button>'
  gg=''.join(f'<li data-grupa="{g[0]}"><button type="button" data-foto="{i}" style="aspect-ratio:{g[2]}/{g[3]}">{sl(g[1],g[2],g[3],g[4][L],"(max-width:600px) 50vw, 33vw",i>5)}</button></li>' for i,g in enumerate(GAL))
  galerija=f'''<section class="strana-vrh tamna"><h1>{t('galh')}</h1><p>{t('galt')}</p></section>
<div class="filteri" role="group" aria-label="{t('galh')}">{fl}</div>
<ul class="galerija">{gg}</ul>
<dialog class="uvelicano" aria-label="{t('galh')}"><img alt=""><p></p><button type="button" class="zatvori" aria-label="{t('zatvori')}">{iks}</button><button type="button" class="preth" aria-label="{t('preth')}">{lev}</button><button type="button" class="sled" aria-label="{t('sled')}">{str_}</button></dialog>
<div class="poziv tamni"><p>{t('kutakh')}</p><a class="dugme puno" href="{url('kontakt')}">{kal}{t('upit')}</a></div>
'''
  # --- kontakt
  op=''.join(f'<option value="{k[0]}" data-sr="{k[1][0]}">{k[1][L]}</option>' for k in KUTCI)
  vr=''.join(f'<option>{h}:{m}</option>' for h in range(9,24) for m in('00','30'))
  ne=f' <small>{t("neob")}</small>'
  kontakt=f'''<section class="k-vrh"><div class="k-tekst"><h1>{t('konh')}</h1><p>{t('kont')}</p>
  <div class="brzo"><h2>{t('javite')}</h2><a class="broj" href="{TEL}">025 000 333</a><a class="vibb" href="{VIB}">{vib}Viber 060&nbsp;000&nbsp;0333</a></div></div>
<form class="upit" novalidate data-upit>
  <div class="polje"><label for="ime">{t('ime')}</label><input id="ime" name="ime" autocomplete="name" required><p class="greska" id="g-ime" hidden></p></div>
  <div class="polje"><label for="tel">{t('tel')}</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required><p class="greska" id="g-tel" hidden></p></div>
  <div class="polje"><label for="datum">{t('datum')}</label><input id="datum" name="datum" type="date" required><p class="greska" id="g-datum" hidden></p></div>
  <div class="polje pola"><label for="vreme">{t('vreme')}</label><select id="vreme" name="vreme" required><option value="">–</option>{vr}</select><p class="greska" id="g-vreme" hidden></p></div>
  <div class="polje pola"><label for="osoba">{t('osoba')}</label><input id="osoba" name="osoba" type="number" inputmode="numeric" min="1" max="90" value="2" required><p class="greska" id="g-osoba" hidden></p></div>
  <div class="polje"><label for="kutak">{t('kutak')}{ne}</label><select id="kutak" name="kutak"><option value="" data-sr="svejedno">{t('svejedno')}</option>{op}</select></div>
  <div class="polje siroko"><label for="napomena">{t('napomena')}{ne}</label><textarea id="napomena" name="napomena" rows="3" placeholder="{t('napp')}"></textarea></div>
  <div class="siroko posalji"><button class="dugme tamno" type="submit" value="viber">{vib}{t('posaljiv')}</button><button class="dugme" type="submit" value="mejl">{mejl}{t('posaljim')}</button></div>
  <p class="siroko pristanak">{t('slanjem').format(url('privatnost'))}</p>
  <div class="siroko spremno" data-spremno tabindex="-1" hidden><h2>{t('gotovo')}</h2><p>{t('gotovot')}</p><pre data-ostavi lang="sr-Latn"></pre><button type="button" class="dugme tamno" data-kopiraj>{t('kopiraj')}</button></div>
</form></section>
<section class="kontakt"><div class="ploca"><h2>{t('radno')}</h2>{sati()}</div>
<div class="ploca zlatna"><h2>{t('gdeh')}</h2>{dugmad(False)}</div></section>
'''
  # --- privatnost
  aut=f'<a href="{P}../../index.html#kontakt">{t("autori")}</a>'
  privatnost=f'''<div class="papir"><section class="strana-vrh"><h1>{t('polh')}</h1><p>{t('polt')}</p></section>
<div class="politika">{''.join(f'<section><h2>{a[L]}</h2><p>{c[L].replace("{autori}",aut)}</p></section>' for a,c in POLITIKA)}</div></div>
'''
  for s,m in(('pocetna',pocetna),('meni',meni),('onama',onama),('galerija',galerija),('kontakt',kontakt),('privatnost',privatnost)):
    open(R+PUT[L]+STR[s][L],'w').write(glava(s)+zaglavlje(s)+m+podnozje())
for L in range(3): gradi(L)
open(R+'krosnje.js','w').write('/* Crtež tri krošnje: l = grane [debljina, početak, x, y, …], t = svetla [x, y, udaljenost od korena] */\nwindow.KROSNJE='+open('krosnje.json').read()+';\n')
