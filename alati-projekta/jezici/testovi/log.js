// provera pravila: glavna strana -> svi sajtovi; sajt -> samo on
const {chromium}=require('playwright');const B=process.argv[2]||'http://localhost:8123/';(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1280,height:850}});const p=await c.newPage();
await p.route(/google\.com|fonts\./,r=>r.abort());const er=[];p.on('pageerror',e=>er.push(e.message));let ok=1;
const go=async u=>{await p.goto(B+u,{waitUntil:'load'});await p.waitForTimeout(500)};
const L=()=>p.evaluate(()=>document.documentElement.lang+' '+document.documentElement.getAttribute('data-valuta-sada'));
const pick=async(x)=>{await p.click('[data-jezik] button.jezik__b');await p.click(`[data-jezik] li[data-x="${x}"]`);await p.waitForTimeout(300)};
const T=async(n,e)=>{const g=(await L()).split(' ')[0];if(g!==e)ok=0;console.log(g===e?'OK ':'LOŠE',n,g,g===e?'':'treba '+e)};
const S=(process.argv[3]||'radovi/joza/,radovi/stanic/').split(',');
await go('');await T('početna na početku','sr-Latn');await pick('en');await T('početna posle izbora','en');
await go(S[0]);await T('sajt 1 prati','en');await go(S[1]);await T('sajt 2 prati','en');await go('advokati/');await T('/advokati/ prati','en');
await go(S[1]);await pick('sr');await T('sajt 2 vraćen na srpski','sr-Latn');await p.reload();await p.waitForTimeout(400);await T('sajt 2 posle osvežavanja','sr-Latn');
await go(S[0]);await T('sajt 1 i dalje','en');await go('');await T('početna i dalje','en');
await go('advokati/');await pick('hu');await go(S[1]);await T('novi izbor na glavnoj važi i za sajt 2','hu');await go('');await T('početna','hu');
if(S[0]=='radovi/joza/'){for(const [u,l] of [['radovi/joza/hu/','hu'],['radovi/joza/en/','en'],['radovi/joza/#cyr','sr-Cyrl'],['radovi/budovalcev/en/index.html','en'],['radovi/jacimovic/en/#kontakt','en']]){await p.goto('about:blank');await go(u);await p.waitForTimeout(500);await T('stari link '+u+' -> '+p.url().replace(B,''),l)}
await go('');await T('početna posle starih linkova','hu')}
console.log(ok&&!er.length?'SVE U REDU':'IMA GREŠAKA',er);await b.close()})()
