import json,glob,re,os,sys
sys.path.insert(0,'/home/user/prevod')
from meki import red
R='/home/user/Milan-i-Arci.github.io/radovi/'
os.chdir('/home/user/prevod')
POOL=json.load(open('pool2.json'))
T={};S={}
for f in sorted(glob.glob('t2/*.txt')):
  for l in open(f):
    l=l.rstrip('\n')
    if not l.strip(): continue
    a=l.split('|');assert len(a)==7,l
    if a[0][0]=='=': S[a[0][1:]]=a[1:]
    else: T[POOL[int(a[0])]['k']]=a[1:]
def dod(s):
  for l in s.strip().split('\n'):
    a=l.split('|');assert len(a)==7,l;S.setdefault(a[0],a[1:])
dod('''Ponedeljak|Monday|Hétfő|Montag|Понедельник|Pondelok|Luni
Utorak|Tuesday|Kedd|Dienstag|Вторник|Utorok|Marți
Sreda|Wednesday|Szerda|Mittwoch|Среда|Streda|Miercuri
Četvrtak|Thursday|Csütörtök|Donnerstag|Четверг|Štvrtok|Joi
Petak|Friday|Péntek|Freitag|Пятница|Piatok|Vineri
Subota|Saturday|Szombat|Samstag|Суббота|Sobota|Sâmbătă
Nedelja|Sunday|Vasárnap|Sonntag|Воскресенье|Nedeľa|Duminică
Pon – Pet|Mon – Fri|H – P|Mo – Fr|Пн – Пт|Po – Pi|Lun – Vin
Ponedeljak – petak|Monday – Friday|Hétfő – péntek|Montag – Freitag|Понедельник – пятница|Pondelok – piatok|Luni – vineri
Ponedeljak–petak|Monday–Friday|Hétfő–péntek|Montag–Freitag|Понедельник–пятница|Pondelok–piatok|Luni–vineri
Ponedeljak – subota|Monday – Saturday|Hétfő – szombat|Montag – Samstag|Понедельник – суббота|Pondelok – sobota|Luni – sâmbătă
Danas|Today|Ma|Heute|Сегодня|Dnes|Azi
danas|today|ma|heute|сегодня|dnes|azi
Sutra|Tomorrow|Holnap|Morgen|Завтра|Zajtra|Mâine
sutra|tomorrow|holnap|morgen|завтра|zajtra|mâine
Sombor|Sombor|Zombor|Sombor|Сомбор|Sombor|Sombor
Novi Sad|Novi Sad|Újvidék|Novi Sad|Нови-Сад|Nový Sad|Novi Sad
Beograd|Belgrade|Belgrád|Belgrad|Белград|Belehrad|Belgrad
Demo projekat|Demo project|Bemutató projekt|Demo-Projekt|Демопроект|Ukážkový projekt|Proiect demonstrativ
dizajn: *|design: *|dizájn: *|Design: *|дизайн: *|dizajn: *|design: *
Ime|Name|Név|Name|Имя|Meno|Nume
Telefon|Phone|Telefon|Telefon|Телефон|Telefón|Telefon
Početna|Home|Kezdőlap|Startseite|Главная|Domov|Acasă
Kontakt|Contact|Kapcsolat|Kontakt|Контакты|Kontakt|Contact
Radno vreme|Opening hours|Nyitvatartás|Öffnungszeiten|Часы работы|Otváracie hodiny|Program
Adresa|Address|Cím|Adresse|Адрес|Adresa|Adresă
Meni|Menu|Menü|Menü|Меню|Menu|Meniu
Cene|Prices|Árak|Preise|Цены|Ceny|Prețuri''')
DAN=[('pon','Mon','H','Mo','Пн','Po','Lun'),('uto','Tue','K','Di','Вт','Ut','Mar'),('sre','Wed','Sze','Mi','Ср','St','Mie'),('čet','Thu','Cs','Do','Чт','Št','Joi'),('pet','Fri','P','Fr','Пт','Pi','Vin'),('sub','Sat','Szo','Sa','Сб','So','Sâm'),('ned','Sun','V','So','Вс','Ne','Dum')]
for d in DAN:
  for k in(d[0],d[0].capitalize()): S.setdefault(k,list(d[1:]))
MES=[('jan','Jan','jan.','Jan.','янв.','jan.','ian.'),('feb','Feb','febr.','Feb.','февр.','feb.','feb.'),('mar','Mar','márc.','März','марта','mar.','mart.'),('apr','Apr','ápr.','Apr.','апр.','apr.','apr.'),('maj','May','máj.','Mai','мая','mája','mai'),('jun','Jun','jún.','Juni','июня','júna','iun.'),('jul','Jul','júl.','Juli','июля','júla','iul.'),('avg','Aug','aug.','Aug.','авг.','aug.','aug.'),('sep','Sep','szept.','Sept.','сент.','sept.','sept.'),('okt','Oct','okt.','Okt.','окт.','okt.','oct.'),('nov','Nov','nov.','Nov.','нояб.','nov.','nov.'),('dec','Dec','dec.','Dez.','дек.','dec.','dec.')]
for m in MES:
  v=[f'# {m[1]}',f'{m[2]} #.',f'#. {m[3]}',f'# {m[4]}',f'#. {m[5]}',f'# {m[6]}']
  for k in(f'# {m[0]}',f'#. {m[0]}',f'#. {m[0]}.'): S.setdefault(k,v)
  S.setdefault(m[0],list(m[1:]))
for a in [('januar','January','január','Januar','января','januára','ianuarie'),('februar','February','február','Februar','февраля','februára','februarie'),('mart','March','március','März','марта','marca','martie'),('april','April','április','April','апреля','apríla','aprilie'),('maj','May','május','Mai','мая','mája','mai'),('jun','June','június','Juni','июня','júna','iunie'),('jul','July','július','Juli','июля','júla','iulie'),('avgust','August','augusztus','August','августа','augusta','august'),('septembar','September','szeptember','September','сентября','septembra','septembrie'),('oktobar','October','október','Oktober','октября','októbra','octombrie'),('novembar','November','november','November','ноября','novembra','noiembrie'),('decembar','December','december','Dezember','декабря','decembra','decembrie')]:
  S['#. '+a[0]]=[f'# {a[1]}',f'{a[2]} #.',f'#. {a[3]}',f'# {a[4]}',f'#. {a[5]}',f'# {a[6]}']
for a in 'Ponedeljak Utorak Sreda Četvrtak Petak Subota Nedelja'.split():
  v=S[a];S[a.lower()]=[v[0],v[1].lower(),v[2],v[3].lower(),v[4].lower(),v[5].lower()]
def izvor(s):
  t=''
  for f in glob.glob(R+s+'/*.html')+glob.glob(R+s+'/*.js'):
    if not f.endswith('prevodi.js'): t+=open(f).read()
  return re.sub(r'\s+',' ',t.replace('\\u','\\u'))
UV={'Dan #','#%','* × #'}
DATUM={'etar':[k for k in S if re.match(r'#\. [a-z]{3,}$',k) or k in 'ponedeljak utorak sreda četvrtak petak subota nedelja'.split()]}
DATUM['juca']=DATUM['hederica']=DATUM['etar'];sajt=['']
def treba(k,t):
  if k in('Danas','Sutra','danas','sutra') or k in DATUM.get(sajt[0],()): return True
  if '#' not in k and '*' not in k: return k.lower() in t.lower()
  return all(x.lower() in R_[0] for x in re.findall(r'[^\W\d_]{2,}',k))
R_=[set()]
def gradi(s):
  sajt[0]=s
  d={}
  for e in json.load(open(s+'.json')):
    k=e['k']
    if k in T: d[k]=T[k]
    elif k in S: d[k]=S[k]
  t=izvor(s);R_[0]=set(re.findall(r'[^\W\d_]{2,}',t.lower()))
  for k,v in sorted(S.items(),key=lambda x:-len(x[0])):
    if k not in d and treba(k,t): d[k]=v
  z=[k for k in d if '*' in k];z.sort(key=lambda k:-len(k))   # određeniji obrasci pre opštih
  d={**{k:v for k,v in d.items() if '*' not in k},**{k:d[k] for k in z}}
  o='/* Prevodi za ovaj sajt: "srpski tekst":[engleski, mađarski, nemački, ruski, slovački, rumunski].\n   Kad se menja srpski tekst na strani, promeniti ga i ovde. # menja bilo koji broj, * bilo koji tekst. */\nwindow.PREVODI={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(red(v),ensure_ascii=False,separators=(',',':')) for k,v in d.items())+'\n};\n'
  open(R+s+'/prevodi.js','w').write(o);print(s,len(d),len(o)//1024,'KB')
if __name__=='__main__':
  for s in sys.argv[1:] or 'palma lipa polok brica etar gromko giftic hederica ruza juca tropa zaryad nebo kvadrat'.split(): gradi(s)
