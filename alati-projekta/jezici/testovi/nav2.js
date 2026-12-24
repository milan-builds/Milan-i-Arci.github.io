const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const s of (process.argv[2]||'lipa,brica,polok,gromko,tropa,kvadrat,etar,giftic,hederica,ruza,juca,zaryad,nebo,palma').split(','))for(const l of ['sr','en','hu','de','ru','sk','ro']){
 const c=await b.newContext();await c.addInitScript(l=>{if(window!==top)return;localStorage['jezik:'+location.pathname.split('/')[2]]=JSON.stringify({x:l,v:''})},l);
 const p=await c.newPage();if(!process.env.F)await p.route(/^https?:..(?!localhost)/,r=>r.abort());let o=[];await p.setViewportSize({width:1400,height:800});await p.goto('http://localhost:8123/radovi/'+s+'/');await p.waitForTimeout(500);
 for(const w of [390,360,320,768,870,930,990,1070,1110,1180,1280,1366]){await p.setViewportSize({width:w,height:800});await p.waitForTimeout(30);
 const r=await p.evaluate(()=>{const h=document.querySelector('header#nav,.hdr__bar,header .in,header nav.mx-auto,header .wrap');const cs=getComputedStyle(h);const R=h.getBoundingClientRect().right-parseFloat(cs.paddingRight);let m=0;h.querySelectorAll('a,button').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&!e.closest('.jezik__p')){m=Math.max(m,q.right)}});
  let pre=0;const v=[...h.children].filter(e=>e.offsetWidth&&getComputedStyle(e).position!=='absolute').map(e=>e.getBoundingClientRect()).sort((a,b)=>a.left-b.left);for(let i=1;i<v.length;i++)pre=Math.max(pre,v[i-1].right-v[i].left);
  return [Math.round(m-R),Math.round(pre),document.documentElement.scrollWidth-innerWidth,Math.round(h.offsetHeight)]});
 if(r[0]>1||r[1]>1||r[2]>0||r[3]>90)o.push(w+':'+r)}
 if(o.length)console.log(s,l,o.join(' | '));await c.close()}await b.close()})()
