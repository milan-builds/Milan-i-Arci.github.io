// snima sličice sajtova za glavne strane: node slicice.js [slug,slug|sve] [en,hu,...]  (server na localhost:8123) -> img/<jezik>/<ime>.webp (preko PNG u /tmp/w/sl)
const {chromium}=require('playwright'),fs=require('fs');
const IME={gromko:'glasno',tropa:'staza',zaryad:'legacy'},LOK='palma,lipa,polok,brica,etar,gromko,giftic,hederica,ruza,juca,tropa,zaryad,nebo,kvadrat'.split(','),ADV='miskov,budovalcev,mitrovic,joza,jacimovic,petricevic,stambolic,vasojevic,stanic,bukonja'.split(',');
(async()=>{const b=await chromium.launch();const a=process.argv[2]||'sve',S=a==='sve'?[...LOK,...ADV]:a.split(','),L=(process.argv[3]||'en,hu,de,ru,sk,ro').split(',');
for(const s of S){const adv=ADV.includes(s),w=adv?450:600;const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:w/390,isMobile:true,hasTouch:true,timezoneId:'Europe/Belgrade',reducedMotion:s==='etar'?'no-preference':'reduce'});
for(const l of L){const p=await c.newPage();await p.clock.setFixedTime(new Date('2026-12-23T12:00:00+01:00'));await p.goto('http://localhost:8123/radovi/'+s+'/?lang='+l,{waitUntil:'load'});
await p.addStyleTag({content:'.jezik{width:0!important;min-width:0!important;height:0!important;overflow:hidden!important;visibility:hidden!important}#mia-back,#intro{display:none!important}*{scrollbar-width:none}'});
await p.evaluate(s=>{const f=document.body.firstElementChild;if(f&&/position:relative;z-index:2147483000/.test(f.getAttribute('style')||''))f.remove();
document.querySelectorAll('body *').forEach(e=>{if(getComputedStyle(e).position==='fixed'&&/Milan|Милан/.test(e.textContent)&&e.textContent.length<80)e.remove()});const h=document.querySelector('header');dispatchEvent(new Event('resize'))},s);
await p.waitForTimeout(s==='etar'?5000:1200);
if(s==='lipa'||s==='brica'){await p.evaluate(s=>{const e=document.querySelector('#book');if(!e)throw Error('nema sekcije '+s);const h=document.querySelector('header').offsetHeight;scrollTo({top:e.getBoundingClientRect().top+scrollY-(s==='lipa'?h-10:h-10),behavior:'instant'})},s);await p.waitForTimeout(900)}
if(s==='nebo'){await p.evaluate(()=>{const e=document.querySelector('main section')||document.querySelector('section');scrollTo({top:e.offsetTop+(e.offsetHeight-innerHeight)*.40,behavior:'instant'})});await p.waitForTimeout(1500)}
fs.mkdirSync('/tmp/w/sl/'+l,{recursive:true});await p.screenshot({path:'/tmp/w/sl/'+l+'/'+(IME[s]||s)+'.png'});await p.close()}await c.close()}await b.close()})()
