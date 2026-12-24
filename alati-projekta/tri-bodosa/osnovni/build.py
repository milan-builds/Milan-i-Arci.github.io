R='/home/user/Milan-i-Arci.github.io/radovi/tri-bodosa/'
tree=open('/tmp/w/krosnje.svg').read().replace('viewBox="0 0 1440 600"','viewBox="440 0 560 600" preserveAspectRatio="xMidYMax meet"')
znak='<svg class="znak" viewBox="0 0 48 34" aria-hidden="true"><path d="M3 21a9 9 0 0 1 11.500-8.600M45 21a9 9 0 0 0-11.500-8.600M3 21h9M36 21h9M12 21a12 12 0 0 1 24 0zM24 21v11M9 21v11M39 21v11M24 21v-6M24 18l4-3M24 19l-4-3"/></svg>'.replace('.500','.5')
tel='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'.replace('.500','.5')
vib='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c5.500 0 8.500 2.700 8.500 7.500S17.500 18 12 18l-3.500 3.500V17.500C5 16.700 3.500 14.300 3.500 10.500 3.500 5.700 6.500 3 12 3zM9 8c0 3.500 2.500 6 6 6"/></svg>'.replace('00 ',' ').replace('.500','.5').replace('.700','.7').replace('.300','.3')
pin='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.200 7-11.500a7 7 0 0 0-14 0C5 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/></svg>'.replace('.200','.2').replace('.500','.5').replace('.800','.8')
T='tel:+38125000333';V='viber://chat?number=%2B381600000333&amp;draft=Dobar%20dan%2C%20%C5%BEeleo%2Fla%20bih%20sto%20za%20';M='https://www.google.com/maps/search/?api=1&amp;query=Sombor%2C%20centar'
def dug(): return f'<a class="dugme puno" href="{T}">{tel}Pozovite</a><a class="dugme vib" href="{V}">{vib}Viber</a><a class="dugme" href="{M}" target="_blank" rel="noopener">{pin}Mapa</a>'
def grupa(n,js):
  return f'<section><h3>{n}</h3><ul class="jela">'+''.join(f'<li><div class="red"><span>{a}</span><span class="cena">{c}</span></div>'+(f'<p>{o}</p>' if o else '')+'</li>\n' for a,o,c in js)+'</ul></section>'
def slika(n,alt,w,h,sz='(max-width:820px) 100vw, 60vw',W=1600,extra='loading="lazy"'):
  return f'<img src="img/{n}.webp" srcset="img/{n}-m.webp 900w, img/{n}.webp {W}w" sizes="{sz}" width="{w}" height="{h}" alt="{alt}" {extra}>'
P=grupa('Za početak',[('Goveđa supa sa domaćim rezancima','Kuva se od jutra, sa korenom peršuna i celera.','420 din'),('Pogačice sa čvarcima i kajmak','Pečemo ih dvaput dnevno.','390 din'),('Namaz od kulena i somborski sir','Uz topao hleb i kiselu papriku.','890 din')])
G=grupa('Glavna jela',[('Riblji paprikaš sa domaćim testom','Šaran i som, ljuto po želji.','1.290 din'),('Teleći perkelt sa nokedlama','Dugo krčkan, sa kašikom pavlake.','1.490 din'),('Pačji batak, crveni kupus i višnja','Pečen polako, dok kožica ne postane hrskava.','1.890 din'),('Smuđ, pire od celera i kopar','Pečen na koži, sa limunovim puterom.','1.990 din'),('Sataraš sa pečenim kozjim sirom','Paprika i paradajz iz okoline Sombora.','990 din')])
D=grupa('Slatko',[('Gomboce sa šljivama','Uz sladoled od maka.','590 din'),('Rezanci sa makom i višnjom','Topli, sa kašikom meda.','490 din')])
X=grupa('Piće',[('Vino sa Fruške gore, čaša 0,15 l','','390 din'),('Vino iz Subotice, flaša 0,75 l','','2.200 din'),('Domaća dunjevača, 0,03 l','','250 din'),('Domaća limunada, 0,3 l','','290 din'),('Espreso','','190 din')])
h=f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Restoran Tri bođoša, Sombor | Domaća kuhinja i meni</title>
<meta name="description" content="Restoran domaće kuhinje u centru Sombora: riblji paprikaš, perkelt, gomboce i bašta sa 40 mesta. Pogledajte meni sa cenama i pozovite za sto.">
<meta property="og:title" content="Tri bođoša, restoran u Somboru">
<meta property="og:description" content="Domaća kuhinja u hladu bođoša. Meni sa cenama, radno vreme i broj za sto.">
<meta property="og:image" content="https://milan-i-arci.github.io/radovi/tri-bodosa/img/deljenje.jpg">
<meta property="og:url" content="https://milan-i-arci.github.io/radovi/tri-bodosa/">
<link rel="canonical" href="https://milan-i-arci.github.io/radovi/tri-bodosa/">
<meta property="og:type" content="website">
<meta property="og:locale" content="sr_RS">
<meta name="theme-color" content="#0f2a20">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-6 -10 60 60'%3E%3Crect x='-6' y='-10' width='60' height='60' rx='13' fill='%230f2a20'/%3E%3Cpath d='M3 21a9 9 0 0 1 11.5-8.6M45 21a9 9 0 0 0-11.5-8.6M3 21h9M36 21h9M12 21a12 12 0 0 1 24 0zM24 21v11M9 21v11M39 21v11' fill='none' stroke='%23d9ae62' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/forum-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="tri-bodosa.css">
GLAVA
</head>
<body>
<a class="preskoci" href="#meni">Pređi na meni</a>
<header class="vrh">
  <a class="logo" href="#vrh">{znak}<span>Tri bođoša</span></a>
  <nav aria-label="Delovi strane"><a href="#meni">Meni</a><a href="#prostor">Prostor</a><a href="#kontakt">Radno vreme i kontakt</a></nav>
  <button class="pismo" type="button" data-pismo aria-label="Promeni pismo: latinica ili ćirilica"><span data-lat lang="sr-Latn">Lat</span><span data-cir lang="sr-Cyrl">Ћир</span></button>
  <a class="tel" href="{T}">025 000 333</a>
</header>
<main id="vrh">

<section class="uvod">
{tree}
  <div class="uvod-dole">
    <h1>Tri bođoša</h1>
    <p class="slogan">Domaća kuhinja u hladu bođoša</p>
    <p class="gde">Restoran u centru Sombora</p>
    <p class="radi"><i></i><span data-radi>Pon–čet 9–23 h, pet–sub 9–24 h, ned 10–22 h</span></p>
    <div class="dugmad">{dug()}</div>
  </div>
</section>

<div class="sala">{slika('sala','Sala restorana uveče: drveni stolovi postavljeni za večeru, viseće lampe i šank u pozadini',2000,1125,'100vw',2000,'')}</div>

<section class="prica">
  <h2>Bakini recepti, današnja kuhinja</h2>
  <div>
    <p>Ime smo dobili po tri stara bođoša ispred ulaza. Unutra su orah, mesing, kamen i tamnozeleni somot, a preko plafona svetle tri krošnje od mesinga.</p>
    <p>Kuvamo ono uz šta se u Somboru odraslo: supu, paprikaš, perkelt i gomboce. Kad krošnje na vrhu ove strane svetle zlatno, otvoreni smo.</p>
  </div>
</section>

<section class="meni" id="meni">
  <div class="meni-vrh"><h2>Meni</h2><p>Glavna jela su od 990 do 2.790 dinara.</p></div>
  <div class="meni-red">
    <div class="kolona">{P}{D}</div>
    {G}
    <article class="kuca">
      {slika('biftek','Pečeno meso sa povrćem na vreloj ploči, preliva se sosom',1200,1251,'(max-width:820px) 100vw, 55vw',1200)}
      <div><h3>Biftek „Tri bođoša“</h3><p>Dvesta pedeset grama, sa vrganjima i umakom od crnog vina. Pečemo ga onako kako kažete i donosimo na vreloj ploči.</p><p class="cena">2.790 din</p></div>
    </article>
    {X}
    <section><h3>Dobro je znati</h3><ul class="jela"><li>Za alergije i posnu hranu pitajte konobara, prilagodićemo jelo.</li><li>Dečje porcije spremamo od svih glavnih jela.</li><li>Za više od osam gostiju pozovite dan ranije.</li></ul></section>
  </div>
  <div class="poziv"><p>Izabrali ste jelo? Sto čuvamo na vaše ime.</p><a class="dugme puno" href="{T}">{tel}Pozovite 025 000 333</a></div>
</section>

<section class="prostor" id="prostor">
  <h2>Svako ima svoj kutak</h2>
  <p>Oko devedeset mesta, ali nijedna velika sala. Prostor je podeljen tako da svaki sto ima svoj mir. Kad zovete, recite gde biste voleli da sednete.</p>
  <div class="kutci">
    <figure>{slika('separe','Separe sa tamnim tapaciranim klupama i stolicama od oraha',1600,992)}<figcaption><b>Separei</b>Meke klupe i dugačak ručak, za društvo i porodicu.</figcaption></figure>
    <figure>{slika('prozor','Sto za dvoje pored velikog prozora prema ulici',1100,1375,'(max-width:820px) 100vw, 34vw',1100)}<figcaption><b>Kod prozora</b>Stolovi za dvoje, sa pogledom na ulicu.</figcaption></figure>
    <figure>{slika('sank','Šank sa toplo osvetljenim policama, čašama i aparatom za kafu',1100,1168,'(max-width:820px) 100vw, 42vw',1100)}<figcaption><b>Šank</b>Za kafu, čašu vina ili kratak ručak.</figcaption></figure>
    <figure>{slika('basta','Bašta sa drvenim stolicama i kariranim stolnjacima na suncu',1100,1650,'(max-width:820px) 100vw, 58vw',1100)}<figcaption><b>Bašta</b>Četrdeset mesta napolju, u hladu bođoša. Od aprila do oktobra.</figcaption></figure>
  </div>
</section>

<section class="kontakt" id="kontakt">
  <div class="ploca">
    <h2>Radno vreme</h2>
    <p class="radi"><i></i><span data-radi>Pogledajte sate po danima</span></p>
    <dl class="sati">
      <div data-dani="1,2,3,4"><dt>Ponedeljak – četvrtak</dt><dd>9–23 h</dd></div>
      <div data-dani="5,6"><dt>Petak i subota</dt><dd>9–24 h</dd></div>
      <div data-dani="0"><dt>Nedelja</dt><dd>10–22 h</dd></div>
    </dl>
  </div>
  <div class="ploca zlatna">
    <h2>Pozovite za sto</h2>
    <a class="broj" href="{T}">025 000 333</a>
    <p>Recite nam za koliko osoba, u koliko sati i u kom kutku želite da sedite. Možete i da pišete na Viber, 060&nbsp;000&nbsp;0333.</p>
    <div class="dugmad">{dug()}</div>
  </div>
</section>
</main>
<footer><span>Demo projekat, restoran je izmišljen. Fotografije: <span data-ostavi>Burst</span></span><span>Dizajn i izrada: <a href="../../index.html">Milan i Arči</a></span></footer>
<div class="traka">{dug()}</div>
<script src="tri-bodosa.js"></script>
</body>
</html>
'''
h=h.replace('GLAVA','<script>/* ako je izabrana ćirilica, sačekaj preslovljavanje da se latinica ne vidi */try{if(localStorage.getItem("tri-bodosa:pismo")==="cir"){document.documentElement.classList.add("ceka");setTimeout(function(){document.documentElement.classList.remove("ceka")},2000)}}catch(e){}</script>')
open(R+'index.html','w').write(h)
