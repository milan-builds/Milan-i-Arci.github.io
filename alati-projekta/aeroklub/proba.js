// node proba.js <url sajta kluba> <folder za slike>
const {chromium}=require('playwright');const [,,url,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});let bad=0;
for(const [n,o] of [['telefon',{viewport:{width:390,height:844},isMobile:true,hasTouch:true}],['laptop',{viewport:{width:1440,height:900}}]]){
 const c=await b.newContext({...o,deviceScaleFactor:1,ignoreHTTPSErrors:false}),p=await c.newPage();const err=[],net=[];
 p.on('pageerror',e=>err.push('JS '+e.message));p.on('console',m=>m.type()=='error'&&err.push('CON '+m.text()));
 p.on('requestfailed',r=>net.push(r.url().slice(0,110)+' '+r.failure().errorText));p.on('response',r=>r.status()>=400&&net.push(r.status()+' '+r.url()));
 await p.goto(url,{waitUntil:'load'});await p.waitForTimeout(1500);await p.screenshot({path:`${out}/${n}-vrh.jpg`,type:'jpeg'});
 const ow=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 const wx=await p.evaluate(()=>['wxVerdict','wxW','wxT'].map(i=>document.getElementById(i).textContent));
 await p.evaluate(()=>document.getElementById('exCv').scrollIntoView({block:'center',behavior:'instant'}));await p.waitForTimeout(2500);
 const ink=id=>p.evaluate(id=>{const c=document.getElementById(id),t=document.createElement('canvas');t.width=t.height=64;const x=t.getContext('2d');x.drawImage(c,0,0,64,64);const d=x.getImageData(0,0,64,64).data;const s=new Set;for(let i=0;i<d.length;i+=4)s.add(d[i]+','+d[i+1]+','+d[i+2]+','+d[i+3]);return s.size},id);
 const tabs=p.locator('#exList [role=tab]'),k=await tabs.count(),mod=[];
 for(let i=0;i<k;i++){await tabs.nth(i).evaluate(e=>e.click());await p.waitForTimeout(700);mod.push(await ink('exCv'))}
 await p.screenshot({path:`${out}/${n}-3d.jpg`,type:'jpeg'});
 await p.evaluate(()=>document.getElementById('game').scrollIntoView({block:'center',behavior:'instant'}));await p.waitForTimeout(9000);
 const bx=await p.locator('#game').boundingBox();const g0=await p.textContent('#gMsg');
 await p.screenshot({path:`${out}/${n}-igra0.jpg`,type:'jpeg'});
 let flew=null;for(const [fx,fy] of [[.12,.6],[.2,.6],[.15,.7],[.25,.7],[.3,.65],[.2,.5]]){
  await p.mouse.move(bx.x+bx.width*fx,bx.y+bx.height*fy);await p.mouse.down();await p.mouse.move(bx.x+bx.width*fx-60,bx.y+bx.height*fy+45,{steps:8});await p.mouse.up();await p.waitForTimeout(1500);
  const t=await p.textContent('#gMsg');if(t!==g0){flew=t;break}}
 await p.waitForTimeout(1500);await p.screenshot({path:`${out}/${n}-igra.jpg`,type:'jpeg'});
 console.log(n,JSON.stringify({prelivanje:ow,prognoza:wx,modeli:mod,igra:[g0,flew,await p.textContent('#gLeft')],err,net:[...new Set(net)]},null,1));if(err.length||ow>0)bad=1;await c.close()}
await b.close();process.exit(bad)})()
