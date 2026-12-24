# Politika privatnosti: četiri obične strane bez skripte (latinica, ćirilica, engleski, mađarski)
import re
SLOVA=dict(zip('abcčćdđefghijklmnoprsštuvzž','абцчћдђефгхијклмнопрсштувзж'));SLOVA.update({'lj':'љ','nj':'њ','dž':'џ'})
def cir(s):
    s=s.replace('RSD','РСД')
    def z(m):
        a=m.group(0);v=SLOVA[a.lower()];return v.upper() if a[0].isupper() else v
    # oznake, linkovi, strana imena i skraćenice ostaju latinicom
    D=re.split(r'(<[^>]+>|&nbsp;|\b(?:Viber|GitHub Pages|GitHub|Google|Pexels|Wikimedia Commons|IP|CC BY(?:-SA)? \d\.\d|Kressl|Bonsai|Tauralbus|sto@tribodosa\.rs)\b)',s)
    return ''.join(d if i%2 else re.sub(r'lj|nj|dž|[a-zčćđšž]',z,d,flags=re.I) for i,d in enumerate(D))
def P(*t):return ''.join(f'<p>{x}</p>' for x in t)
FOTO=[('https://commons.wikimedia.org/wiki/File:Hungarian_soup_03976.jpg','Kressl','https://creativecommons.org/licenses/by/3.0/','CC BY 3.0',('Riblji paprikaš','Fish paprikash','Halpaprikás')),
('https://commons.wikimedia.org/wiki/File:Plum_Dumpling.jpg','Bonsai','https://creativecommons.org/licenses/by-sa/3.0/','CC BY-SA 3.0',('Gomboce sa šljivama','Plum dumplings','Szilvás gombóc')),
('https://commons.wikimedia.org/wiki/File:20240127_Mohnnudeln_005_(53590230610).jpg','Tauralbus','https://creativecommons.org/licenses/by/2.0/','CC BY 2.0',('Rezanci sa makom','Poppy seed noodles','Mákos tészta'))]
def foto(L):return '<ul>'+''.join(f'<li><a href="{a}" rel="noopener">{n[L]}</a>: {b}, <a href="{c}" rel="noopener">{d}</a></li>' for a,b,c,d,n in FOTO)+'</ul>'
TEL='<a href="tel:+38125000333">025&nbsp;000&nbsp;333</a>';MEJL='<a href="mailto:sto@tribodosa.rs">sto@tribodosa.rs</a>'
SR=dict(h='Politika privatnosti',od='Važi od 24. decembra 2026.',nazad='Nazad na sajt',opis='Koje podatke dobija restoran Tri bođoša, zašto i koliko ih čuva.',
demo='Ovo je demo sajt izmišljenog restorana. Broj telefona i mejl su primeri, zato nemojte slati svoje prave podatke.',d=[
('Koje podatke dobijamo',P('Kad tražite sto: ime, broj telefona, dan i vreme, broj gostiju, željeno mesto, povod i napomenu, ako je upišete.','Kad poručujete hranu: ime, broj telefona, izabrana jela, vreme i, ako želite dostavu, adresu.')),
('Kako stižu do nas',P('Sajt od onoga što upišete sastavi poruku i otvori je u Viberu ili u vašem programu za mejl. Do nas stiže tek kad je sami pošaljete. Sajt nema bazu podataka i ne čuva ono što upišete u obrazac.')),
('Zašto ih koristimo',P('Samo da vam odgovorimo, sačuvamo sto ili pripremimo i donesemo porudžbinu. Ne šaljemo reklame i ne prosleđujemo vaše podatke drugima. Alergije i slične podatke upišite samo ako želite da ih uzmemo u obzir.')),
('Koliko ih čuvamo',P('Poruke brišemo najkasnije 30 dana posle posete ili dostave, osim ako nas zakon obavezuje da nešto čuvamo duže.')),
('Šta ostaje u vašem pregledaču',P('Pregledač pamti da li čitate latinicu ili ćirilicu. Porudžbinu koju sastavljate pamti samo dok ne zatvorite karticu. Nema kolačića za praćenje ni analitike.')),
('Spoljni servisi',P('Sajt se nalazi na servisu GitHub Pages, koji radi bezbednosti beleži tehničke podatke, na primer IP adresu. Google mapa se učitava tek kad kliknete na „Prikažite mapu“ i tada važe pravila kompanije Google. Za poruke koje pošaljete Viberom ili mejlom važe i pravila tih servisa.')),
('Vaša prava',P(f'Možete da tražite da vidite, ispravite ili obrišete svoje podatke. Pozovite {TEL} ili pišite na {MEJL}.','Ako mislite da su vaša prava povređena, možete podneti pritužbu Povereniku za informacije od javnog značaja i zaštitu podataka o ličnosti.')),
('Ko odgovara za podatke',P('Restoran Tri bođoša, Sombor. Ako nešto promenimo, nova verzija će biti na ovoj strani.')),
('Autori fotografija',P('Tri fotografije u meniju su sa sajta Wikimedia Commons. Isečene su i blago su im doterane boje, a iste licence važe i za isečke.')+foto(0)+P('Ostale fotografije i snimak su sa sajta Pexels.'))])
EN=dict(h='Privacy policy',od='In effect from 24 December 2026.',nazad='Back to the site',opis='What personal data Tri bođoša restaurant receives, why, and how long we keep it.',
demo='This is a demo site for a fictional restaurant. The phone number and email are placeholders, so please don’t send any real personal details.',d=[
('What we receive',P('When you ask for a table: your name, phone number, the day and time, the number of guests, where you would like to sit, the occasion and a note, if you add one.','When you order food: your name, phone number, the dishes you chose, the time and, for delivery, your address.')),
('How it reaches us',P('The site turns what you enter into a message and opens it in Viber or your email app. We only get it once you press send. The site has no database and does not store what you type into the forms.')),
('What we use it for',P('Only to reply to you, hold your table, or prepare and deliver your order. We don’t send advertising or pass your details on to anyone. Mention allergies and similar details only if you want us to take them into account.')),
('How long we keep it',P('We delete messages within 30 days of your visit or delivery, unless the law requires us to keep something longer.')),
('What stays in your browser',P('If you read the Serbian version, your browser remembers whether you chose the Latin or Cyrillic script. It remembers an unfinished order only until you close the tab. There are no tracking cookies and no analytics.')),
('Other services',P('The site is hosted on GitHub Pages, which logs technical data such as your IP address for security. The Google map loads only when you click “Show the map”, and Google’s own rules apply from then on. Messages you send through Viber or email are also covered by the rules of those services.')),
('Your rights',P(f'You can ask to see, correct or delete your data. Call {TEL} or write to {MEJL}.','If you believe your rights have been violated, you can complain to Serbia’s Commissioner for Information of Public Importance and Personal Data Protection.')),
('Who is responsible',P('Tri bođoša restaurant, Sombor, Serbia. If anything changes, the new version will be on this page.')),
('Photo credits',P('Three of the menu photos come from Wikimedia Commons. We cropped them and adjusted the colours slightly; the same licences apply to our versions.')+foto(1)+P('All other photos and the video come from Pexels.'))])
HU=dict(h='Adatvédelmi tájékoztató',od='Érvényes 2026. december 24-től.',nazad='Vissza az oldalra',opis='Milyen adatokat kap a Tri bođoša étterem, mire használja, és meddig őrzi őket.',
demo='Ez egy kitalált étterem bemutató oldala. A telefonszám és az e-mail-cím csak példa, ezért kérjük, ne küldjön valódi személyes adatokat.',d=[
('Milyen adatokat kapunk',P('Asztalfoglaláskor: a nevét, a telefonszámát, a napot és az időpontot, a vendégek számát, a kívánt helyet, az alkalmat és a megjegyzést, ha ír ilyet.','Ételrendeléskor: a nevét, a telefonszámát, a választott ételeket, az időpontot, kiszállításnál pedig a címét is.')),
('Hogyan jutnak el hozzánk',P('Az oldal a beírt adatokból üzenetet készít, és megnyitja a Viberben vagy a levelezőprogramjában. Mi csak akkor kapjuk meg, ha Ön elküldi. Az oldalnak nincs adatbázisa, és nem tárolja, amit az űrlapokba ír.')),
('Mire használjuk',P('Csak arra, hogy válaszoljunk Önnek, fenntartsuk az asztalát, illetve elkészítsük és kiszállítsuk a rendelését. Reklámot nem küldünk, az adatait nem adjuk tovább. Allergiát vagy hasonló adatot csak akkor írjon be, ha szeretné, hogy figyelembe vegyük.')),
('Meddig őrizzük',P('Az üzeneteket legkésőbb 30 nappal a látogatás vagy a kiszállítás után töröljük, kivéve, ha a törvény hosszabb megőrzést ír elő.')),
('Mi marad a böngészőjében',P('A szerb változatnál a böngésző megjegyzi, hogy latin vagy cirill betűkkel olvas. A félbehagyott rendelést csak a lap bezárásáig őrzi meg. Az oldalon nincsenek követő sütik, és látogatottsági statisztikát sem készítünk.')),
('Külső szolgáltatások',P('Az oldalt a GitHub Pages szolgáltatja, amely biztonsági okból technikai adatokat, például IP-címet naplóz. A Google-térkép csak akkor töltődik be, ha a „Térkép megjelenítése” gombra kattint, ekkortól a Google szabályai érvényesek. A Viberen vagy e-mailben küldött üzenetekre e szolgáltatások szabályai is vonatkoznak.')),
('Az Ön jogai',P(f'Kérheti, hogy megtekinthesse, helyesbíthesse vagy töröltesse az adatait. Hívja a {TEL} számot, vagy írjon a {MEJL} címre.','Ha úgy véli, hogy megsértették a jogait, panaszt tehet a szerbiai adatvédelmi biztosnál (Poverenik za informacije od javnog značaja i zaštitu podataka o ličnosti).')),
('Ki felel az adatokért',P('Tri bođoša étterem, Zombor, Szerbia. Ha valami változik, az új változat ezen az oldalon lesz.')),
('A fotók szerzői',P('Az étlap három fotója a Wikimedia Commonsról származik. Megvágtuk őket, és kissé módosítottuk a színeiket; a mi változatainkra ugyanazok a licencek érvényesek.')+foto(2)+P('A többi fotó és a videó a Pexelsről való.'))])
VER=[('privatnost.html','sr-Latn','index.html?pismo=lat','Lat',SR,0),('privatnost-cir.html','sr-Cyrl','index.html?pismo=cir','Ћир',SR,1),('privatnost-en.html','en','en.html','EN',EN,0),('privatnost-hu.html','hu','hu.html','HU',HU,0)]
IMENA=['Srpski, latinica','Српски, ћирилица','English','Magyar']
def napravi(znak,ik,BAZA,ikona,jezik):
    for f,lang,kuca,kod,V,c in VER:
        t=cir if c else (lambda s:s)
        jez=''.join(f'<a href="{v[0]}" lang="{v[1]}"{" aria-current=page" if v[0]==f else ""}>{n}</a>' for v,n in zip(VER,IMENA))
        alt=''.join(f'<link rel="alternate" hreflang="{v[1]}" href="{BAZA}{v[0]}">' for v in VER)
        jl=t(jezik[0 if lang[:2]=='sr' else 1 if lang=='en' else 2]);ime=t('Tri bođoša') if c else 'Tri bođoša'
        open('sajt/'+f,'w').write(f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t(V['h'])} | {ime}</title>
<meta name="description" content="{t(V['opis'])}">
<link rel="canonical" href="{BAZA}{f}">
{alt}
<meta name="theme-color" content="#0f2a20">
{ikona}
<link rel="stylesheet" href="assets/css/stil.css">
</head>
<body class="strana">
<header class="vrh">
  <a class="logo" href="{kuca}" aria-label="{ime}">{znak}<span>{ime}</span></a>
  <a class="nazad" href="{kuca}">{ik('nazad')}{t(V['nazad'])}</a>
  <details class="jez"><summary aria-label="{jl}">{ik('glob')}<span>{kod}</span></summary><div>{jez}</div></details>
</header>
<main class="papir pravila">
  <h1>{t(V['h'])}</h1>
  <p class="od">{t(V['od'])}</p>
  <p class="demo">{t(V['demo'])}</p>
  {''.join(f'<section><h2>{t(a)}</h2><div>{t(b)}</div></section>' for a,b in V['d'])}
</main>
</body>
</html>
''')
