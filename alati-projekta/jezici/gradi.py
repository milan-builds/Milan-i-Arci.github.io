import json,glob,re,os,sys
sys.path.insert(0,'/home/user/prevod')
from meki import red
R='/home/user/Milan-i-Arci.github.io/radovi/'
os.chdir('/home/user/prevod')
P=json.load(open('adv_pool.json'));T={}
for f in sorted(glob.glob('t/adv*.txt')):
  for l in open(f):
    if l.strip():
      a=l.rstrip('\n').split('|')
      assert len(a)==7,l
      i=int(a[0]);T[i]=[a[1] or P[i]['en']]+a[2:]
ix={e['k']:i for i,e in enumerate(P)}
# dani: (en, hu, de, ru, sk, ro)
D={'nedelju':('on Sunday','vasárnap','am Sonntag','в воскресенье','v nedeľu','duminică'),
'ponedeljak':('on Monday','hétfőn','am Montag','в понедельник','v pondelok','luni'),
'utorak':('on Tuesday','kedden','am Dienstag','во вторник','v utorok','marți'),
'sredu':('on Wednesday','szerdán','am Mittwoch','в среду','v stredu','miercuri'),
'četvrtak':('on Thursday','csütörtökön','am Donnerstag','в четверг','vo štvrtok','joi'),
'petak':('on Friday','pénteken','am Freitag','в пятницу','v piatok','vineri'),
'subotu':('on Saturday','szombaton','am Samstag','в субботу','v sobotu','sâmbătă')}
SU=('tomorrow','holnap','morgen','завтра','zajtra','mâine');DA=('today','ma','heute','сегодня','dnes','astăzi')
def st(o,z,g):  # otvoreno, zatvoreno (sa {} za dan), glagol
  r={}
  r[o[0]]=o[1]
  r[z[0]+' u #']=[re.sub(r' ?\{\}','',x) for x in z[1]]
  for sr,t in [('danas',DA),('sutra',SU)]+[('u '+k,v) for k,v in D.items()]:
    r[z[0]+' '+sr+' u #']=[x.replace('{}',y) for x,y in zip(z[1],t)]
  return r
KZ=['The office is closed now, opens {} at #','Az iroda most zárva van, nyitás {} #-kor','Die Kanzlei ist jetzt geschlossen, öffnet {} um #','Бюро сейчас закрыто, откроется {} в #','Kancelária je teraz zatvorená, otvára {} o #','Cabinetul este închis acum, se deschide {} la #']
KO=['The office is open now, until #','Az iroda most nyitva van, #-ig','Die Kanzlei ist jetzt geöffnet, bis #','Бюро сейчас открыто, до #','Kancelária je teraz otvorená, do #','Cabinetul este deschis acum, până la #']
SZ=['Closed now, opens {} at #','Most zárva, nyitás {} #-kor','Jetzt geschlossen, öffnet {} um #','Сейчас закрыто, откроется {} в #','Teraz zatvorené, otvára {} o #','Acum închis, se deschide {} la #']
SO=['Open now, until #','Most nyitva, #-ig','Jetzt geöffnet, bis #','Сейчас открыто, до #','Teraz otvorené, do #','Acum deschis, până la #']
kan=st(('Kancelarija je sada otvorena, do #',KO),('Kancelarija je sada zatvorena, otvara se',KZ),0)
STAT={'miskov':st(('Kancelarija je sada otvorena, do #',KO),('Kancelarija je sada zatvorena, otvaramo',KZ),0),
'mitrovic':st(('Sada otvoreno, do #',SO),('Sada zatvoreno, otvara se',SZ),0),
'budovalcev':st(('Sada otvoreno, do #',SO),('Zatvoreno, otvara se',[x.replace('Closed now','Closed').replace('Most zárva','Zárva').replace('Jetzt geschlossen','Geschlossen').replace('Сейчас закрыто','Закрыто').replace('Teraz zatvorené','Zatvorené').replace('Acum închis','Închis') for x in SZ]),0)}
for s in 'miskov mitrovic budovalcev stanic bukonja vasojevic stambolic petricevic jacimovic joza'.split():
  d={}
  for e in json.load(open(s+'.json')):
    i=ix[e['k']]
    if i in T: d[e['k']]=T[i]
  d.update(STAT.get(s,kan) if s not in('vasojevic','stambolic') else {})
  if s=='miskov': d['Pon, sre, pet 08–16 · Uto, čet 08–12 i 17–20']=['Mon, Wed, Fri 08–16 · Tue, Thu 08–12 and 17–20','H, Sze, P 8–16 · K, Cs 8–12 és 17–20','Mo, Mi, Fr 8–16 · Di, Do 8–12 und 17–20','Пн, Ср, Пт 8–16 · Вт, Чт 8–12 и 17–20','Po, St, Pi 8–16 · Ut, Št 8–12 a 17–20','Lun, Mie, Vin 8–16 · Mar, Joi 8–12 și 17–20']
  if s=='mitrovic': d['Radno vreme']=['Office hours','Nyitvatartás','Öffnungszeiten','Часы работы','Otváracie hodiny','Program de lucru']
  if s=='joza':
    d['Srpski']=d['srpski']=['English','Magyar','Deutsch','Русский','Slovenčina','Română']
    for k in d:
      if k.endswith(' ·'): d[k]=[d[k][0],d[k][1].replace(' ·','')]+d[k][2:]
    d['· Subotica /'][1]='· Szabadka'
  o='/* Prevodi za ovaj sajt: "srpski tekst":[engleski, mađarski, nemački, ruski, slovački, rumunski].\n   Kad se menja srpski tekst na strani, promeniti ga i ovde. # menja bilo koji broj. */\nwindow.PREVODI={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(red(v),ensure_ascii=False,separators=(',',':')) for k,v in d.items())+'\n};\n'
  open(R+s+'/prevodi.js','w').write(o);print(s,len(d),len(o)//1024,'KB')
