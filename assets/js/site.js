{
const root = document.documentElement;
root.classList.remove('no-js');
const rtl = root.dir === 'rtl';
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* header: solid after scroll, hide on scroll down */
const hdr = document.querySelector('.hdr');
let lastY = scrollY;
const onScroll = () => {
  const y = scrollY;
  hdr.classList.toggle('solid', y > 10);
  hdr.classList.toggle('hide', y > 300 && y > lastY && !document.body.classList.contains('locked'));
  lastY = y;
};
addEventListener('scroll', onScroll, { passive: true });
onScroll();

/* language menu */
const lang = document.querySelector('.lang');
if (lang) {
  const btn = lang.querySelector('button');
  const setOpen = (o) => { lang.classList.toggle('open', o); btn.setAttribute('aria-expanded', o); };
  btn.addEventListener('click', (e) => { e.stopPropagation(); setOpen(!lang.classList.contains('open')); });
  document.addEventListener('click', (e) => { if (!lang.contains(e.target)) setOpen(false); });
  lang.addEventListener('keydown', (e) => { if (e.key === 'Escape') { setOpen(false); btn.focus(); } });
}

/* mobile drawer with staggered links */
const drawer = document.querySelector('.drawer');
const menuBtn = document.querySelector('.menu-btn');
if (drawer && menuBtn) {
  const links = drawer.querySelectorAll('nav a');
  links.forEach((a, i) => { a.style.transitionDelay = (0.05 + i * 0.05) + 's'; });
  const closeBtn = drawer.querySelector('.drawer-close');
  const open = () => {
    drawer.classList.add('open'); drawer.removeAttribute('inert');
    document.body.classList.add('locked'); menuBtn.setAttribute('aria-expanded', 'true');
    setTimeout(() => closeBtn.focus(), 50);
  };
  const close = () => {
    drawer.classList.remove('open'); drawer.setAttribute('inert', '');
    document.body.classList.remove('locked'); menuBtn.setAttribute('aria-expanded', 'false');
    menuBtn.focus();
  };
  menuBtn.addEventListener('click', open);
  closeBtn.addEventListener('click', close);
  drawer.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') close();
    if (e.key === 'Tab') {
      const f = drawer.querySelectorAll('a,button');
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  drawer.querySelectorAll('a[href^="#"]').forEach((a) => a.addEventListener('click', close));
}

/* reveal on scroll */
const rvs = document.querySelectorAll('.rv');
if (reduce || !('IntersectionObserver' in window)) rvs.forEach((el) => el.classList.add('in'));
else {
  const revealObs = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); revealObs.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  rvs.forEach((el) => revealObs.observe(el));
}

/* count-up for stats (final value already in HTML) */
const counters = document.querySelectorAll('[data-count]');
if (!reduce && 'IntersectionObserver' in window) {
  const countObs = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    countObs.unobserve(e.target);
    const el = e.target, end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    const t0 = performance.now(), dur = 1400;
    const tick = (t) => {
      const p = Math.min(1, (t - t0) / dur), v = end * (1 - Math.pow(1 - p, 3));
      el.textContent = pre + v.toFixed(dec).replace('.', el.dataset.sep || '.') + suf;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }), { threshold: 0.4 });
  counters.forEach((el) => countObs.observe(el));
}

/* tabs with sliding pill */
document.querySelectorAll('.tabs').forEach((tabs) => {
  const btns = [...tabs.querySelectorAll('[role=tab]')];
  const pill = tabs.querySelector('.pill');
  const place = (b) => { pill.style.width = b.offsetWidth + 'px'; pill.style.left = b.offsetLeft + 'px'; };
  const select = (b, focus) => {
    btns.forEach((x) => {
      const on = x === b;
      x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
      const p = document.getElementById(x.getAttribute('aria-controls'));
      p.hidden = !on; p.classList.toggle('show', on);
    });
    place(b); if (focus) b.focus();
    try { history.replaceState(null, '', '#' + b.dataset.hash); } catch (err) {}
  };
  btns.forEach((b, i) => {
    b.addEventListener('click', () => select(b));
    b.addEventListener('keydown', (e) => {
      const fwd = rtl ? 'ArrowLeft' : 'ArrowRight', back = rtl ? 'ArrowRight' : 'ArrowLeft';
      if (e.key === fwd) select(btns[(i + 1) % btns.length], true);
      if (e.key === back) select(btns[(i - 1 + btns.length) % btns.length], true);
    });
  });
  const fromHash = btns.find((b) => b.dataset.hash === location.hash.slice(1));
  select(fromHash || btns[0]);
  addEventListener('resize', () => place(btns.find((b) => b.getAttribute('aria-selected') === 'true')));
  if (document.fonts) document.fonts.ready.then(() => place(btns.find((b) => b.getAttribute('aria-selected') === 'true')));
});

/* science table of contents highlight */
const toc = document.querySelector('.toc');
if (toc && 'IntersectionObserver' in window) {
  const map = new Map([...toc.querySelectorAll('a')].map((a) => [a.getAttribute('href').slice(1), a]));
  const tocObs = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { map.forEach((a) => a.classList.remove('on')); map.get(e.target.id)?.classList.add('on'); }
  }), { rootMargin: '-30% 0px -60% 0px' });
  map.forEach((a, id) => { const s = document.getElementById(id); if (s) tocObs.observe(s); });
}

/* copy buttons */
document.querySelectorAll('[data-copy]').forEach((b) => {
  b.addEventListener('click', async (e) => {
    e.preventDefault(); e.stopPropagation();
    const label = b.textContent;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = b.dataset.done || 'Copied'; }
    catch (err) { b.textContent = b.dataset.copy; }
    setTimeout(() => { b.textContent = label; }, 2200);
  });
});

/* year */
document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

/* hero field: noise passes through a focus reticle and leaves as clear lines */
const field = document.querySelector('.field canvas');
if (field) {
  const ctx = field.getContext('2d');
  let W = 0, H = 0, dpr = 1, parts = [], lanes = [], running = false, t = 0, raf = 0;
  const ss = (a, b, x) => { const k = Math.min(1, Math.max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const mix = (a, b, k) => a + (b - a) * k;
  const resize = () => {
    const r = field.getBoundingClientRect();
    dpr = Math.min(2, devicePixelRatio || 1);
    W = r.width; H = r.height;
    field.width = Math.round(W * dpr); field.height = Math.round(H * dpr);
    const K = W < 600 ? 7 : 11;
    lanes = Array.from({ length: K }, (_, i) => H / 2 + (i - (K - 1) / 2) * (H * 0.36 / (K - 1)));
    const N = Math.round(Math.min(380, Math.max(120, W * H / 2600)));
    parts = Array.from({ length: N }, () => spawn(Math.random() * W));
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = '#070B14'; ctx.fillRect(0, 0, W, H);
  };
  const spawn = (x) => ({
    x, lane: lanes[(Math.random() * lanes.length) | 0],
    ph: Math.random() * 6.28, f: 0.6 + Math.random() * 1.6, a: 0.4 + Math.random() * 0.9,
    v: 0.7 + Math.random() * 1.1, px: null, py: null, o: (Math.random() - 0.5) * H * 0.5,
  });
  const fx = () => W * 0.55;
  const R = () => Math.min(H * 0.26, 120);
  const yOf = (p) => {
    const s = ss(fx() - W * 0.22, fx() + W * 0.02, p.x);
    const spread = (p.lane - H / 2) * mix(2.4, 1, s) + p.o * (1 - s);
    const wob = Math.sin(t * 0.02 * p.f + p.ph + p.x * 0.012) * H * 0.16 * p.a * (1 - s);
    return H / 2 + spread + wob;
  };
  const step = () => {
    t++;
    ctx.fillStyle = 'rgba(7,11,20,0.16)'; ctx.fillRect(0, 0, W, H);
    ctx.save();
    if (rtl) { ctx.translate(W, 0); ctx.scale(-1, 1); }
    ctx.lineWidth = 1.3; ctx.lineCap = 'round';
    for (const p of parts) {
      p.x += p.v * Math.max(0.8, W / 1100);
      const y = yOf(p);
      if (p.px !== null && p.x > p.px) {
        const s = ss(fx() - W * 0.05, fx() + W * 0.08, p.x);
        ctx.strokeStyle = s > 0.5
          ? `rgba(195,241,96,${0.35 + 0.5 * s})`
          : `rgba(${Math.round(mix(150, 43, s * 2))},${Math.round(mix(170, 212, s * 2))},${Math.round(mix(185, 227, s * 2))},${0.34 + 0.3 * s})`;
        ctx.beginPath(); ctx.moveTo(p.px, p.py); ctx.lineTo(p.x, y); ctx.stroke();
      }
      p.px = p.x; p.py = y;
      if (p.x > W + 10) Object.assign(p, spawn(-10 - Math.random() * 40));
    }
    // reticle
    const cx = fx(), cy = H / 2, r = R();
    ctx.strokeStyle = 'rgba(43,212,227,0.9)'; ctx.lineWidth = 2;
    for (let q = 0; q < 4; q++) {
      const a0 = q * Math.PI / 2 + 0.2, a1 = (q + 1) * Math.PI / 2 - 0.2;
      ctx.beginPath(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke();
    }
    ctx.beginPath();
    ctx.moveTo(cx, cy - r - 16); ctx.lineTo(cx, cy - r + 8);
    ctx.moveTo(cx, cy + r - 8); ctx.lineTo(cx, cy + r + 16);
    ctx.stroke();
    ctx.setLineDash([3, 9]); ctx.lineDashOffset = -t * 0.4;
    ctx.strokeStyle = 'rgba(43,212,227,0.35)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(cx, cy, r + 26, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    const pr = 4 + Math.sin(t * 0.06) * 1.2;
    ctx.fillStyle = '#C3F160'; ctx.beginPath(); ctx.arc(cx, cy, pr, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  };
  const loop = () => { if (!running) return; step(); raf = requestAnimationFrame(loop); };
  const start = () => { if (running || reduce) return; running = true; raf = requestAnimationFrame(loop); };
  const stop = () => { running = false; cancelAnimationFrame(raf); };
  resize();
  if (reduce) { for (let i = 0; i < 420; i++) step(); }
  const fieldRO = new ResizeObserver(() => { const was = running; stop(); resize(); if (reduce) { for (let i = 0; i < 420; i++) step(); } else if (was) start(); });
  fieldRO.observe(field);
  const fieldIO = new IntersectionObserver((es) => es.forEach((e) => (e.isIntersecting ? start() : stop())));
  fieldIO.observe(field);
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
}
}
