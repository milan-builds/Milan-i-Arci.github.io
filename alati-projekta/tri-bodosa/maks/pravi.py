# pravi index.html, en.html i hu.html (meni je i u HTML-u, da se vidi i bez JavaScripta)
import re,json,subprocess,html as H
from recnik import *
S=json.loads(subprocess.check_output(['node','-e',"global.window={};require('/home/user/maks/sajt/data/sadrzaj.js');console.log(JSON.stringify(window.SADRZAJ))"]))
I=dict(stit='<path d="M12 3.500l7 2.700v5.300c0 4.400-3 7.500-7 9-4-1.500-7-4.600-7-9V6.200zM9 12l2.200 2.200L15 10"/>',nazad='<path d="M19 12H5M11 6l-6 6 6 6"/>',pauza='<path class="pp" d="M9 6v12M15 6v12"/><path class="pi" d="M8 5.500v13l11-6.500z"/>',tel='<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>',vib='<path d="M12 3.5c5 0 8.5 2.9 8.5 7.5s-3.5 7.5-8.5 7.5l-3.5 3v-3.6C5.3 16.9 3.5 14.5 3.5 11c0-4.6 3.5-7.5 8.5-7.5z"/>',map='<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',kal='<rect x="4" y="5.500" width="16" height="14.500" rx="3"/><path d="M4 10h16M8.500 3.500v4M15.500 3.500v4"/>',strela='<path d="M5 12h14M13 6l6 6-6 6"/>',list='<path d="M5 19C4 10 9 5 19 5c0 10-5 15-14 14zM5 19c3-5 6-8 10-10"/>',glob='<circle cx="12" cy="12" r="8.500"/><path d="M3.500 12h17M12 3.500c5 5 5 12 0 17M12 3.500c-5 5-5 12 0 17"/>',
 korpa='<path d="M4 9h16l-1.500 9a2.500 2.500 0 0 1-2.500 2H8a2.500 2.500 0 0 1-2.500-2zM8 9l3-5M16 9l-3-5"/>',plus='<path d="M12 5v14M5 12h14"/>',minus='<path d="M5 12h14"/>',x='<path d="M6 6l12 12M18 6L6 18"/>',mejl='<rect x="3.500" y="5.500" width="17" height="13" rx="3"/><path d="M4.500 8l7.500 5.500L19.500 8"/>',kopija='<rect x="8" y="8" width="12" height="12" rx="3"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>')
ik=lambda n:f'<svg viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
znak=re.search(r'<svg class="znak".*?</svg>',open('/home/user/Milan-i-Arci.github.io/radovi/tri-bodosa-pro/index.html').read(),re.S).group(0)
cena=lambda x,L=0:f'{x:,}'.replace(',',['.',',',chr(160)][L])+' RSD'
BAZA='https://milan-i-arci.github.io/radovi/tri-bodosa-maks/'
PRIV=['privatnost.html','privatnost-en.html','privatnost-hu.html'];STR=['index.html','en.html','hu.html'];LJ=['sr','en','hu'];e=H.escape
def pic(n,alt,att='loading="lazy"',mob='(max-width:820px),(max-aspect-ratio:9/10)',k=''):
    return f'<picture{k}><source media="{mob}" srcset="assets/img/{n}-m.webp"><img src="assets/img/{n}.webp" alt="{e(alt)}" {att}></picture>'
def strana(L):
    t=lambda k:T[k][L]
    q=lambda k:e(T[k][L])
    ll=LJ[L]
    ime=lambda j:j['naziv'] if L==0 else j[ll][0]
    op=lambda j:j.get('opis') if L==0 else (j[ll][1] if len(j[ll])>1 else '')
    meni='';n=0
    for g in S['meni']:
        meni+=f'<section><h3>{g["grupa"] if L==0 else g[ll]}</h3><ul>'
        for j in g['jela']:
            bez=f'&nbsp;<span class="bez" title="{q("bezmesa")}">{ik("list")}<span class="sr">{q("bezmesa")}</span></span>' if j.get('bezMesa') else ''
            naz=re.sub(r'(?<=\d) (?=(l|dl|cl)\b)',chr(160),ime(j))
            if bez:naz=re.sub(r'(\S+)$',lambda m:f'<span class="uz">{m.group(1)}{bez}</span>',naz)
            dug='' if j.get('samoUSali') else f'<button class="plus" type="button" data-dodaj="{n}" aria-label="{q("dodaj")}: {e(ime(j))}">{ik("plus")}</button>'
            meni+=(f'<li data-sl="{j["slika"]}"><img class="sl" src="assets/img/jelo-{j["slika"]}-s.webp" alt="" width="88" height="88" loading="lazy"><div>' if j.get('slika') else '<li><div>')+f'<div class="red"><span>{naz}</span><span class="cena">{cena(j["cena"],L)}</span></div>'+(f'<p>{op(j)}</p>' if op(j) else '')+f'</div>{dug}</li>';n+=1
        meni+='</ul></section>\n'
    jela=[j for g in S['meni'] for j in g['jela']];ix=lambda s:next(i for i,j in enumerate(jela) if j['naziv'].startswith(s))
    sat=lambda v:v.replace('-','–')+' h' if L==0 else ('–'.join(x+':00' for x in v.split('-')) if L==1 else v.replace('-','–')+' óra')
    sati=''.join(f'<div data-dan="{d[0]}"><dt>{d[L+1]}</dt><dd>{sat(S["radnoVreme"][d[0]])}</dd></div>' for d in DANI)
    ld=dict([('@context','https://schema.org'),('@type','Restaurant')],name='Tri bođoša',url=BAZA+('' if L==0 else STR[L]),image=BAZA+'assets/img/deljenje.jpg',servesCuisine=['Srpska, domaća','Serbian','Szerb'][L],priceRange='990–2.790 RSD',telephone='+38125000333',address={'@type':'PostalAddress','addressLocality':'Sombor','addressCountry':'RS'},hasMenu=BAZA+('' if L==0 else STR[L])+'#meni',openingHoursSpecification=[{'@type':'OpeningHoursSpecification','dayOfWeek':d,'opens':o,'closes':c} for d,o,c in((['Monday','Tuesday','Wednesday','Thursday'],'09:00','23:00'),(['Friday','Saturday'],'09:00','00:00'),(['Sunday'],'10:00','22:00'))])
    kor=[('j1','j1o','Krem čorba','corba'),('j2','j2o','Biftek','biftek'),('j3','j3o','Krempita','krempita')]
    pil=lambda ime,L1,sr=None:''.join(f'<label class="pil"><input type="radio" name="{ime}" value="{e(x[0])}"{" checked" if i==0 else ""}><span>{e(x[L])}</span></label>' for i,x in enumerate(L1))
    jez=(f'<button type="button" data-pismo="lat" lang="sr-Latn" data-ostavi>Srpski, latinica</button><button type="button" data-pismo="cir" lang="sr-Cyrl" data-ostavi>Српски, ћирилица</button>' if L==0 else '<a href="index.html?pismo=lat" lang="sr-Latn">Srpski, latinica</a><a href="index.html?pismo=cir" lang="sr-Cyrl">Српски, ћирилица</a>')+f'<a href="en.html" lang="en" data-ostavi{" aria-current=page" if L==1 else ""}>English</a><a href="hu.html" lang="hu" data-ostavi{" aria-current=page" if L==2 else ""}>Magyar</a>'
    polja=lambda p:f'''<div class="dva"><label class="polje">{q("ime")}<input name="ime" autocomplete="name" maxlength="60"><small class="greska" id="{p}-ime" hidden></small></label><label class="polje">{q("tel")}<input name="tel" type="tel" autocomplete="tel" inputmode="tel" maxlength="24"><small class="greska" id="{p}-tel" hidden></small></label></div>'''
    podaci=f'<p class="mala podaci">{q("podaci")} <a href="{PRIV[L]}" data-priv target="_blank">{q("priv")}</a></p>'
    slanje=f'<div class="dugmad"><button class="dugme puno" value="viber">{ik("vib")}{q("posaljiv")}</button><button class="dugme" value="mejl">{ik("mejl")}{q("posaljim")}</button></div>'
    spremno=f'<div class="spremno" data-spremno tabindex="-1" hidden><h3>{q("gotovo")}</h3><p>{q("gotovot")}</p><pre data-ostavi></pre><button class="dugme" type="button" data-kopiraj>{ik("kopija")}<span>{q("kopiraj")}</span></button></div>'
    js=json.dumps({k:v[L] for k,v in JS.items()}|{'jezik':ll},ensure_ascii=False)
    pismo='''try{var q=/[?&]pismo=(lat|cir)/.exec(location.search);if(q)localStorage.setItem('tri-bodosa:pismo',q[1]);if(localStorage.getItem('tri-bodosa:pismo')==='cir'){document.documentElement.classList.add('ceka');setTimeout(function(){document.documentElement.classList.remove('ceka')},1500)}}catch(e){}''' if L==0 else ''
    return f'''<!DOCTYPE html>
<html lang="{['sr-Latn','en','hu'][L]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{q("naslov")}</title>
<meta name="description" content="{q("opis")}">
<link rel="canonical" href="{BAZA+('' if L==0 else STR[L])}">
<link rel="alternate" hreflang="sr" href="{BAZA}"><link rel="alternate" hreflang="en" href="{BAZA}en.html"><link rel="alternate" hreflang="hu" href="{BAZA}hu.html"><link rel="alternate" hreflang="x-default" href="{BAZA}">
<meta name="theme-color" content="#0f2a20">
<meta property="og:type" content="website"><meta property="og:locale" content="{['sr_RS','en_GB','hu_HU'][L]}">
<meta property="og:title" content="{q("naslov")}"><meta property="og:description" content="{q("opis")}">
<meta property="og:url" content="{BAZA+('' if L==0 else STR[L])}"><meta property="og:image" content="{BAZA}assets/img/deljenje.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%230f2a20'/%3E%3Cpath d='M16 26V13M7 25v-8M25 25v-8M8 14a8 7 0 0 1 16 0M3 18a5 5 0 0 1 8 0M21 18a5 5 0 0 1 8 0' fill='none' stroke='%23d9ae62' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/css/stil.css">
<script>document.documentElement.classList.add('js');{pismo}</script>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<a class="preskoci" href="#meni">{q("preskoci")}</a>
<header class="vrh">
  <a class="logo" href="#vrh" aria-label="{q("pocetak")}">{znak}<span>Tri bođoša</span></a>
  <p class="radi" aria-live="polite"><i></i><span data-radi>{q("sati0")}</span></p>
  <nav aria-label="{q("navig")}"><a href="#meni">{q("menih")}</a><a href="#prostor">{q("prostor")}</a><a href="#kontakt">{q("kontakt")}</a><a href="{PRIV[L]}" data-priv>{q("privk")}</a></nav>
  <a class="priv" href="{PRIV[L]}" data-priv aria-label="{q("priv")}" title="{q("priv")}">{ik("stit")}</a>
  <details class="jez"><summary aria-label="{q("jezik")}">{ik("glob")}<span data-kod>{['Lat','EN','HU'][L]}</span></summary><div>{jez}</div></details>
  <button class="korpa-d" type="button" data-korpa-otvori hidden>{ik("korpa")}<span class="sr">{q("porudz")}</span><b data-komada>0</b></button>
  <a class="cta" href="#rezervacija">{q("rez")}</a>
</header>
<main id="vrh">
<section class="ulaz" data-ulaz aria-label="{q("trijela")}">
  <div class="scena">
    <div class="snimak" data-snimak>{pic('zar',t('altzar'),'fetchpriority="high"')}<video muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>
    <canvas data-platno aria-hidden="true"></canvas>
    <div class="naslov" data-naslov>
      <h1><span><b>Tri</b></span> <span><b>bođoša</b></span></h1>
      <p class="slogan">{q("slogan")}</p>
      <p class="gde">{q("gde")}</p>
      <div class="dugmad"><a class="dugme puno" href="#rezervacija">{ik("kal")}{q("rez")}</a><a class="dugme" href="#meni">{q("vidimeni")}{ik("strela")}</a></div>
    </div>
    <ol class="koraci">{''.join(f'<li data-korak><img class="uz-korak" src="assets/img/jelo-{s}.webp" alt="" width="640" height="800" loading="lazy"><h2><span>{t(a)}</span></h2><p>{q(b)}</p><p class="cena">{cena(jela[ix(c)]["cena"],L)}</p><button class="dugme" type="button" data-dodaj="{ix(c)}">{ik("plus")}{q("dodajkorp")}</button></li>' for a,b,c,s in kor)}</ol>
    <button class="pauza" type="button" data-pauza aria-pressed="false" aria-label="{q('pauza')}" hidden>{ik('pauza')}</button>
    <div class="tacke" aria-hidden="true">{'<i data-tacka></i>'*3}</div>
  </div>
</section>
<section class="papir" id="meni">
  <div class="uvodni"><h2 data-naslov-o><span>{q("menih")}</span></h2><div><p>{q("menit")}</p><p>{q("poneti")}</p></div></div>
  <div class="karta" data-meni>
{meni}<section class="znati" data-znati><h3>{q('znati')}</h3><p>{q('zn1')}</p><p>{q('zn2')}</p></section>  </div>
  <figure class="uz-meni" data-otkrij><img src="assets/img/perkelt.webp" srcset="assets/img/perkelt-m.webp 1300w, assets/img/perkelt.webp 2600w" sizes="(max-width:820px) 100vw, 92vw" width="2600" height="1733" loading="lazy" alt="{q("altp")}"><figcaption><span>{q("perkelt")} <span class="cena">{cena(1490,L)}</span></span><button class="plus" type="button" data-dodaj="{ix('Teleći perkelt')}" aria-label="{q("dodaj")}: {q("perkelt")}">{ik("plus")}</button></figcaption></figure>
</section>
<section class="dan" id="prostor" data-danu aria-label="{q("danh")}">
  <div class="bina">
    <div class="sala-s" data-sala>{pic('sala-1',t('altdan'),k=' class="s-dan"')}{pic('sala-6',t('altvece'),k=' class="s-vece"')}</div>
    <canvas data-platno2 aria-hidden="true"></canvas>
    <div class="senka-d"></div>
    <p class="sat" aria-hidden="true" data-sat data-ostavi>09:00</p>
    <ol class="doba"><li data-doba><p class="mali-sat" data-ostavi>09:00</p><h2><span>{q("danh")}</span></h2><p>{q("d1")}</p></li><li data-doba><p class="mali-sat" data-ostavi>13:00</p><h2><span>{q("d2h")}</span></h2><p>{q("d2")}</p></li><li data-doba><p class="mali-sat" data-ostavi>20:00</p><h2><span>{q("d3h")}</span></h2><p>{q("d3")}</p></li></ol>
  </div>
</section>
<section class="papir rez" id="rezervacija">
  <div class="rez-l"><h2 data-naslov-o><span>{q("zh")}</span></h2><p>{q("zt")}</p>
    <figure class="pogled" data-pogled><img src="assets/img/sala-1.webp" alt="" loading="lazy"><p>{q("pogled0")}</p></figure>
    <div class="zovi"><p>{q("zoveteh")}</p><a class="broj" href="tel:+38125000333" data-tel>025 000 333</a></div>
  </div>
  <form class="obrazac" novalidate data-rez>
    <fieldset><legend>{q("kada")}</legend><div class="dani-t" data-dani></div></fieldset>
    <fieldset><legend>{q("vreme")}</legend><div class="vremena" data-vremena></div><small class="greska" id="r-vreme" hidden></small></fieldset>
    <fieldset class="osobe"><legend>{q("osoba")}</legend><div class="brojac"><button type="button" data-osoba="-1" data-r="{q("manje")}" aria-label="{q("manje")}">{ik("minus")}</button><output data-broj-osoba aria-live="polite">2</output><button type="button" data-osoba="1" data-r="{q("vise")}" aria-label="{q("vise")}">{ik("plus")}</button></div><p class="veliko" data-veliko hidden>{q("veliko")}</p></fieldset>
    <fieldset><legend>{q("gde2")}</legend><div class="pilule">{pil('mesto',MESTA)}</div></fieldset>
    <fieldset><legend>{q("povod")}</legend><div class="pilule">{pil('povod',POVOD)}</div></fieldset>
    {polja('r')}
    <label class="polje">{q("napomena")} <i>{q("neob")}</i><input name="napomena" maxlength="240" placeholder="{q("napp")}"></label>
    <div class="slanje"><p class="sazetak" data-sazetak aria-live="polite"></p>{slanje}{podaci}</div>
    {spremno}
  </form>
</section>
<section class="kontakt" id="kontakt" aria-label="{q("kontakt")}">
  <div class="ploca"><h2>{q("radno")}</h2><p class="radi"><i></i><span data-radi>{q("sati0")}</span></p><dl class="sati" data-sati>{sati}</dl><p class="izuzetak" data-izuzetak hidden></p></div>
  <div class="ploca mapa" data-mapa><img src="assets/img/basta.webp" alt="{q("altbas")}" loading="lazy"><div><h2>{q("gdeh")}</h2><div class="dugmad"><a class="dugme puno" href="tel:+38125000333">{ik("tel")}{q("pozovite")}</a><a class="dugme vib" href="viber://chat?number=%2B381600000333">{ik("vib")}Viber</a><button class="dugme" type="button" data-mapa-d>{ik("map")}{q("mapah")}</button><a class="dugme" href="https://www.google.com/maps/dir/?api=1&amp;destination=Sombor%2C%20centar" target="_blank" rel="noopener">{q("putanja")}{ik("strela")}</a></div></div></div>
</section>
</main>
<footer><p>{q("demo")}</p><p><a href="{PRIV[L]}" data-priv>{q("priv")}</a></p><p>{q("dizajn")} <a href="../../index.html">{q("autori")}</a></p></footer>
<div class="traka" role="group" aria-label="{q("brzi")}"><a class="dugme puno t-rez" href="#rezervacija">{q("rez")}</a><button class="dugme puno t-korpa" type="button" data-korpa-otvori hidden>{ik("korpa")}<span>{q("porudzk")}</span><b data-suma></b></button><a class="dugme" href="tel:+38125000333">{ik("tel")}{q("pozovite")}</a><a class="dugme" href="#meni">{q("menih")}</a></div>
<dialog class="korpa" data-korpa aria-label="{q("porudz")}" data-lenis-prevent>
  <div class="k-vrh"><h2>{q("porudz")}</h2><button type="button" class="okruglo" data-zatvori aria-label="{q("zatvori")}">{ik("x")}</button></div>
  <p class="k-prazna" data-prazna>{q("prazna")}</p>
  <form novalidate data-por>
    <ul class="k-lista" data-lista></ul>
    <p class="k-suma"><span>{q("ukupno")}</span><b class="cena" data-suma></b></p>
    <p class="zaj" data-zaj hidden></p>
    <fieldset><legend>{q("kako")}</legend><div class="pilule"><label class="pil"><input type="radio" name="kako" value="Dolazim po hranu" checked><span>{q("preuz")}</span></label><label class="pil"><input type="radio" name="kako" value="Dostava"><span>{q("dost")}</span></label></div></fieldset>
    <label class="polje" data-adresa hidden>{q("adresa")}<input name="adresa" autocomplete="street-address" maxlength="120"><small class="greska" id="p-adresa" hidden></small></label>
    <label class="polje">{q("kad2")}<select name="kad"><option value="Što pre">{q("stopre")}</option></select></label>
    {polja('p')}
    <label class="polje">{q("napomena")} <i>{q("neob")}</i><input name="napomena" maxlength="240"></label>
    <p class="mala">{q("porn")}</p>
    {slanje}
    {podaci}
    {spremno}
  </form>
</dialog>
<div class="obavest" data-obavest role="status"></div>
<script>window.TB={js}</script>
<script src="data/sadrzaj.js"></script>
<script src="assets/vendor/lenis.min.js"></script>
<script src="assets/js/sajt.js"></script>
</body>
</html>
'''
for L in range(3):
    h=strana(L);open('sajt/'+STR[L],'w').write(h);print(STR[L],len(h)//1024,'KB')
import privatnost
idx=open('sajt/index.html').read()
privatnost.napravi(znak,ik,BAZA,re.search(r'<link rel="icon"[^>]*>',idx).group(0),T['jezik'])
