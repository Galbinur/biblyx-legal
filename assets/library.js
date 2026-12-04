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
    document.querySelectorAll('.cont').forEach(function (c) { c.classList.add('pf-' + pf); });
    var other = how.querySelector('.pf-other');
    if (other) {
      how.querySelectorAll('.pf-line').forEach(function (p) { if (p.getAttribute('data-pf') !== pf) other.appendChild(p); });
      other.hidden = false;
    }
  }
  document.querySelectorAll('.ab .ab-list').forEach(function (ol) {
    var items = ol.children;
    if (items.length <= 6) return;
    for (var i = 5; i < items.length; i++) items[i].classList.add('ch-folded');
    var bt = ol.nextElementSibling;
    if (!bt || !bt.classList.contains('ch-more')) return;
    bt.hidden = false;
    bt.addEventListener('click', function () {
      for (var i = 0; i < items.length; i++) items[i].classList.remove('ch-folded');
      bt.remove();
    });
  });
  (function demo() {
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

  /* 4. Book page audiobook: one player for the whole book (owner 2026-12-04: like the story pages). The chosen
        chapter's text opens under the player and the sentence being read is highlighted; tapping a sentence jumps
        there. Text and times: /library/read/<lang>/<id>/chNNN.json (same site). No analytics event is sent. */
  function fmt(t) { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2); }
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var abAu = document.getElementById('ab-audio');
  if (abAu) {
    var chs = [].slice.call(document.querySelectorAll('.ab-ch')), cur = 0, play = document.getElementById('ab-play'),
        seek = document.getElementById('ab-seek'), time = document.getElementById('ab-time'), speed = document.getElementById('ab-speed'),
        nowEl = document.getElementById('ab-now'), box = document.getElementById('ab-read'), sents = [], spans = [], lit = -1,
        dragging = false, loadedText = -1;
    function dur() { return abAu.duration || +chs[cur].dataset.dur; }
    function render(data, title) {
      box.innerHTML = ''; spans = []; sents = data.s; lit = -1;
      var text = data.text, lines = [], pos = 0;
      text.split('\n').forEach(function (ln) { lines.push([pos, pos + ln.length]); pos += ln.length + 1; });
      lines.forEach(function (L) {
        if (L[1] <= L[0]) return;
        var p = document.createElement('p'), line = text.slice(L[0], L[1]);
        if (line.trim() === title.trim() || line.length < 70 && !/[.!?。！？؟»”"]$/.test(line.trim())) p.className = 'ab-h';
        var at = L[0];
        sents.forEach(function (S, k) {
          var a = Math.max(S[0], L[0]), b = Math.min(S[1], L[1]);
          if (b <= a) return;
          if (a > at) p.appendChild(document.createTextNode(text.slice(at, a)));
          var sp = document.createElement('span'); sp.className = 's'; sp.textContent = text.slice(a, b); sp.dataset.k = k;
          (spans[k] = spans[k] || []).push(sp); p.appendChild(sp); at = b;
        });
        if (at < L[1]) p.appendChild(document.createTextNode(text.slice(at, L[1])));
        box.appendChild(p);
      });
      box.hidden = false;
    }
    function loadText(i) {
      var url = chs[i].dataset.read;
      if (!url) { box.hidden = true; return; }
      if (loadedText === i) return;
      loadedText = i;
      fetch(url).then(function (r) { return r.json(); }).then(function (d) { if (loadedText === i) render(d, chs[i].textContent); })
        .catch(function () { box.hidden = true; });
    }
    // the page follows the sentence being read until the visitor scrolls by hand; a button brings it back, and
    // following resumes by itself when the visitor scrolls back to it (owner 2026-12-04)
    var follow = true, fbtn = document.getElementById('ab-follow');
    function onScreen(el) { var r = el.getBoundingClientRect(); return r.top >= 80 && r.bottom <= window.innerHeight - 40; }
    function litEl() { return lit >= 0 && spans[lit] ? spans[lit][0] : null; }
    function setFollow(v) { follow = v; away = false; if (fbtn) fbtn.hidden = v || abAu.paused || !litEl(); }
    function handScroll(e) {
      if (e.type === 'keydown' && (!/^(PageUp|PageDown|ArrowUp|ArrowDown|Home|End| )$/.test(e.key) || /INPUT|SELECT|TEXTAREA|BUTTON/.test(e.target.tagName))) return;
      if (!abAu.paused) setFollow(false);
    }
    ['wheel', 'touchmove', 'keydown'].forEach(function (t) { window.addEventListener(t, handScroll, { passive: true }); });
    // following comes back only after the line was off screen and the visitor scrolled back to it
    var away = false;
    // a scroll the page did not make itself is the visitor's (wheel, touch, keys or dragging the scroll bar)
    var auto = false, autoT;
    function autoScroll(el) { auto = true; clearTimeout(autoT); autoT = setTimeout(function () { auto = false; }, 1200); el.scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' }); }
    window.addEventListener('scrollend', function () { auto = false; });
    // grabbing the scroll bar (or pressing on the page) ends a scroll the page started, so the visitor's own scroll counts at once
    ['mousedown', 'pointerdown'].forEach(function (t) { window.addEventListener(t, function () { auto = false; }, { passive: true }); });
    window.addEventListener('scroll', function () {
      var el = litEl(); if (auto || !el) return;
      if (follow) { if (!abAu.paused && !onScreen(el)) setFollow(false); return; }
      if (!onScreen(el)) away = true; else if (away) setFollow(true);
    }, { passive: true });
    if (fbtn) fbtn.addEventListener('click', function () { setFollow(true); var el = litEl(); if (el) autoScroll(el); });
    function light(t) {
      var k = -1;
      for (var i = 0; i < sents.length; i++) { if (sents[i][2] <= t + 0.05) k = i; else break; }
      if (k === lit) return;
      if (lit >= 0 && spans[lit]) spans[lit].forEach(function (e) { e.classList.remove('reading'); });
      lit = k;
      if (k < 0 || !spans[k]) return;
      spans[k].forEach(function (e) { e.classList.add('reading'); });
      // the whole chapter is on the page (like the story pages); the page follows the sentence being read
      var el = spans[k][0];
      if (follow && !abAu.paused && !onScreen(el)) autoScroll(el);
      else if (!follow && fbtn) fbtn.hidden = abAu.paused;
    }
    function select(i, autoplay) {
      cur = i;
      chs.forEach(function (c, k) { c.parentNode.classList.toggle('current', k === i); c.setAttribute('aria-current', k === i ? 'true' : 'false'); });
      if (chs[i].parentNode.classList.contains('ch-folded')) chs[i].parentNode.classList.remove('ch-folded');
      abAu.src = chs[i].dataset.src; abAu.playbackRate = +speed.value;
      seek.max = chs[i].dataset.dur; seek.value = 0;
      nowEl.textContent = chs[i].textContent;
      time.textContent = '0:00 / ' + fmt(+chs[i].dataset.dur);
      sents = []; spans = []; lit = -1; loadText(i);
      if (autoplay) abAu.play();
    }
    chs.forEach(function (c, k) { c.addEventListener('click', function () { setFollow(true); if (k === cur && !abAu.paused) return; select(k, true); }); });
    play.addEventListener('click', function () { loadText(cur); if (abAu.paused) { setFollow(true); abAu.play(); } else abAu.pause(); });
    abAu.addEventListener('play', function () { play.setAttribute('aria-pressed', 'true'); chs[cur].parentNode.classList.add('current'); });
    abAu.addEventListener('pause', function () { play.setAttribute('aria-pressed', 'false'); if (fbtn) fbtn.hidden = true; });
    abAu.addEventListener('timeupdate', function () {
      if (!dragging) seek.value = abAu.currentTime;
      time.textContent = fmt(abAu.currentTime) + ' / ' + fmt(dur());
      light(abAu.currentTime);
    });
    abAu.addEventListener('ended', function () { if (cur + 1 < chs.length) select(cur + 1, true); else play.setAttribute('aria-pressed', 'false'); });
    seek.addEventListener('input', function () { dragging = true; time.textContent = fmt(+seek.value) + ' / ' + fmt(dur()); });
    seek.addEventListener('change', function () { dragging = false; abAu.currentTime = +seek.value; });
    speed.addEventListener('change', function () { abAu.playbackRate = +speed.value; });
    abAu.addEventListener('ratechange', function () { if (+speed.value !== abAu.playbackRate) abAu.playbackRate = +speed.value; });
    box.addEventListener('click', function (e) {
      var sp = e.target.closest && e.target.closest('.s');
      if (!sp || !sents[+sp.dataset.k]) return;
      setFollow(true); abAu.currentTime = sents[+sp.dataset.k][2]; if (abAu.paused) abAu.play();
    });
    if (location.hash === '#listen') loadText(0);
  }

  /* 5. "Audiobooks" page: the ▶ under a book plays its first chapter in a bar at the bottom of the screen. */
  var qAu = document.getElementById('abq-audio');
  if (qAu) {
    var bar = document.getElementById('ab-bar'), qPlay = document.getElementById('abq-play'), qTime = document.getElementById('abq-time'),
        qTitle = document.getElementById('abq-title'), qCh = document.getElementById('abq-ch'), qOpen = document.getElementById('abq-open'), qBtn = null;
    document.querySelectorAll('.ab-quick').forEach(function (b) {
      b.addEventListener('click', function () {
        if (qBtn === b) { if (qAu.paused) qAu.play(); else qAu.pause(); return; }
        if (qBtn) qBtn.setAttribute('aria-pressed', 'false');
        qBtn = b; qAu.src = b.dataset.src; qTitle.textContent = b.dataset.title; qTitle.lang = b.dataset.lang;
        qCh.textContent = '· ' + b.dataset.ch; qCh.lang = b.dataset.lang; qOpen.href = b.dataset.url; bar.hidden = false; qAu.play();
      });
    });
    qPlay.addEventListener('click', function () { if (qAu.paused) qAu.play(); else qAu.pause(); });
    qAu.addEventListener('play', function () { qPlay.setAttribute('aria-pressed', 'true'); if (qBtn) qBtn.setAttribute('aria-pressed', 'true'); });
    qAu.addEventListener('pause', function () { qPlay.setAttribute('aria-pressed', 'false'); if (qBtn) qBtn.setAttribute('aria-pressed', 'false'); });
    qAu.addEventListener('timeupdate', function () { qTime.textContent = fmt(qAu.currentTime) + ' / ' + fmt(qAu.duration); });
  }
})();
