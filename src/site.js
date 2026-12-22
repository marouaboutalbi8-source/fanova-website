/* FANOVA v2 — small, dependency-free. */
(() => {
  const d = document, root = d.documentElement, rtl = root.dir === 'rtl';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  requestAnimationFrame(() => setTimeout(() => root.classList.add('ready'), 60));

  // header: transparent over dark heroes, solid after scroll, hides on scroll down
  const hdr = d.querySelector('[data-hdr]');
  let lastY = 0;
  const onScroll = () => {
    const y = scrollY;
    hdr.classList.toggle('solid', y > 40);
    hdr.classList.toggle('hide', y > 500 && y > lastY && !root.classList.contains('menu-open'));
    lastY = y;
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // mobile menu
  const burger = d.querySelector('[data-burger]'), menu = d.querySelector('[data-menu]');
  burger?.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open); menu.hidden = !open;
    root.classList.toggle('menu-open', open); d.body.style.overflow = open ? 'hidden' : '';
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('menu-open')) burger.click(); });

  // reveal
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  d.querySelectorAll('.rv, .sig').forEach(el => io.observe(el));

  // statement: words light up as it scrolls through
  d.querySelectorAll('[data-lit]').forEach(el => {
    el.innerHTML = el.textContent.trim().split(/\s+/).map(w => `<span class="w">${w}</span>`).join(' ');
    if (reduce) return;
    const ws = [...el.querySelectorAll('.w')];
    const tick = () => {
      const r = el.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .35)));
      const n = Math.round(p * ws.length);
      ws.forEach((w, i) => w.classList.toggle('on', i < n));
    };
    addEventListener('scroll', tick, { passive: true }); tick();
  });

  // gentle parallax on full-bleed backgrounds
  if (!reduce) {
    const pars = [...d.querySelectorAll('.doha-bg img, .pp-bg img, .cta-bg img')];
    const par = () => pars.forEach(img => {
      const r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      img.style.setProperty('--py', `${(r.top / innerHeight) * -60 - 40}px`);
    });
    addEventListener('scroll', par, { passive: true }); par();
  }

  // testimonial rail
  d.querySelectorAll('[data-rail]').forEach(rail => {
    const sec = rail.closest('section');
    const step = () => (rail.querySelector('.rail-i')?.offsetWidth || 400) + 24;
    const go = dir => rail.scrollBy({ left: (rtl ? -dir : dir) * step(), behavior: reduce ? 'auto' : 'smooth' });
    sec.querySelector('[data-rail-next]')?.addEventListener('click', () => go(1));
    sec.querySelector('[data-rail-prev]')?.addEventListener('click', () => go(-1));
  });

  // contact form: validate, then hand over to the visitor's mail app (no backend yet)
  const form = d.querySelector('[data-form]');
  form?.addEventListener('submit', e => {
    e.preventDefault();
    let ok = true;
    form.querySelectorAll('[required]').forEach(f => {
      const bad = !f.value.trim() || (f.type === 'email' && !/^\S+@\S+\.\S+$/.test(f.value));
      f.closest('.fld').classList.toggle('err', bad); if (bad) ok = false;
    });
    const msg = form.querySelector('[data-msg]');
    if (!ok) { msg.textContent = rtl ? 'يرجى استكمال الحقول المطلوبة.' : 'Please complete the required fields.'; return; }
    const v = n => form.elements[n]?.value || '';
    const topic = form.querySelector('input[name=topic]:checked')?.value || '';
    const body = `${v('msg')}\n\n${v('name')}\n${v('org')}\n${v('email')}\n${v('phone')}`;
    location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent('FANOVA · ' + topic)}&body=${encodeURIComponent(body)}`;
    msg.textContent = rtl ? 'شكرًا لكم. فتحنا بريدكم لإرسال الرسالة.' : 'Thank you. Your email app has opened with your message.';
  });

  d.querySelector('[data-top]')?.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
})();
