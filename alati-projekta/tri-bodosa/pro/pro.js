/* Tri bođoša, Pro. Tekstovi po jeziku stižu iz strane (window.TB). */
(function () {
  var TB = window.TB, sr = TB.jezik === 'sr', H = document.documentElement;
  var mirno = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, k) { return (k || document).querySelector(s); }
  function $$(s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); }

  /* --- Pismo (samo srpske strane): ćirilica se dobija preslovljavanjem.
     Reči u kojima nj, lj i dž nisu jedno slovo upisati u IZUZECI. data-ostavi se ne menja. */
  var KLJUC = 'tri-bodosa:pismo', IZUZECI = { injekc: 'инјекц', 'nadživ': 'наджив', konjug: 'конјуг' }, SLOVA = {};
  'a а b б c ц č ч ć ћ d д đ ђ e е f ф g г h х i и j ј k к l л m м n н o о p п r р s с š ш t т u у v в z з ž ж lj љ nj њ dž џ'
    .split(' ').forEach(function (x, i, n) { if (i % 2 === 0) { var c = n[i + 1]; SLOVA[x] = c; SLOVA[x[0].toUpperCase() + x.slice(1)] = SLOVA[x.toUpperCase()] = c.toUpperCase(); } });
  function cir(s) {
    s = s.replace(/(\d) h\b/g, '$1 č'); // sati: 23 h je 23 ч
    Object.keys(IZUZECI).forEach(function (k) { s = s.replace(new RegExp(k, 'g'), IZUZECI[k]); });
    return s.replace(/lj|nj|dž|[a-zčćđšž]/gi, function (x) { return SLOVA[x] || x; });
  }
  var pismo = 'lat', cvorovi = [], atributi = [], naslov = document.title;
  if (sr) try { if (localStorage.getItem(KLJUC) === 'cir') pismo = 'cir'; } catch (e) {}
  function p(s) { return pismo === 'cir' ? cir(s) : s; }
  function primeniPismo() {
    H.lang = pismo === 'cir' ? 'sr-Cyrl' : 'sr-Latn';
    document.title = p(naslov);
    cvorovi.forEach(function (c) { c[0].data = p(c[1]); });
    atributi.forEach(function (a) { a[0].setAttribute(a[1], p(a[2])); });
    $('[data-kod]').textContent = pismo === 'cir' ? 'Ћир' : 'Lat';
    $$('[data-pismo]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.pismo === pismo); });
    $$('.greska').forEach(function (g) { if (g.dataset.t) g.textContent = p(g.dataset.t); });
    osvezi();
    H.classList.remove('ceka');
  }

  /* --- Radno vreme po satu u Somboru. 0 = nedelja, 24 = ponoć */
  var SATI = { 0: [10, 22], 1: [9, 23], 2: [9, 23], 3: [9, 23], 4: [9, 23], 5: [9, 24], 6: [9, 24] };
  function sada() {
    var d = {};
    new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Belgrade', weekday: 'short', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
      .formatToParts(new Date()).forEach(function (x) { d[x.type] = x.value; });
    var datum = d.year + '-' + d.month + '-' + d.day;
    return { datum: datum, dan: new Date(datum + 'T12:00:00Z').getUTCDay(), sat: +d.hour + d.minute / 60 };
  }
  function osvezi() {
    var t = sada(), a = SATI[t.dan], b = SATI[(t.dan + 1) % 7], otv = t.sat >= a[0] && t.sat < a[1];
    var s = otv ? (a[1] === 24 ? TB.otvp : TB.otv.replace('{h}', a[1])) : t.sat < a[0] ? TB.zatd.replace('{h}', a[0]) : TB.zats.replace('{h}', b[0]);
    s = p(s);
    H.classList.toggle('zatvoreno', !otv);
    $$('[data-radi]').forEach(function (e) { if (e.textContent !== s) e.textContent = s; });
    $$('[data-dani]').forEach(function (e) { e.classList.toggle('danas', e.dataset.dani.split(',').indexOf(String(t.dan)) >= 0); });
  }

  /* --- Zaglavlje */
  function zaglavlje() {
    var nav = $('#nav'), b = $('.burger'), jez = $('.jez');
    function otvori(da) { nav.classList.toggle('otvoren', da); b.setAttribute('aria-expanded', da); }
    b.addEventListener('click', function () { otvori(!nav.classList.contains('otvoren')); jez.open = false; });
    jez.addEventListener('toggle', function () { if (jez.open) otvori(false); });
    document.addEventListener('click', function (e) { if (!e.target.closest('.vrh')) { otvori(false); jez.open = false; } });
    document.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      if (jez.open) { jez.open = false; $('summary', jez).focus(); }
      if (nav.classList.contains('otvoren')) { otvori(false); b.focus(); }
    });
    $$('[data-pismo]').forEach(function (x) {
      x.addEventListener('click', function () {
        pismo = x.dataset.pismo; try { localStorage.setItem(KLJUC, pismo); } catch (e) {}
        primeniPismo(); jez.open = false;
      });
    });
  }

  /* --- Krošnje: rastu pri otvaranju, svetla se pale, a skrolovanje vodi među grane */
  function stepen(x) { return x < 0 ? 0 : x > 1 ? 1 : x; }
  function meko(x) { x = stepen(x); return x * x * (3 - 2 * x); }
  function krosnje(platno) {
    var mirnaSlika = platno.dataset.krosnje === 'mirno', ulaz = platno.closest('[data-ulaz]');
    var sala = $('[data-sala]'), slika = sala && $('img', sala), naslovE = $('[data-naslov]'), pod = $('[data-pod]');
    var g = platno.getContext('2d'), W, V, D, osnova, s0, uski;
    var drvece = window.KROSNJE.map(function (d, i) {
      return {
        x: d.x, i: i, tacke: d.t.map(function (t, n) { return [t[0], t[1], t[2], (n * 2.399) % 6.283, 0]; }),
        grane: d.l.map(function (l) {
          var P = [], L = 0, j, path = new Path2D();
          for (j = 2; j < l.length; j += 2) P.push([l[j], l[j + 1]]);
          path.moveTo(P[0][0], P[0][1]);
          for (j = 1; j < P.length; j++) {
            L += Math.hypot(P[j][0] - P[j - 1][0], P[j][1] - P[j - 1][1]);
            if (j < P.length - 1) path.quadraticCurveTo(P[j][0], P[j][1], (P[j][0] + P[j + 1][0]) / 2, (P[j][1] + P[j + 1][1]) / 2);
            else path.lineTo(P[j][0], P[j][1]);
          }
          return { d: l[0], od: l[1], L: L * 1.02, path: path };
        })
      };
    });
    var sjaj = {};
    function napraviSjaj(boja) {
      if (sjaj[boja]) return sjaj[boja];
      var c = document.createElement('canvas'), k = c.getContext('2d'); c.width = c.height = 64;
      var r = k.createRadialGradient(32, 32, 0, 32, 32, 32);
      r.addColorStop(0, boja + 'ff'); r.addColorStop(.16, boja + 'e0'); r.addColorStop(.3, boja + '40'); r.addColorStop(1, boja + '00');
      k.fillStyle = r; k.fillRect(0, 0, 64, 64); return (sjaj[boja] = c);
    }
    function mera() {
      D = Math.min(devicePixelRatio || 1, 2); W = platno.clientWidth; V = platno.clientHeight;
      platno.width = W * D; platno.height = V * D; uski = W < 821;
      osnova = V;
      if (!mirnaSlika && !mirno) osnova = V - naslovE.offsetHeight + (uski ? 4 : 10);
      var vrh = mirnaSlika ? 20 : 84;
      s0 = Math.min((osnova - vrh) / 598, W / (uski ? 560 : 1130));
    }
    var pocetak = performance.now(), cilj = 0, pr = 0, vidi = true, mis = null, radi = false;
    function napredak() {
      if (!ulaz || mirno) return 0;
      var r = ulaz.getBoundingClientRect(); return stepen(-r.top / (r.height - innerHeight));
    }
    function crtaj(sad) {
      radi = false; if (!vidi) return;
      cilj = napredak(); pr += (cilj - pr) * .14; if (Math.abs(cilj - pr) < .0004) pr = cilj;
      var rast = mirno || mirnaSlika ? 9999 : (function (x) { return 1 - Math.pow(1 - x, 2.4); })(stepen((sad - pocetak) / 2300)) * 700;
      var zoom = 1 + 1.5 * meko(pr / .82), dize = meko(pr / .82), zatv = H.classList.contains('zatvoreno');
      var linija = zatv ? '#5f9478' : '#d3a550', sj = napraviSjaj(zatv ? '#a9cfb6' : '#ffe0a0');
      g.setTransform(D, 0, 0, D, 0, 0); g.clearRect(0, 0, W, V);
      [0, 2, 1].forEach(function (i) {
        var d = drvece[i], strana = i === 1 ? 0 : i === 0 ? -1 : 1;
        var k = s0 * zoom, dx = (d.x - 720) * (1 + .5 * dize) * k, m = 1;
        if (uski) { m = i === 1 ? .84 : .66; dx = strana * (150 + 190 * dize) * k; }
        k *= m * (i === 1 ? 1 : 1 + .16 * dize);
        /* koren ide nadole, a krošnja ostaje na plafonu */
        var y0 = osnova + dize * (V * .62 + 90 * k - (osnova - V * .5)), x0 = W / 2 + dx;
        if (dize > 0) y0 = osnova * (1 - dize) + dize * (V * (uski ? .3 : .3) + 365 * k);
        g.save(); g.translate(x0, y0); g.scale(k, k); g.translate(-d.x, -600);
        g.strokeStyle = linija; g.lineCap = g.lineJoin = 'round';
        d.grane.forEach(function (b) {
          var n = rast - b.od; if (n <= 0) return;
          g.lineWidth = [3.4, 1.7, 1][b.d] / Math.sqrt(zoom); g.globalAlpha = [1, .85, .6][b.d] * (i === 1 ? 1 : .85);
          if (n < b.L) { g.setLineDash([n, 9999]); g.stroke(b.path); g.setLineDash([]); } else g.stroke(b.path);
        });
        g.restore();
        g.globalCompositeOperation = 'lighter';
        var vel = (uski ? 15 : 19) * Math.min(1, .35 + .8 * s0) * Math.pow(zoom, .7) * (i === 1 ? 1 : .86);
        d.tacke.forEach(function (t) {
          var u = stepen((rast - t[2] - 40) / 90); if (!u) return;
          var x = x0 + (t[0] - d.x) * k, y = y0 + (t[1] - 600) * k;
          if (x < -20 || x > W + 20 || y < -20 || y > V + 20) return;
          var a = mirno ? .85 : .72 + .28 * Math.sin(sad / 900 + t[3] * 3), blizu = 0;
          if (mis) blizu = stepen(1 - Math.hypot(x - mis[0], y - mis[1]) / 150);
          t[4] += (blizu - t[4]) * .12;
          var v = vel * (1 + t[4] * 1.1);
          g.globalAlpha = u * stepen(a + t[4]); g.drawImage(sj, x - v / 2, y - v / 2, v, v);
        });
        g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1;
      });
      if (ulaz && !mirno) {
        var o = meko((pr - .08) / .62), r = 64 * (1 - o), b = 14 * (1 - o);
        sala.style.clipPath = 'inset(' + (100 - 100 * o) + '% ' + b + '% 0 ' + b + '% round ' + r + 'px)';
        slika.style.transform = 'scale(' + (1.18 - .18 * meko(pr)) + ')';
        var n = stepen(pr / .3); naslovE.style.opacity = 1 - n; naslovE.style.transform = 'translateY(' + n * 90 + 'px)'; naslovE.style.visibility = n === 1 ? 'hidden' : 'visible';
        var q = stepen((pr - .68) / .16); pod.style.opacity = q; pod.style.visibility = q ? 'visible' : 'hidden'; pod.style.transform = 'translateY(' + (1 - q) * 36 + 'px)';
      }
      if (!mirno) trazi();
    }
    function trazi() { if (!radi && vidi) { radi = true; requestAnimationFrame(crtaj); } }
    mera(); trazi();
    new ResizeObserver(function () { mera(); trazi(); }).observe(platno);
    if (naslovE && ulaz) new ResizeObserver(function () { mera(); trazi(); }).observe(naslovE);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { mera(); trazi(); });
    new IntersectionObserver(function (z) { vidi = z[z.length - 1].isIntersecting; trazi(); }).observe(platno);
    addEventListener('pointermove', function (e) { var r = platno.getBoundingClientRect(); mis = [e.clientX - r.left, e.clientY - r.top]; }, { passive: true });
    addEventListener('pointerup', function (e) { if (e.pointerType !== 'mouse') mis = null; });
    addEventListener('pointercancel', function () { mis = null; });
  }

  /* --- Fotografije se otvaraju kad stignu na ekran */
  function otkrivanje() {
    if (mirno || !window.IntersectionObserver) return;
    var o = new IntersectionObserver(function (z) { z.forEach(function (x) { if (x.isIntersecting) { x.target.classList.remove('ceka-pogled'); o.unobserve(x.target); } }); }, { threshold: .18 });
    $$('[data-otkrij]').forEach(function (e) { if (e.getBoundingClientRect().top > innerHeight * .9) { e.classList.add('ceka-pogled'); o.observe(e); } });
    var par = $('[data-paralaksa]');
    if (par) addEventListener('scroll', function () { par.style.transform = 'translateY(' + Math.min(scrollY, innerHeight) * .12 + 'px)'; }, { passive: true });
  }

  function kutci() {
    $$('[data-kutak]').forEach(function (b) {
      function izaberi() {
        if (b.getAttribute('aria-pressed') === 'true') return;
        $$('[data-kutak]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        $$('[data-kslika]').forEach(function (s) { s.hidden = s.dataset.kslika !== b.dataset.kutak; s.classList.toggle('ulazi', !s.hidden); });
      }
      b.addEventListener('click', izaberi);
    });
  }

  function cipovi() {
    var c = $('[data-cipovi]'); if (!c) return;
    var veze = $$('a', c), traka = $('div', c), bio;
    function gde() {
      var tu = veze[0];
      veze.forEach(function (a) { if ($(a.hash).getBoundingClientRect().top < innerHeight * .4) tu = a; });
      if (tu === bio) return; bio = tu;
      veze.forEach(function (a) { a.classList.toggle('tu', a === tu); if (a === tu) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      traka.scrollTo({ left: tu.offsetLeft - 40, behavior: mirno ? 'auto' : 'smooth' });
    }
    addEventListener('scroll', gde, { passive: true }); gde();
    veze.forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); $(a.hash).scrollIntoView({ behavior: mirno ? 'auto' : 'smooth' }); }); });
  }

  function galerija() {
    var d = $('.uvelicano'); if (!d) return;
    var sve = $$('.galerija li'), slika = $('img', d), opis = $('p', d), i = 0, x0 = null;
    function vidljive() { return sve.filter(function (l) { return !l.hidden; }); }
    function pokazi(n) {
      var v = vidljive(); i = (n + v.length) % v.length; var izvor = $('img', v[i]);
      slika.style.animation = 'none'; slika.offsetWidth; slika.style.animation = '';
      slika.src = izvor.getAttribute('src'); slika.width = izvor.width; slika.alt = izvor.alt;
      slika.setAttribute('width', izvor.getAttribute('width')); slika.setAttribute('height', izvor.getAttribute('height'));
      opis.textContent = izvor.alt;
    }
    sve.forEach(function (l) { $('button', l).addEventListener('click', function () { pokazi(vidljive().indexOf(l)); d.showModal(); }); });
    $('.zatvori', d).addEventListener('click', function () { d.close(); });
    $('.preth', d).addEventListener('click', function () { pokazi(i - 1); });
    $('.sled', d).addEventListener('click', function () { pokazi(i + 1); });
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') pokazi(i - 1); if (e.key === 'ArrowRight') pokazi(i + 1); });
    d.addEventListener('pointerdown', function (e) { x0 = e.clientX; });
    d.addEventListener('pointerup', function (e) { if (x0 !== null && Math.abs(e.clientX - x0) > 50) pokazi(i + (e.clientX < x0 ? 1 : -1)); x0 = null; });
    slika.draggable = false; d.style.touchAction = 'pan-y pinch-zoom';
    $$('[data-filter]').forEach(function (b) {
      b.addEventListener('click', function () {
        $$('[data-filter]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        sve.forEach(function (l) { l.hidden = b.dataset.filter !== 'sve' && l.dataset.grupa !== b.dataset.filter; });
      });
    });
  }

  /* --- Upit: proveri polja, sastavi poruku na srpskom i otvori Viber ili mejl */
  function upit() {
    var f = $('[data-upit]'); if (!f) return;
    var q = new URLSearchParams(location.search), e = f.elements, spremno = $('[data-spremno]');
    e.datum.min = sada().datum; if (!e.datum.value) e.datum.value = sada().datum;
    if (q.get('kutak')) e.kutak.value = q.get('kutak');
    if (!e.kutak.value) e.kutak.value = '';
    var proslava = q.get('povod') === 'proslava'; if (proslava) e.osoba.value = 20;
    function proveri(ime) {
      var v = e[ime].value.trim(), t = sada(), g = '';
      if (ime === 'ime' && !v) g = TB.gIme;
      if (ime === 'tel' && v.replace(/\D/g, '').length < 8) g = TB.gTel;
      if (ime === 'datum' && (!v || v < t.datum)) g = TB.gDat;
      if (ime === 'osoba' && !(+v >= 1 && +v <= 90 && +v % 1 === 0)) g = TB.gOso;
      if (ime === 'vreme') {
        if (!v) g = TB.gVreP;
        else if (e.datum.value) {
          var s = SATI[new Date(e.datum.value + 'T12:00:00Z').getUTCDay()], h = +v.split(':')[0] + v.split(':')[1] / 60;
          if (h < s[0] || h >= s[1]) g = TB.gVre.replace('{a}', s[0]).replace('{b}', s[1]);
          else if (e.datum.value === t.datum && h <= t.sat) g = TB.gVreS;
        }
      }
      var m = $('#g-' + ime); m.hidden = !g; m.dataset.t = g; m.textContent = p(g);
      if (g) { e[ime].setAttribute('aria-invalid', 'true'); e[ime].setAttribute('aria-describedby', m.id); } else { e[ime].removeAttribute('aria-invalid'); e[ime].removeAttribute('aria-describedby'); }
      return !g;
    }
    var POLJA = ['ime', 'tel', 'datum', 'vreme', 'osoba'];
    POLJA.forEach(function (i) { e[i].addEventListener('change', function () { if (e[i].value || e[i].hasAttribute('aria-invalid')) proveri(i); if (i === 'datum' && e.vreme.value) proveri('vreme'); }); });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var lose = POLJA.filter(function (i) { return !proveri(i); });
      if (lose.length) { spremno.hidden = true; e[lose[0]].focus(); return; }
      var d = e.datum.value.split('-'), k = e.kutak.selectedOptions[0].dataset.sr, nap = e.napomena.value.trim();
      var dani = ['nedelja', 'ponedeljak', 'utorak', 'sreda', 'četvrtak', 'petak', 'subota'];
      var tekst = 'Dobar dan, ' + (proslava ? 'zanima me proslava.' : 'želim sto.') + '\n' +
        'Kada: ' + dani[new Date(e.datum.value + 'T12:00:00Z').getUTCDay()] + ' ' + +d[2] + '. ' + +d[1] + '. ' + d[0] + '. u ' + e.vreme.value + '\n' +
        'Broj osoba: ' + +e.osoba.value + '\nKutak: ' + k + '\nIme: ' + e.ime.value.trim() + '\nTelefon: ' + e.tel.value.trim() + (nap ? '\nNapomena: ' + nap : '') +
        (sr ? '' : '\nJezik gosta: ' + (TB.jezik === 'en' ? 'engleski' : 'mađarski'));
      $('pre', spremno).textContent = tekst; spremno.hidden = false; spremno.focus({ preventScroll: true });
      spremno.scrollIntoView({ block: 'nearest', behavior: mirno ? 'auto' : 'smooth' });
      var mejl = ev.submitter && ev.submitter.value === 'mejl';
      var a = document.createElement('a');
      a.href = mejl ? 'mailto:sto@tribodosa.rs?subject=' + encodeURIComponent('Upit za sto, ' + e.ime.value.trim()) + '&body=' + encodeURIComponent(tekst.replace(/\n/g, '\r\n'))
        : 'viber://chat?number=%2B381600000333&draft=' + encodeURIComponent(tekst);
      a.click();
    });
    $('[data-kopiraj]').addEventListener('click', function () {
      var b = this, staro = b.textContent, t = $('pre', spremno);
      function ok() { b.textContent = p(TB.kop); setTimeout(function () { b.textContent = staro; }, 1800); }
      function rucno() { var r = document.createRange(); r.selectNodeContents(t); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { if (document.execCommand('copy')) ok(); } catch (x) {} }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t.textContent).then(ok, rucno); else rucno();
    });
  }

  if (sr) {
    var h = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), n;
    while ((n = h.nextNode())) if (n.data.trim() && !n.parentElement.closest('script,[data-ostavi],[data-radi],.greska')) cvorovi.push([n, n.data]);
    $$('[alt],[aria-label],[placeholder],[title]').forEach(function (e) { ['alt', 'aria-label', 'placeholder', 'title'].forEach(function (a) { if (e.getAttribute(a)) atributi.push([e, a, e.getAttribute(a)]); }); });
    primeniPismo();
  } else osvezi();
  zaglavlje(); kutci(); cipovi(); galerija(); upit(); otkrivanje();
  $$('[data-krosnje]').forEach(krosnje);
  setInterval(osvezi, 30000);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) osvezi(); });
})();
