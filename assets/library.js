/* biblyx.com library pages (owner 2026-12-03). No request leaves the page: everything below works on the page itself.
   1. "Read it with tap translation": the visitor's own platform first (iPhone / Android / computer with a QR code);
      the other platforms move into "Other devices". Without JavaScript all three lines and both store badges show.
   2. The chapter list of an audiobook shows 3 chapters and a button for the rest.
   3. The excerpt's tap-to-translate demo: a few words with prepared meanings in 14 languages (no AI call). */
(function () {
  var how = document.querySelector('.how');
  if (how) {
    var ua = navigator.userAgent;
    var pf = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && 'ontouchend' in document) ? 'ios' : /Android/.test(ua) ? 'android' : 'desktop';
    how.classList.add('pf-' + pf);
    var other = how.querySelector('.pf-other');
    if (other) {
      how.querySelectorAll('.pf-line').forEach(function (p) { if (p.getAttribute('data-pf') !== pf) other.appendChild(p); });
      other.hidden = false;
    }
  }
  document.querySelectorAll('.ch-audio').forEach(function (ol) {
    var items = ol.children;
    if (items.length <= 4) return;
    for (var i = 3; i < items.length; i++) items[i].classList.add('ch-folded');
    var bt = ol.nextElementSibling;
    if (!bt || !bt.classList.contains('ch-more')) return;
    bt.hidden = false;
    bt.addEventListener('click', function () {
      for (var i = 0; i < items.length; i++) items[i].classList.remove('ch-folded');
      bt.remove();
    });
  });
  var dataEl = document.getElementById('demo-data');
  if (!dataEl) return;
  var D = JSON.parse(dataEl.textContent), box = document.querySelector('.demo-text'), sel = document.getElementById('demo-lang');
  if (!box || !sel) return;
  var KEY = 'bx-demo-lang', lang = null;
  try { lang = localStorage.getItem(KEY); } catch (e) {}
  if (!lang || !D.langs[lang]) {
    var nav = (navigator.languages || [navigator.language || 'en']).map(function (x) { return x.slice(0, 2).toLowerCase(); });
    lang = nav.filter(function (x) { return D.langs[x]; })[0] || 'en';
  }
  sel.value = lang;
  var pop = document.createElement('div'), cur = null;
  pop.className = 'pop'; pop.setAttribute('role', 'dialog'); pop.hidden = true;
  box.appendChild(pop);
  function show(el) {
    var w = D.words[+el.getAttribute('data-i')];
    if (cur) cur.classList.remove('open');
    cur = el; el.classList.add('open');
    pop.innerHTML = '';
    var a = document.createElement('span'); a.className = 'w'; a.textContent = w.text; a.lang = D.lang; pop.appendChild(a);
    var m = document.createElement('span'); m.className = 'm'; m.textContent = w.m[lang] || w.m.en; m.lang = lang;
    if (lang === 'ar') m.dir = 'rtl';
    pop.appendChild(m);
    var t = document.createElement('div'); t.className = 'tags'; var s = document.createElement('span'); s.textContent = w.level; t.appendChild(s); pop.appendChild(t);
    var n = document.createElement('span'); n.className = 'note'; n.textContent = D.note; pop.appendChild(n);
    pop.hidden = false;
    var r = el.getBoundingClientRect(), b = box.getBoundingClientRect();
    pop.style.top = (r.bottom - b.top + 8) + 'px';
    pop.style.left = Math.max(0, Math.min(r.left - b.left, b.width - pop.offsetWidth)) + 'px';
  }
  function hide() { pop.hidden = true; if (cur) cur.classList.remove('open'); cur = null; }
  box.addEventListener('click', function (e) {
    var g = e.target.closest && e.target.closest('.g');
    if (g) { if (g === cur) hide(); else show(g); }
  });
  box.addEventListener('keydown', function (e) {
    var g = e.target.closest && e.target.closest('.g');
    if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); show(g); }
    if (e.key === 'Escape') hide();
  });
  document.addEventListener('click', function (e) { if (cur && !box.contains(e.target)) hide(); });
  sel.addEventListener('change', function () {
    lang = sel.value;
    try { localStorage.setItem(KEY, lang); } catch (e) {}
    if (cur) show(cur);
  });
})();
