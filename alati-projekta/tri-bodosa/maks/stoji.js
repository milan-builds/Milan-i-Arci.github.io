// posle svakog zaustavljanja skrola prelaz mora da se završi, i natpis mora da odgovara jelu
const {chromium}=require('playwright');(async()=>{const srv=require('child_process').spawn('python3',['-m','http.server','8137','-d','sajt'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,700));const b=await chromium.launch();let lose=0;
for(const [n,o] of [['laptop',{viewport:{width:1920,height:897}}],['telefon',{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:2}]]){const p=await b.newPage(o);p.on('pageerror',e=>{lose++;console.log('JS',String(e))});await p.goto('http://127.0.0.1:8137/');await p.waitForTimeout(4500);
const st=()=>p.evaluate(()=>({p:+TBS.st.p.toFixed(3),s:TBS.st.s,x:TBS.st.x&&+TBS.st.x.t.toFixed(2),tu:[document.querySelector('[data-naslov]'),...document.querySelectorAll('[data-korak]')].map(e=>+e.classList.contains('tu')).join('')}));
const H=o.viewport.height;let broj=0;
const prov=async(ime)=>{await p.waitForTimeout(1900);const r=await st();broj++;const ok=r.x===null&&r.tu.indexOf('1')===r.s&&r.tu.split('1').length===2;if(!ok){lose++;console.log(n,ime,'LOSE',JSON.stringify(r))}return r};
const skrol=async(d,ime)=>{if(n==='laptop')await p.mouse.wheel(0,d);else await p.evaluate(d=>scrollBy({top:d,behavior:'smooth'}),d);return prov(ime)};
await p.mouse.move(600,450).catch(()=>{});let put=[];for(let i=0;i<26;i++)put.push((await skrol(H*.12,'dole'+i)).s);for(let i=0;i<26;i++)put.push((await skrol(-H*.12,'gore'+i)).s);
console.log(n,'put',put.join(''));
// promena smera usred prelaza
for(let i=0;i<4;i++){n==='laptop'?await p.mouse.wheel(0,H*.5):await p.evaluate(d=>scrollBy(0,d),H*.5);await p.waitForTimeout(500);n==='laptop'?await p.mouse.wheel(0,-H*.4):await p.evaluate(d=>scrollBy(0,d),-H*.4);await prov('obrt'+i)}
// brzo do kraja i nazad
await p.evaluate(()=>scrollTo(0,0));await prov('vrh');
// slike prelaza u vremenu
const okini=async(k,ime)=>{await p.evaluate(k=>{const u=document.querySelector('[data-ulaz]');scrollTo({top:(u.offsetHeight-2*innerHeight)*k,behavior:'instant'})},k);const t0=Date.now();const L=[];for(let i=0;i<9;i++){await p.screenshot({path:`/tmp/w/t/${n}-${ime}-${i}.jpg`,type:'jpeg',quality:75});L.push(Date.now()-t0);await p.waitForTimeout(90)}await prov(ime);return L.join(' ')};
console.log(n,await okini(.12,'v'),'|',await okini(.42,'p'),'|',await okini(.72,'s'),'|',await okini(.60,'nazad'));
console.log(n,'provera',broj);
// tečnost
const r=await p.evaluate(async()=>{const u=document.querySelector('[data-ulaz]'),D=u.offsetHeight-2*innerHeight,d=[];scrollTo({top:0,behavior:'instant'});await new Promise(r=>setTimeout(r,2500));let a=performance.now(),t0=a;while(a-t0<6000){const t=await new Promise(requestAnimationFrame);d.push(t-a);a=t;scrollTo({top:D*Math.min(1,(a-t0)/5500),behavior:'instant'})}d.sort((x,y)=>x-y);return [d.length,d[d.length>>1],d[d.length*.95|0],d[d.length-1]].map(x=>+x.toFixed(1))});console.log(n,'kadrova, medijana, p95, najduži',r);await p.close()}
console.log('LOSE',lose);await b.close();srv.kill()})()
