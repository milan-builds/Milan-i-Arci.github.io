// node film.js usko(0/1) nacin od do korak  -> kadrovi/  ; proba: PROBA=1
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const us=+process.argv[2],mode=+process.argv[3],od=+process.argv[4],dо=+process.argv[5],kor=+process.argv[6]||1,N=32;
const PAR=[['corba','corba'],['corba','biftek'],['biftek','krempita']],IME='vps';
(async()=>{const s=http.createServer((q,r)=>{const f=path.join(__dirname,q.url.split('?')[0]);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('html')?'text/html':'image/jpeg'});r.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.log(String(e)));
await p.goto('http://localhost:'+s.address().port+'/film.html');const t=await p.title();if(t)console.log(t);
fs.mkdirSync('kadrovi',{recursive:true});const [W,H]=us?[800,1600]:[1920,982];
if(mode===9){for(const n of['corba','biftek','krempita']){const d=await p.evaluate(a=>kadar(...a),[us?1200:2560,us?2400:1309,us,n,n,9,0,us?.8:.82,1.25]);fs.writeFileSync(`kadrovi/${n}${us?'-m':''}.webp`,Buffer.from(d,'base64'));}}
else for(let i=od;i<=dо;i+=kor){const d=await p.evaluate(a=>kadar(...a),[W,H,us,...PAR[mode],mode,(i+1)/(N+1),.96,us?1.6:1.5]);fs.writeFileSync(`kadrovi/${us?'m':''}${IME[mode]}${String(i).padStart(2,'0')}.webp`,Buffer.from(d,'base64'));}
await b.close();s.close()})();
