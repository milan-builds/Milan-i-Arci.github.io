const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const R='file:///home/user/Milan-i-Arci.github.io/radovi/tri-bodosa-pro/',T='/tmp/w/t/';
const P=['index','meni','o-nama','galerija','kontakt','en/index','en/menu','en/about','en/gallery','en/contact','hu/index','hu/etlap','hu/rolunk','hu/galeria','hu/kapcsolat'];
const lose=new Set();
const c=await b.newContext();await c.addInitScript(()=>{window.__otv=[];HTMLAnchorElement.prototype.click=function(){window.__otv.push(this.href)}});
const p=await c.newPage();p.on('pageerror',e=>console.log('GRESKA',p.url(),e.message));p.on('requestfailed',r=>console.log('PAO',r.url()));
for(const cir of [0,1])for(const s of P){if(cir&&s.includes('/'))continue;for(const w of [320,390,768,900,1024,1130,1280]){await p.setViewportSize({width:w,height:800});await p.goto(R+s+'.html'+(cir?'':''));
 if(cir){await p.evaluate(()=>localStorage.setItem('tri-bodosa:pismo','cir'));await p.reload()}
 const o=await p.evaluate(()=>{const W=innerWidth,r=[];if(document.documentElement.scrollWidth>W)r.push('SIRINA '+document.documentElement.scrollWidth);
 document.querySelectorAll('.vrh>*,.vrh a,.dugme,h1,h2,h3,.traka *,.sati div,.red,label').forEach(e=>{if(!e.offsetParent||e.closest('#nav:not(.otvoren)')&&W<1121||e.closest('.cipovi,.filteri'))return;const q=e.getBoundingClientRect();if(q.width&&(q.right>W+1||q.left<-1||e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline'))r.push(e.className+'|'+e.textContent.trim().slice(0,30))});
 const v=document.querySelector('.vrh').getBoundingClientRect();if(v.height>64)r.push('zaglavlje '+v.height);return r});if(o.length)console.log(cir?'cir':'',s,w,o.join(' ; '))}}
await p.evaluate(()=>localStorage.clear());
// forma
for(const [s,q] of [['kontakt','?kutak=basta'],['en/contact','?povod=proslava'],['hu/kapcsolat','']]){await p.setViewportSize({width:1280,height:900});await p.goto(R+s+'.html'+q);
 await p.click('button[value=viber]');console.log(s,await p.$$eval('.greska:not([hidden])',e=>e.map(x=>x.textContent)));
 await p.fill('[name=ime]','Ana Test');await p.fill('[name=tel]','060 123 4567');await p.fill('[name=datum]','2026-12-27');
 const op=await p.$$eval('[name=vreme] option',o=>o.map(x=>x.value).join(','));
 await p.selectOption('[name=vreme]','22:00').catch(()=>console.log('nema 22:00',op));await p.click('button[value=mejl]');console.log('ned 22h',await p.$$eval('.greska:not([hidden])',e=>e.map(x=>x.textContent)));
 if(s=='kontakt')await p.screenshot({path:T+'f1.png'});
 await p.selectOption('[name=vreme]','19:00');await p.click('button[value=viber]');await p.click('button[value=mejl]');console.log(await p.textContent('pre'));console.log(await p.evaluate(()=>window.__otv.map(x=>x.slice(0,110))));await p.waitForTimeout(700);
 if(s=='kontakt')await p.screenshot({path:T+'f2.png'})}
// ostalo
await p.setViewportSize({width:1280,height:800});await p.goto(R+'o-nama.html');await p.evaluate(()=>document.querySelector('.dodjite').scrollIntoView());await p.waitForTimeout(700);await p.screenshot({path:T+'f3.png'});
await p.evaluate(()=>{const d=document.querySelector('.k3');scrollTo(0,document.querySelector('.dan').offsetTop+1700)});await p.waitForTimeout(500);await p.screenshot({path:T+'f4.png'});
await p.goto(R+'galerija.html');await p.click('[data-filter]:nth-child(3)');await p.waitForTimeout(300);console.log('filter',await p.$$eval('.galerija li:not([hidden])',e=>e.length));await p.click('.galerija li:not([hidden]) button');await p.keyboard.press('ArrowRight');await p.waitForTimeout(900);await p.screenshot({path:T+'f5.png'});
await p.keyboard.press('Escape');await p.click('.jez summary');await p.waitForTimeout(300);await p.screenshot({path:T+'f6.png'});
await p.setViewportSize({width:390,height:780});await p.goto(R+'hu/index.html');await p.click('.burger');await p.waitForTimeout(2600);await p.screenshot({path:T+'f7.png'});
await p.goto(R+'galerija.html');await p.click('.galerija button');await p.waitForTimeout(800);await p.screenshot({path:T+'f8.png'});
await b.close()})()
