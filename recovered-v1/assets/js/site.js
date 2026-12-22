/* FANOVA website — interactions. Vanilla JS, no dependencies. */
(function () {
  'use strict';
  var d = document, root = d.documentElement, body = d.body;
  root.classList.remove('no-js'); root.classList.add('js');
  var RTL = root.dir === 'rtl';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* ---- header: solid after scroll, hide on scroll down ---- */
  var hdr = $('.hdr'), lastY = 0, ticking = false;
  function onScrollHdr() {
    var y = window.scrollY;
    if (hdr) {
      hdr.classList.toggle('solid', y > 40);
      if (!body.classList.contains('menu-open')) hdr.classList.toggle('hide', y > 500 && y > lastY + 4);
      if (y < lastY - 4) hdr.classList.remove('hide');
    }
    lastY = y;
  }

  /* ---- menu ---- */
  var burger = $('.burger'), menu = $('#menu');
  function setMenu(open) {
    body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? burger.dataset.close : burger.dataset.open);
    menu.setAttribute('aria-hidden', !open);
    if (open) { hdr.classList.remove('hide'); setTimeout(function () { var a = $('a', menu); a && a.focus(); }, 400); }
  }
  if (burger && menu) {
    burger.addEventListener('click', function () { setMenu(!body.classList.contains('menu-open')); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && body.classList.contains('menu-open')) { setMenu(false); burger.focus(); } });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  }

  /* ---- split headings into words (keeps Arabic joining intact: we only split on spaces) ---- */
  $$('.split').forEach(function (el) {
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/), frag = d.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(' ')); return; }
            var w = d.createElement('span'); w.className = 'w';
            var s = d.createElement('span'); s.style.setProperty('--wd', i++); s.textContent = p;
            w.appendChild(s); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') {
          if (n.classList.contains('w')) return;
          // wrap inline element (em, span) as one unit so styling survives
          if (n.children.length === 0 && !/\s/.test(n.textContent.trim())) {
            var w = d.createElement('span'); w.className = 'w';
            var s = d.createElement('span'); s.style.setProperty('--wd', i++);
            n.parentNode.replaceChild(w, n); s.appendChild(n); w.appendChild(s);
          } else walk(n);
        }
      });
    })(el);
  });

  /* ---- manifesto words ---- */
  var mani = $('.manifesto p');
  if (mani) {
    var hl = (mani.dataset.hl || '').split('|').filter(Boolean);
    var html = mani.innerHTML.split(/(\s+)/).map(function (t) {
      if (/^\s+$/.test(t) || !t) return t;
      var plain = t.replace(/<[^>]+>/g, '').replace(/[.,،؛:]/g, '');
      return '<span class="lw' + (hl.indexOf(plain) > -1 ? ' hl' : '') + '">' + t + '</span>';
    }).join('');
    mani.innerHTML = html;
  }
  var lws = $$('.manifesto .lw');

  /* ---- reveal on intersect ---- */
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }) : null;
  $$('.rv,.rv-fade,.split,.clip,.drawline,.step').forEach(function (el) { io && !reduce ? io.observe(el) : el.classList.add('in'); });

  /* ---- story paragraphs light up when centred ---- */
  var storyPs = $$('.story-text p');
  if (storyPs.length && 'IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.target.classList.toggle('on', e.isIntersecting); });
    }, { rootMargin: '-38% 0px -38% 0px' });
    storyPs.forEach(function (p) { so.observe(p); });
  }

  /* ---- parallax + scroll-driven effects ---- */
  var px = $$('[data-px]');
  var hs = $('.hscroll'), track = hs && $('.track', hs), bar = hs && $('.bar i', hs);
  var hsOn = false;
  function sizeH() {
    if (!hs) return;
    hsOn = window.innerWidth > 900 && !reduce;
    if (!hsOn) { hs.style.height = ''; track.style.transform = ''; return; }
    var dist = track.scrollWidth - window.innerWidth;
    hs.style.height = (window.innerHeight + Math.max(0, dist)) + 'px';
    hs.dataset.dist = Math.max(0, dist);
  }
  function frame() {
    ticking = false;
    onScrollHdr();
    var vh = window.innerHeight;
    if (!reduce) {
      px.forEach(function (el) {
        var r = el.parentElement.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        var p = (r.top + r.height / 2 - vh / 2) / vh;
        el.style.transform = 'translate3d(0,' + (p * -parseFloat(el.dataset.px) * 100).toFixed(2) + 'px,0)';
      });
    }
    if (lws.length) {
      var box = mani.getBoundingClientRect();
      var prog = (vh * 0.78 - box.top) / (box.height + vh * 0.25);
      var n = Math.round(Math.max(0, Math.min(1, prog)) * lws.length * 1.08);
      for (var i = 0; i < lws.length; i++) lws[i].classList.toggle('on', i < n || reduce);
    }
    if (hsOn) {
      var r2 = hs.getBoundingClientRect(), dist = +hs.dataset.dist;
      var p2 = Math.max(0, Math.min(1, -r2.top / Math.max(1, dist)));
      track.style.transform = 'translate3d(' + (RTL ? 1 : -1) * p2 * dist + 'px,0,0)';
      if (bar) bar.style.transform = 'scaleX(' + p2 + ')';
    }
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', function () { sizeH(); req(); });
  window.addEventListener('load', function () { sizeH(); req(); });
  sizeH(); frame();

  /* ---- hero mark: gentle pointer parallax ---- */
  var mark = $('.hero .mark');
  if (mark && !reduce && window.matchMedia('(hover:hover)').matches) {
    $('.hero').addEventListener('pointermove', function (e) {
      var x = e.clientX / window.innerWidth - .5, y = e.clientY / window.innerHeight - .5;
      mark.style.transform = 'translate3d(' + (x * 14).toFixed(1) + 'px,' + (y * 10).toFixed(1) + 'px,0)';
    });
  }

  /* ---- floating image on index lists ---- */
  var follow = $('.follow');
  if (follow && window.matchMedia('(hover:hover)').matches && !reduce) {
    var imgs = $$('img', follow), fx = 0, fy = 0, tx = 0, ty = 0, raf = null;
    var loop = function () {
      fx += (tx - fx) * .14; fy += (ty - fy) * .14;
      follow.style.transform = 'translate3d(' + fx + 'px,' + fy + 'px,0) translate(-50%,-50%) scale(' + (follow.classList.contains('on') ? 1 : .85) + ')';
      raf = requestAnimationFrame(loop);
    };
    $$('[data-follow]').forEach(function (a) {
      a.addEventListener('pointerenter', function (e) {
        tx = fx = e.clientX + (RTL ? -170 : 170); ty = fy = e.clientY;
        imgs.forEach(function (im) { im.classList.toggle('on', im.dataset.k === a.dataset.follow); });
        follow.classList.add('on'); if (!raf) loop();
      });
      a.addEventListener('pointermove', function (e) { tx = e.clientX + (RTL ? -170 : 170); ty = e.clientY; });
      a.addEventListener('pointerleave', function () { follow.classList.remove('on'); });
    });
  }

  /* ---- accordion (services) ---- */
  $$('.acc-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var item = b.closest('.acc-item'), open = !item.classList.contains('open');
      item.classList.toggle('open', open); b.setAttribute('aria-expanded', open);
      $('.acc-panel', item).setAttribute('aria-hidden', !open);
    });
  });
  // open a service from #hash
  function openHash() {
    var h = location.hash.slice(1); if (!h) return;
    var t = d.getElementById(h);
    if (t && t.classList.contains('acc-item') && !t.classList.contains('open')) $('.acc-btn', t).click();
  }
  openHash(); window.addEventListener('hashchange', openHash);

  /* ---- contact form ---- */
  var form = $('#contact-form');
  if (form) {
    var q = new URLSearchParams(location.search).get('interest');
    if (q) { var r = form.querySelector('input[name=interest][value="' + q + '"]'); if (r) r.checked = true; }
    var msgs = JSON.parse(form.dataset.msgs);
    var check = function (f) {
      var el = $('input,select,textarea', f), err = $('.err', f), m = '';
      if (!el) return true;
      if (el.required && !el.value.trim()) m = msgs.required;
      else if (el.type === 'email' && el.value && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value)) m = msgs.email;
      else if (el.type === 'tel' && el.value && !/^[+\d\s()-]{7,}$/.test(el.value)) m = msgs.phone;
      f.classList.toggle('bad', !!m); if (err) err.textContent = m;
      el.setAttribute('aria-invalid', !!m);
      return !m;
    };
    $$('.field', form).forEach(function (f) {
      var el = $('input,select,textarea', f); if (!el) return;
      el.addEventListener('blur', function () { if (el.value) check(f); });
      el.addEventListener('input', function () { if (f.classList.contains('bad')) check(f); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.website && form.website.value) return; // honeypot
      var ok = $$('.field', form).map(check).every(Boolean);
      if (!ok) { var bad = $('.field.bad input,.field.bad select,.field.bad textarea', form); bad && bad.focus(); return; }
      var data = new FormData(form), endpoint = form.getAttribute('action');
      var done = function () {
        form.hidden = true; var okEl = $('.form-ok'); okEl.classList.add('on'); okEl.focus();
      };
      if (endpoint && endpoint.indexOf('http') === 0) {
        var btn = $('button[type=submit]', form); btn.disabled = true;
        fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
          .then(function (r) { if (!r.ok) throw 0; done(); })
          .catch(function () { btn.disabled = false; $('.form-fail').hidden = false; });
      } else {
        // No form service configured yet: hand the message to the visitor's email app.
        var lines = [];
        data.forEach(function (v, k) { if (k !== 'website' && v) lines.push(k + ': ' + v); });
        location.href = 'mailto:' + form.dataset.to + '?subject=' + encodeURIComponent(msgs.subject) + '&body=' + encodeURIComponent(lines.join('\n'));
        done();
      }
    });
  }

  /* ---- year ---- */
  $$('[data-year]').forEach(function (el) {
    var y = String(new Date().getFullYear());
    el.textContent = RTL ? y.replace(/\d/g, function (c) { return '٠١٢٣٤٥٦٧٨٩'[c]; }) : y;
  });
})();
