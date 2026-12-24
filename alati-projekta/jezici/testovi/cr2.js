// klikće sve po strani i skuplja neprevedene tekstove
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,paths,W='1280',L='en']=process.argv;const b=await chromium.launch();
for(const pa of paths.split(',')){const c=await b.newContext({viewport:{width:+W,height:900},reducedMotion:'reduce'});const p=await c.newPage();const err=[];p.on('pageerror',e=>err.push(e.message.slice(0,150)));
p.on('response',r=>{if(r.status()==404&&r.url().includes('8123'))err.push('404 '+r.url())});
await p.route(/^https?:\/\/(?!localhost)/,r=>r.abort());
await p.addInitScript(([l])=>{if(window!==top)return;window.__f={};window.JZ_FALI=k=>{window.__f[k]=1};localStorage.setItem('jezik',l);localStorage.setItem('jezik_v','1')},[L]);
await p.goto('http://localhost:8123/radovi/'+pa,{waitUntil:'load'});await p.waitForTimeout(1800);
await p.evaluate(async()=>{const s=ms=>new Promise(r=>setTimeout(r,ms));
 window.open=()=>null;document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a');if(a&&!((a.getAttribute('href')||'').startsWith('#')))e.preventDefault()},true);document.addEventListener('submit',e=>e.preventDefault());
 for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await s(60)}
 const sve=()=>[...document.querySelectorAll('button,[role=button],[role=tab],input[type=radio],input[type=checkbox],select,summary,label,.pt')].filter(e=>!e.closest('.jezik')&&!e.closest('#mia-back'));
 const klik=async(n)=>{const v=new Set();for(let i=0;i<n;i++){const e=sve().find(x=>!v.has(x)&&x.offsetParent!==null);if(!e)break;v.add(e);
  if(e.nodeName=='SELECT'){for(const o of e.options){e.value=o.value;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));await s(5)}}else (e.click?e.click():e.dispatchEvent(new MouseEvent("click",{bubbles:true})));await s(12)}};
 // prazni obrasci -> poruke o grešci
 document.querySelectorAll('form button[type=submit],form button:not([type])').forEach(b=>b.click());await s(100);
 await klik(260);
 document.querySelectorAll('input[type=range]').forEach(i=>{for(const v of [i.min,i.max]){i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))}});
 document.querySelectorAll('input:not([type=range]):not([type=radio]):not([type=checkbox]):not([type=date]),textarea').forEach(i=>{i.value=i.type=='tel'||/tel|phone/i.test(i.id+i.name)?'0601234567':i.type=='number'?'180':'Ana';i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))});
 document.querySelectorAll('input[type=date]').forEach(i=>{i.value='2027-01-12';i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}))});await s(100);
 await klik(260);await s(800)}).catch(e=>err.push('eval '+e.message.slice(0,120)));
const f=await p.evaluate(()=>Object.keys(window.__f||{})).catch(()=>[]);
console.log('## '+pa,err.length?JSON.stringify([...new Set(err)]):'',await p.evaluate(()=>document.querySelectorAll('.jezik__b').length).catch(()=>'?'));console.log(f.map(x=>x.slice(0,230)).join('\n'));await c.close()}await b.close()})()
