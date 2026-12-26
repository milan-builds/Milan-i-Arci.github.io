/* Juca Optika, Pro */
(function () {
  var H = document.documentElement, mirno = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, k) { return (k || document).querySelector(s); }
  function $$(s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); }

  /* --- Radno vreme po satu u Somboru, u minutima od ponoći. 0 = nedelja */
  var RADNI = [[510, 780], [1020, 1140]], SATI = { 0: [], 1: RADNI, 2: RADNI, 3: RADNI, 4: RADNI, 5: RADNI, 6: [[540, 720]] };
  var DANI = ['nedelja', 'ponedeljak', 'utorak', 'sreda', 'četvrtak', 'petak', 'subota'];
  function hm(m) { return ('0' + Math.floor(m / 60)).slice(-2) + ':' + ('0' + m % 60).slice(-2); }
  function sada() {
    var d = {};
    new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Belgrade', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
      .formatToParts(new Date()).forEach(function (x) { d[x.type] = x.value; });
    return { dan: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(d.weekday), min: +d.hour * 60 + +d.minute };
  }
  var bilo = '';
  function osvezi() {
    var t = sada(), s, otv = SATI[t.dan].filter(function (x) { return t.min >= x[0] && t.min < x[1]; })[0];
    if (otv) s = 'Otvoreno sada · zatvaramo u ' + hm(otv[1]);
    else {
      var sled = SATI[t.dan].filter(function (x) { return t.min < x[0]; })[0];
      if (sled) s = 'Zatvoreno · otvaramo danas u ' + hm(sled[0]);
      else for (var i = 1; i < 8; i++) { var d = (t.dan + i) % 7; if (SATI[d].length) { s = 'Zatvoreno · otvaramo ' + (i === 1 ? 'sutra' : DANI[d]) + ' u ' + hm(SATI[d][0][0]); break; } }
    }
    H.classList.toggle('zatvoreno', !otv);
    if (s !== bilo) { bilo = s; $$('[data-radi]').forEach(function (e) { e.textContent = s; }); }
    $$('[data-dani]').forEach(function (e) { e.classList.toggle('danas', e.dataset.dani.split(',').indexOf(String(t.dan)) >= 0); });
    /* zlatna crtica: koliko je sada sati, na traci od 8 do 19 */
    $$('.crta u').forEach(function (e) { e.remove(); });
    if (t.min >= 480 && t.min <= 1140) $$('.danas .crta').forEach(function (e) { var u = document.createElement('u'); u.style.setProperty('--t', (t.min - 480) / 6.6 + '%'); e.appendChild(u); });
  }

  function zaglavlje() {
    var nav = $('#nav'), b = $('.burger');
    function otvori(da) { nav.classList.toggle('otvoren', da); b.setAttribute('aria-expanded', da); }
    b.addEventListener('click', function () { otvori(!nav.classList.contains('otvoren')); });
    document.addEventListener('click', function (e) { if (!e.target.closest('.vrh')) otvori(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('otvoren')) { otvori(false); b.focus(); } });
  }

  /* --- Tabla za proveru vida: slova su mutna, naočare se spuste preko njih,
     pa se približe dok cela tabla ne postane oštra. Ide samo od sebe, jednom po poseti.
     Mutna slika je na platnu preko pravog teksta, a stakla su rupe u njoj. */
  function tabla() {
    var t = $('[data-tabla]'); if (!t) return;
    var c = $('canvas', t), g = c.getContext('2d'), vec = false;
    try { vec = sessionStorage.getItem('juca:tabla') === '1'; } catch (e) {}
    if (mirno || vec || document.hidden) { c.remove(); return; }
    var W, V, D, mutno;
    function mera() {
      var o = t.getBoundingClientRect(); W = o.width; V = o.height; D = Math.min(devicePixelRatio || 1, 2);
      c.width = W * D; c.height = V * D;
      /* zamućenje: slova se smanje pa rastegnu; radi u svakom pregledaču i bez grafičkog ubrzanja */
      var m = Math.max(.045, 22 / W), a = document.createElement('canvas'), k = a.getContext('2d'), zatv = H.classList.contains('zatvoreno');
      a.width = Math.ceil(W); a.height = Math.ceil(V);
      var p = k.createRadialGradient(W / 2, V * .45, 0, W / 2, V * .45, Math.max(W * .6, V * .8));
      p.addColorStop(0, zatv ? '#e3e3d6' : '#fffef6'); p.addColorStop(.6, zatv ? '#d2d2c2' : '#f6f4e8'); p.addColorStop(1, zatv ? '#b9baa9' : '#e4e1cc');
      k.fillStyle = p; k.fillRect(0, 0, W, V); k.fillStyle = '#241811'; k.textBaseline = 'middle'; k.textAlign = 'left';
      $$('.r', t).forEach(function (r) {
        var q = r.getBoundingClientRect(), s = getComputedStyle(r);
        k.font = s.fontWeight + ' ' + s.fontSize + ' ' + s.fontFamily; if ('letterSpacing' in k) k.letterSpacing = s.letterSpacing;
        k.fillText(r.textContent.toUpperCase(), q.left - o.left, q.top - o.top + q.height / 2);
      });
      var b = document.createElement('canvas'); b.width = Math.ceil(W * m); b.height = Math.ceil(V * m);
      var n = document.createElement('canvas'), kn = n.getContext('2d'); n.width = a.width / 4; n.height = a.height / 4;
      kn.imageSmoothingQuality = 'high'; kn.drawImage(a, 0, 0, n.width, n.height);
      var kb = b.getContext('2d'); kb.imageSmoothingQuality = 'high'; kb.drawImage(n, 0, 0, b.width, b.height); mutno = b;
    }
    /* oblik jednog stakla, poluprečnik 1, središte 0,0; s = -1 levo, 1 desno */
    function staklo(s) {
      g.moveTo(-.98 * s, -.5);
      g.bezierCurveTo(-.92 * s, -.86, -.4 * s, -.92, .1 * s, -.9); g.bezierCurveTo(.72 * s, -.88, 1.04 * s, -.78, 1.02 * s, -.3);
      g.bezierCurveTo(1 * s, .42, .62 * s, .9, 0, .9); g.bezierCurveTo(-.6 * s, .9, -1.02 * s, .34, -.98 * s, -.5); g.closePath();
    }
    var RAZ = 1.24;
    function crtaj(x, y, r, nagib, vidljivo) {
      g.setTransform(D, 0, 0, D, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, V);
      g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(mutno, 0, 0, W, V);
      g.translate(x, y); g.rotate(nagib); g.scale(r, r);
      g.globalCompositeOperation = 'destination-out';
      [-1, 1].forEach(function (s) { g.save(); g.translate(s * RAZ, 0); g.beginPath(); staklo(s); g.fill(); g.restore(); });
      g.globalCompositeOperation = 'source-over'; g.globalAlpha = vidljivo; g.lineCap = 'round'; g.lineJoin = 'round';
      [['#7d5a22', .105, .014], ['#d8b271', .085, 0], ['#f6e2b4', .022, -.018]].forEach(function (l) {
        g.strokeStyle = l[0]; g.lineWidth = l[1];
        [-1, 1].forEach(function (s) { g.save(); g.translate(s * RAZ, l[2]); g.beginPath(); staklo(s); g.stroke(); g.restore(); });
        g.beginPath(); g.moveTo(-.3, -.22 + l[2]); g.quadraticCurveTo(0, -.5 + l[2], .3, -.22 + l[2]);
        g.moveTo(-.36, -.66 + l[2]); g.quadraticCurveTo(0, -.8 + l[2], .36, -.66 + l[2]);
        g.moveTo(-RAZ - 1, -.46 + l[2]); g.lineTo(-RAZ - 1.2, -.5 + l[2]); g.moveTo(RAZ + 1, -.46 + l[2]); g.lineTo(RAZ + 1.2, -.5 + l[2]); g.stroke();
      });
      g.globalAlpha = 1;
    }
    function izlaz(x) { return 1 - Math.pow(1 - x, 4); }
    function ulaz(x) { return x * x * x; }
    var od = 0, gotovo = false;
    function kraj() { if (gotovo) return; gotovo = true; c.remove(); try { sessionStorage.setItem('juca:tabla', '1'); } catch (e) {} }
    function kadar(s) {
      if (gotovo) return; if (!od) od = s;
      var ms = s - od, r0 = Math.min(W / 5.2, V / 2.5), y0 = V * .4;
      if (ms < 1500) { var a = izlaz(Math.max(0, Math.min(1, (ms - 250) / 1050))); crtaj(W / 2, -r0 * 1.4 + (y0 + r0 * 1.4) * a, r0, (1 - a) * -.22, 1); }
      else if (ms < 2100) crtaj(W / 2, y0, r0, 0, 1);
      else if (ms < 3000) { var b = ulaz((ms - 2100) / 900); crtaj(W / 2 + r0 * 11 * RAZ * b, y0 + V * .1 * b, r0 * (1 + 10 * b), 0, 1 - b); }
      else return kraj();
      requestAnimationFrame(kadar);
    }
    mera(); crtaj(-9999, 0, 1, 0, 1);
    var spremno = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    spremno.then(function () { setTimeout(function () { if (gotovo) return; mera(); requestAnimationFrame(kadar); }, 60); });
    addEventListener('resize', kraj); document.addEventListener('visibilitychange', function () { if (document.hidden) kraj(); });
    document.addEventListener('jezik', function () { if (!gotovo) mera(); });
    setTimeout(kraj, 6000);
  }
  /* dugačak prevod u prva tri reda: veličina prati dužinu reči da red uvek stane na tablu */
  function redovi() {
    var t = $('[data-tabla]'); if (!t) return;
    [['.r1', .74, 20], ['.r2', .78, 15], ['.r3', .72, 6.2]].forEach(function (x, i) {
      var n = $(x[0], t).textContent.trim().length; t.style.setProperty('--v' + (i + 1), Math.min(x[2], 84 / (n * x[1])) + 'vw');
    });
  }

  function otkrivanje() {
    if (mirno || !window.IntersectionObserver) return;
    var o = new IntersectionObserver(function (z) { z.forEach(function (x) { if (x.isIntersecting) { x.target.classList.remove('ceka-pogled'); o.unobserve(x.target); } }); }, { threshold: .25 });
    $$('[data-otkrij]').forEach(function (e) { if (e.getBoundingClientRect().top > innerHeight * .9) { e.classList.add('ceka-pogled'); o.observe(e); } });
  }

  function kadVidi(e, kako, prag) {
    if (!window.IntersectionObserver) return kako();
    var o = new IntersectionObserver(function (z) { if (z.some(function (x) { return x.isIntersecting; })) { o.disconnect(); kako(); } }, { threshold: prag || 0, rootMargin: prag ? '0px' : '600px' });
    o.observe(e);
  }

  /* --- Kroz staklo: sočivo ide za mišem ili prstom; pri svakom izboru samo uđe u sliku */
  function stakla() {
    var okvir = $('[data-prizori]'); if (!okvir) return;
    /* mesto na kom se sočivo zaustavi: računar, telefon (udeo širine i visine) */
    var MESTA = [[[.4, .56], [.5, .6]], [[.62, .56], [.55, .57]], [[.6, .5], [.5, .52]], [[.6, .46], [.52, .44]], [[.56, .62], [.5, .62]]];
    var s, x = 0, y = 0, cx = 0, cy = 0, crta = 0, brzo = .16, sat = 0;
    function mera() { return { w: okvir.clientWidth, v: okvir.clientHeight }; }
    function stavi() { s.style.setProperty('--x', x.toFixed(1) + 'px'); s.style.setProperty('--y', y.toFixed(1) + 'px'); }
    function kadar() {
      x += (cx - x) * brzo; y += (cy - y) * brzo;
      if (Math.abs(cx - x) + Math.abs(cy - y) < .4) { x = cx; y = cy; crta = 0; } else crta = requestAnimationFrame(kadar);
      stavi();
    }
    function idi(a, b, br) { var m = mera(); cx = Math.max(0, Math.min(m.w, a)); cy = Math.max(0, Math.min(m.v, b)); brzo = mirno ? 1 : br; if (!crta) crta = requestAnimationFrame(kadar); }
    function mesto() { var p = MESTA[+s.dataset.prizor][innerWidth > 820 ? 0 : 1], m = mera(); return [p[0] * m.w, p[1] * m.v]; }
    function svetlo(da) { var p = $('[data-prizor="3"]', okvir); p.classList.toggle('sunce', da); $$('[data-svetlo]', p).forEach(function (b) { b.setAttribute('aria-pressed', (b.dataset.svetlo === '1') === da); }); }
    function udji() {
      s = $('.prizor:not([hidden])', okvir); clearTimeout(sat);
      var m = mera(), p = mesto(); x = mirno ? p[0] : -m.w * .1; y = mirno ? p[1] : m.v * .3; stavi(); idi(p[0], p[1], .055);
      if (s.dataset.prizor === '3') { svetlo(false); sat = setTimeout(function () { svetlo(true); }, 2200); }
    }
    $$('[data-svetlo]', okvir).forEach(function (b) { b.addEventListener('click', function () { clearTimeout(sat); svetlo(b.dataset.svetlo === '1'); }); });
    $$('.prizor', okvir).forEach(function (p) {
      function za(e, br) { var o = p.getBoundingClientRect(); idi(e.clientX - o.left, e.clientY - o.top, br); }
      var drzi = false;
      p.addEventListener('pointerdown', function (e) { if (e.target.closest('.svetlo')) return; drzi = true; p.classList.add('vuce'); if (e.pointerType !== 'mouse') try { p.setPointerCapture(e.pointerId); } catch (x) {} za(e, .2); });
      p.addEventListener('pointermove', function (e) { if ((e.pointerType === 'mouse' && !e.target.closest('.svetlo')) || drzi) za(e, .2); });
      ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (n) { p.addEventListener(n, function () { drzi = false; p.classList.remove('vuce'); }); });
    });
    $$('[data-staklo]').forEach(function (b) {
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-pressed') === 'true') return;
        $$('[data-staklo]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        $$('.prizor', okvir).forEach(function (q) { q.hidden = q.dataset.prizor !== b.dataset.staklo; });
        udji();
      });
    });
    s = $('.prizor', okvir); var p = mesto(); x = cx = p[0]; y = cy = p[1]; stavi();
    if (!mirno) { x = -mera().w * .1; stavi(); }
    kadVidi(okvir, udji, .35);
    /* ostale slike se učitaju unapred, da promena bude odmah oštra */
    kadVidi(okvir, function () { $$('.prizor[hidden] img', okvir).forEach(function (i) { new Image().src = i.src; }); });
    var sir = innerWidth; addEventListener('resize', function () { if (innerWidth === sir) return; sir = innerWidth; var p = mesto(); x = cx = p[0]; y = cy = p[1]; stavi(); });
  }

  /* --- Tabla sa točkićem: krene mutna, sama se izoštri iz tri okreta, posle okreće posetilac */
  function slova() {
    var t = $('[data-slova]'); if (!t) return;
    var r = $('input', t), red = $('.redovi', t), dirano = false;
    /* tri gotova sloja (oštro, malo mutno, mutno) se pretapaju; zamućenje se ne računa u hodu */
    var sloj = document.createElement('span'); while (red.firstChild) sloj.appendChild(red.firstChild);
    var S = [sloj, sloj.cloneNode(true), sloj.cloneNode(true)]; S.forEach(function (x) { red.appendChild(x); });
    function mutno() {
      var m = Math.max(0, Math.abs(r.value - 68) / 68 * 2.1 - .06), a = Math.min(1, m), b = Math.max(0, Math.min(1, m - 1));
      S[0].style.opacity = 1 - a; S[1].style.opacity = a * (1 - b); S[2].style.opacity = b;
    }
    r.addEventListener('input', function () { dirano = true; mutno(); });
    if (mirno) return;
    r.value = 6; mutno();
    kadVidi(t, function () {
      var od = performance.now() + 500, K = [6, 30, 50, 68];
      (function kadar(s) {
        if (dirano) return;
        var q = Math.max(0, (s - od) / 850), i = Math.min(2, Math.floor(q)), u = Math.min(1, (q - i) * 1.7);
        r.value = K[i] + (K[i + 1] - K[i]) * (1 - Math.pow(1 - u, 3)); mutno();
        if (q < 3) requestAnimationFrame(kadar);
      })(performance.now());
    }, .45);
  }

  function velike() {
    var v = $('[data-velike]'); if (!v || mirno) return;
    v.classList.add('ceka'); kadVidi(v, function () { v.classList.remove('ceka'); }, .3);
  }

  function sova() {
    var k = $('[data-sova]'); if (!k) return;
    var z = $$('[data-zenica]', k), vidi = false;
    if (window.IntersectionObserver) new IntersectionObserver(function (e) { vidi = e[e.length - 1].isIntersecting; }).observe(k);
    document.addEventListener('pointermove', function (e) {
      if (!vidi) return;
      var o = k.getBoundingClientRect(), a = e.clientX - o.left - o.width / 2, b = e.clientY - o.top - o.height * .45, d = Math.hypot(a, b) || 1, n = Math.min(1, d / 160) * 11;
      z.forEach(function (g) { g.style.transform = 'translate(' + (a / d * n).toFixed(1) + 'px,' + (b / d * n).toFixed(1) + 'px)'; });
    }, { passive: true });
  }
  /* poslednji red staje celom širinom na svakom jeziku */
  function zavrsni() { var p = $('.kraj p'); if (p) p.style.setProperty('--vk', Math.min(17, 86 / (p.textContent.trim().length * .62)) + 'vw'); }

  function kolekcija() {
    var sve = $$('.modeli li'), dug = $$('[data-filter]'); if (!sve.length) return;
    function primeni(f) {
      if (!dug.some(function (b) { return b.dataset.filter === f; })) f = 'sve';
      dug.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filter === f); });
      sve.forEach(function (l) { l.hidden = f !== 'sve' && l.dataset.grupa !== f; l.classList.remove('prvi'); });
      var v = sve.filter(function (l) { return !l.hidden; }); if (v.length % 2) v[0].classList.add('prvi');
    }
    dug.forEach(function (b) { b.addEventListener('click', function () { primeni(b.dataset.filter); }); });
    primeni(new URLSearchParams(location.search).get('grupa') || 'sve');
  }

  /* --- Upit: proveri polja, sastavi poruku na srpskom i otvori Viber ili WhatsApp */
  function upit() {
    var f = $('[data-upit]'); if (!f) return;
    var e = f.elements, q = new URLSearchParams(location.search), spremno = $('[data-spremno]'), model = q.get('model');
    if (model) { e.usluga.value = /sočiva/i.test(model) ? 'sociva' : 'proba'; e.napomena.value = 'Model: ' + model.slice(0, 60); }
    else if (q.get('usluga')) { e.usluga.value = q.get('usluga'); if (!e.usluga.value) e.usluga.selectedIndex = 0; }
    var U = { pregled: 'određivanje dioptrije', izrada: 'izbor i izrada dioptrijskih naočara', proba: 'proba okvira iz kolekcije', sociva: 'kontaktna sočiva', sunce: 'sunčane naočare', popravka: 'popravka ili podešavanje naočara' };
    function proveri(ime) {
      var v = e[ime].value.trim(), g = '';
      if (ime === 'ime' && !v) g = 'Unesite ime i prezime.';
      if (ime === 'tel' && v.replace(/\D/g, '').length < 8) g = 'Upišite broj na koji možemo da vam se javimo.';
      var m = $('#g-' + ime); m.hidden = !g; m.textContent = g;
      if (g) { e[ime].setAttribute('aria-invalid', 'true'); e[ime].setAttribute('aria-describedby', m.id); } else { e[ime].removeAttribute('aria-invalid'); e[ime].removeAttribute('aria-describedby'); }
      return !g;
    }
    /* greška nestaje dok se kuca, da se dugmad ne pomere baš pri dodiru */
    ['ime', 'tel'].forEach(function (i) {
      e[i].addEventListener('input', function () { if (e[i].hasAttribute('aria-invalid') && !(i === 'ime' ? !e.ime.value.trim() : e.tel.value.replace(/\D/g, '').length < 8)) proveri(i); });
    });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var lose = ['ime', 'tel'].filter(function (i) { return !proveri(i); });
      if (lose.length) { spremno.hidden = true; e[lose[0]].focus(); return; }
      var nap = e.napomena.value.trim();
      var tekst = 'Dobar dan, šaljem upit sa sajta.\nTreba mi: ' + U[e.usluga.value] + '\nKad mi odgovara: ' + e.kad.value + '\nIme: ' + e.ime.value.trim() + '\nTelefon: ' + e.tel.value.trim() + (nap ? '\nNapomena: ' + nap : '') + (/^sr/.test(H.lang) ? '' : '\nJezik kupca: ' + H.lang);
      $('pre', spremno).textContent = tekst; spremno.hidden = false; spremno.focus({ preventScroll: true });
      spremno.scrollIntoView({ block: 'nearest', behavior: mirno ? 'auto' : 'smooth' });
      var a = document.createElement('a');
      if (ev.submitter && ev.submitter.value === 'wa') { a.href = 'https://wa.me/38162477888?text=' + encodeURIComponent(tekst); a.target = '_blank'; a.rel = 'noopener'; }
      else a.href = 'viber://chat?number=%2B38162477888&draft=' + encodeURIComponent(tekst);
      a.click();
    });
    $('[data-kopiraj]').addEventListener('click', function () {
      var b = this, t = $('pre', spremno);
      function ok() { b.textContent = 'Kopirano'; setTimeout(function () { b.textContent = 'Kopirajte poruku'; }, 1800); }
      function rucno() { var r = document.createRange(); r.selectNodeContents(t); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { if (document.execCommand('copy')) ok(); } catch (x) {} }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t.textContent).then(ok, rucno); else rucno();
    });
  }

  osvezi(); zaglavlje(); stakla(); slova(); velike(); sova(); kolekcija(); upit(); otkrivanje();
  document.addEventListener('jezik', function () { redovi(); zavrsni(); });
  /* tabla kreće tek kad je tekst na izabranom jeziku */
  document.addEventListener('DOMContentLoaded', function () { redovi(); zavrsni(); tabla(); });
  setInterval(osvezi, 30000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) osvezi(); });
})();

/* --- Naslovi: ako se reč prelomi na pola (duge reči u prevodima), slova se smanje dok ne stane cela */
(function () {
  var RE; try { RE = new RegExp('[\\p{L}]+', 'gu'); } catch (e) { return; }
  function lomi(h) {
    var w = document.createTreeWalker(h, 4), n, m, r = document.createRange();
    while ((n = w.nextNode())) { RE.lastIndex = 0; while ((m = RE.exec(n.data))) {
      if (m[0].length < 6) continue;
      r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
      var q = [].filter.call(r.getClientRects(), function (x) { return x.width > 0; });
      if (q.length > 1 && Math.abs(q[0].top - q[q.length - 1].top) > 2) return true;
    } }
    return false;
  }
  function uklopi() {
    [].forEach.call(document.querySelectorAll('h1,h2,h3'), function (h) {
      if (h.dataset.manji) { h.style.fontSize = h.style.maxWidth = ''; delete h.dataset.manji; }
      if (!h.offsetWidth || !lomi(h)) return;
      var g = getComputedStyle(h), f = parseFloat(g.fontSize), k = .96; h.dataset.manji = '1';
      if (g.maxWidth.slice(-2) === 'px') h.style.maxWidth = g.maxWidth;
      do { h.style.fontSize = f * k + 'px'; k -= .04; } while (k > .4 && lomi(h));
    });
  }
  var c = 0, s = innerWidth; function kasnije() { cancelAnimationFrame(c); c = requestAnimationFrame(uklopi); }
  new MutationObserver(kasnije).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  addEventListener('resize', function () { if (innerWidth !== s) { s = innerWidth; kasnije(); } });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(kasnije);
  addEventListener('load', kasnije); kasnije();
})();
