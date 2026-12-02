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

/* motion pack: prepared before reveal so the first frame is already in its start state */
if (!reduce) {
  /* headings rise word by word (split on spaces only, so Arabic letters stay joined) */
  document.querySelectorAll('.sec-head h2, .phero h1').forEach((h) => {
    if (h.querySelector('*')) return;
    const words = h.textContent.trim().split(/\s+/);
    h.textContent = '';
    words.forEach((w, i) => {
      const s = document.createElement('span');
      s.className = 'w'; s.style.setProperty('--i', i); s.textContent = w;
      h.append(s, i < words.length - 1 ? ' ' : '');
    });
    h.classList.add('wr');
    if (!h.closest('.rv')) h.classList.add('rv');
  });
  /* icons draw themselves in when their card appears */
  document.querySelectorAll('.card .ico svg, .step .dot svg, .phase .dot svg').forEach((svg) => {
    svg.querySelectorAll('path,circle,rect,line,polyline').forEach((p) => p.setAttribute('pathLength', '100'));
    svg.classList.add('js-draw');
  });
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
const countUp = (el, dur = 1400) => {
  const end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
  const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
  const t0 = performance.now();
  const tick = (t) => {
    const p = Math.min(1, (t - t0) / dur), v = end * (1 - Math.pow(1 - p, 3));
    el.textContent = pre + v.toFixed(dec).replace('.', el.dataset.sep || '.') + suf;
    if (p < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
};
const counters = document.querySelectorAll('.slide.on [data-count], [data-count]:not(.slide [data-count])');
if (!reduce && 'IntersectionObserver' in window) {
  const countObs = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    countObs.unobserve(e.target);
    countUp(e.target);
  }), { threshold: 0.4 });
  counters.forEach((el) => countObs.observe(el));
}

/* rotating fact cards + research feed (one pause button controls both) */
const statsBox = document.querySelector('.stats');
if (statsBox) {
  const ROT = 7000, cards = [...statsBox.querySelectorAll('.stat[data-rot]')];
  const feed = document.querySelector('.feed'), btn = feed && feed.querySelector('.feed-btn');
  let paused = false, visible = false, hover = false;
  cards.forEach((c) => c.style.setProperty('--rot', ROT + 'ms'));
  const state = cards.map((c, k) => ({ c, i: 0, next: 0, delay: k * 1800 }));
  const rtl = document.documentElement.dir === 'rtl';
  const show = (s, n, dir = 1) => {
    const slides = s.c.querySelectorAll('.slide'), dots = s.c.querySelectorAll('.dot');
    if (slides.length < 2) return;
    n = (n + slides.length) % slides.length;
    if (n === s.i) return;
    s.c.style.setProperty('--d', dir);
    const old = slides[s.i];
    old.classList.remove('on'); old.classList.add('out'); old.setAttribute('aria-hidden', 'true');
    setTimeout(() => old.classList.remove('out'), 600);
    s.i = n;
    const cur = slides[s.i];
    cur.classList.add('on'); cur.removeAttribute('aria-hidden');
    dots.forEach((d, j) => { d.classList.toggle('on', j === s.i); if (j === s.i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    const cnt = s.c.querySelector('.cnt b'); if (cnt) cnt.textContent = s.i + 1;
    s.c.classList.remove('swap'); void s.c.offsetWidth; s.c.classList.add('swap');
    const b = cur.querySelector('[data-count]');
    if (b && !reduce) countUp(b, 1100);
  };
  const restartBar = (s) => { s.c.classList.remove('run'); void s.c.offsetWidth; s.c.classList.add('run'); };
  const running = () => !paused && visible && !hover && !document.hidden;
  let last = performance.now();
  const loop = (t) => {
    const dt = t - last; last = t;
    if (running()) state.forEach((s) => {
      if (s.delay > 0) { s.delay -= dt; if (s.delay <= 0) restartBar(s); return; }
      s.next += dt;
      if (s.next >= ROT) { s.next = 0; show(s, s.i + 1); restartBar(s); }
    });
    statsBox.classList.toggle('paused', !running());
    requestAnimationFrame(loop);
  };
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => { visible = es[0].isIntersecting; }, { threshold: 0.25 }).observe(statsBox);
  } else visible = true;
  statsBox.addEventListener('pointerenter', (ev) => { if (ev.pointerType === 'mouse') hover = true; });
  statsBox.addEventListener('pointerleave', () => { hover = false; });
  statsBox.addEventListener('focusin', () => { hover = true; });
  statsBox.addEventListener('focusout', () => { hover = false; });
  const go = (s, step) => { show(s, s.i + step, step); s.next = 0; s.delay = 0; restartBar(s); };
  state.forEach((s) => {
    const c = s.c;
    c.querySelector('.next').addEventListener('click', () => go(s, 1));
    c.querySelector('.prev').addEventListener('click', () => go(s, -1));
    c.querySelectorAll('.dot').forEach((d, j) => d.addEventListener('click', () => {
      if (j !== s.i) { show(s, j, j > s.i ? 1 : -1); s.next = 0; s.delay = 0; restartBar(s); }
    }));
    c.addEventListener('keydown', (ev) => {
      const fwd = rtl ? 'ArrowLeft' : 'ArrowRight', back = rtl ? 'ArrowRight' : 'ArrowLeft';
      if (ev.key === fwd) { ev.preventDefault(); go(s, 1); } else if (ev.key === back) { ev.preventDefault(); go(s, -1); }
    });
    /* swipe / drag: the fact follows the finger, then moves on */
    let x0 = null, y0 = 0, dx = 0, id = null, horiz = null;
    c.addEventListener('pointerdown', (ev) => {
      if (ev.button !== 0 || ev.target.closest('button,a')) return;
      x0 = ev.clientX; y0 = ev.clientY; dx = 0; id = ev.pointerId; horiz = null;
    });
    c.addEventListener('pointermove', (ev) => {
      if (x0 === null || ev.pointerId !== id) return;
      const mx = ev.clientX - x0, my = ev.clientY - y0;
      if (horiz === null && Math.abs(mx) + Math.abs(my) > 8) {
        horiz = Math.abs(mx) > Math.abs(my);
        if (horiz) { c.setPointerCapture(id); c.classList.add('drag'); hover = true; } else { x0 = null; return; }
      }
      if (!horiz) return;
      dx = mx;
      c.style.setProperty('--dx', dx * 0.6 + 'px');
      c.style.setProperty('--fade', Math.min(0.6, Math.abs(dx) / 400));
    });
    const end = () => {
      if (x0 === null) return;
      x0 = null;
      if (!horiz) return;
      c.classList.remove('drag'); c.style.setProperty('--dx', '0px'); c.style.removeProperty('--fade');
      hover = false;
      if (Math.abs(dx) > 40) {
        const toNext = rtl ? dx > 0 : dx < 0;
        go(s, toNext ? 1 : -1);
      }
    };
    c.addEventListener('pointerup', end);
    c.addEventListener('pointercancel', end);
  });
  /* first time the cards appear, nudge them so it is clear they move */
  if (!reduce && 'IntersectionObserver' in window) {
    const nObs = new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return;
      nObs.disconnect();
      setTimeout(() => cards.forEach((c, k) => setTimeout(() => c.animate(
        [{ transform: 'translateX(0)' }, { transform: `translateX(${rtl ? 14 : -14}px)` }, { transform: 'translateX(0)' }],
        { duration: 700, easing: 'cubic-bezier(.2,.8,.2,1)' }), k * 160)), 900);
    }, { threshold: 0.5 });
    nObs.observe(statsBox);
  }
  if (btn) btn.addEventListener('click', () => {
    paused = !paused;
    btn.setAttribute('aria-pressed', String(paused));
    btn.setAttribute('aria-label', paused ? btn.dataset.play : btn.dataset.pause);
    feed.classList.toggle('paused', paused);
  });
  /* reduced motion: no automatic rotation, tapping still works */
  if (reduce) { paused = true; if (btn) btn.hidden = true; }
  requestAnimationFrame(loop);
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

/* hero field: "pressure -> lock-on -> clarity".
   Noisy trails stream toward a focus reticle. Every few seconds a pressure wave
   sweeps in and shakes the noise; the reticle loosens, then snaps shut and locks,
   and the exit lanes fire bright signal pulses: clear decisions under pressure.
   The reticle drifts toward the pointer. Static frame for reduced motion. */
const field = document.querySelector('.field canvas');
if (field) {
  const wrap = field.parentElement;
  const tagM = wrap.querySelector('.field-tag.m');
  const ctx = field.getContext('2d');
  let W = 0, H = 0, dpr = 1, parts = [], dots = [], pulses = [], running = false, raf = 0;
  let t = 0, last = 0, fy = 0, ty = 0, wave = -1, lockAt = -9, nextWave = 2.2, spin = 0;
  const K = () => (W < 600 ? 7 : 11);
  const ss = (a, b, x) => { const k = Math.min(1, Math.max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const mix = (a, b, k) => a + (b - a) * k;
  let fxr = 0.56;
  const fx = () => W * fxr;
  const R = () => Math.min(H * 0.27, 128);
  const gap = () => (R() * 0.9) / (K() - 1);
  const E = 5;
  const laneY = (j) => fy + (j - (E - 1) / 2) * (R() * 0.9) / (E - 1);
  const spawn = (x) => ({
    x, lane: (Math.random() * K()) | 0, ph: Math.random() * 6.28, f: 0.6 + Math.random() * 1.6,
    a: 0.5 + Math.random() * 0.6, al: 0.25 + Math.random() * 0.35, o: (Math.random() - 0.5),
  });
  const resize = () => {
    const r = field.getBoundingClientRect();
    dpr = Math.min(2, devicePixelRatio || 1);
    W = r.width; H = r.height;
    field.width = Math.round(W * dpr); field.height = Math.round(H * dpr);
    fxr = parseFloat(getComputedStyle(wrap).getPropertyValue('--fx')) || (W < 600 ? 0.6 : 0.56);
    fy = ty = H / 2;
    const N = W < 600 ? 16 : 30;
    parts = Array.from({ length: N }, () => spawn(0));
    dots = Array.from({ length: N * 2 }, () => ({ x: Math.random() * W * 0.5, v: 1.4 + Math.random() * 0.8, p: parts[(Math.random() * N) | 0] }));
    pulses = [];
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.fillStyle = '#070B14'; ctx.fillRect(0, 0, W, H);
  };
  // pressure envelope at x: strong just behind the wave front, fading after the lock
  const press = (x) => {
    let p = 0;
    if (wave >= 0) { const d = wave - x; if (d > 0) p = Math.exp(-d / (W * 0.18)); }
    const since = t - lockAt;
    if (since >= 0 && since < 1.2) p = Math.max(p * (1 - since / 1.2), 0);
    return p;
  };
  const yOf = (p, x) => {
    const cx = fx(), s = ss(cx - W * 0.24, cx - R() * 0.2, x);
    const lane = fy + (p.lane - (K() - 1) / 2) * gap();
    const pr = press(x);
    const spread = (lane - fy) * mix(2.6, 1, s) + p.o * H * 0.4 * (1 - s);
    const wob = Math.sin(t * 0.55 * p.f + p.ph + x * 0.007) * H * 0.1 * p.a * (1 - s) * (1 + pr * 1.1);
    const c = ss(cx - R() * 0.95, cx - 6, x);
    return mix(fy + spread + wob, fy, c);
  };
  const lock = () => {
    lockAt = t; wave = -1;
    for (let j = 0; j < E; j++) pulses.push({ lane: j, x: fx() + R() * 1.25, v: 2.6 + Math.random() * 0.8 });
    if (tagM) { tagM.classList.remove('lock'); void tagM.offsetWidth; tagM.classList.add('lock'); }
  };
  const step = (dt) => {
    t += dt; spin += dt * 0.25;
    fy += (ty - fy) * Math.min(1, dt * 3);
    const cx = fx(), r0 = R();
    // pressure wave timing
    if (wave < 0 && t > nextWave && t - lockAt > 1.5) wave = 0;
    if (wave >= 0) { wave += dt * W * 0.55; if (wave >= cx - r0) { lock(); nextWave = t + 5 + Math.random() * 2; } }

    ctx.fillStyle = '#070B14'; ctx.fillRect(0, 0, W, H);
    ctx.save();
    if (rtl) { ctx.translate(W, 0); ctx.scale(-1, 1); }
    const sinceLock = t - lockAt;
    const glow = sinceLock < 1 ? 1 - sinceLock : 0;

    // pressure wave front: a thin bright line sweeping in
    if (wave >= 0) {
      ctx.strokeStyle = 'rgba(234,245,248,0.22)'; ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(wave, 0); ctx.quadraticCurveTo(wave + 40, fy, wave, H); ctx.stroke();
    }

    // noise: smooth strands that wave freely, then settle into the reticle
    const xe = cx - 6;
    const sg0 = ctx.createLinearGradient(0, 0, xe, 0);
    sg0.addColorStop(0, 'rgba(150,170,185,0)'); sg0.addColorStop(0.35, 'rgba(150,170,185,0.5)');
    sg0.addColorStop(0.8, 'rgba(120,200,215,0.8)'); sg0.addColorStop(1, 'rgba(43,212,227,1)');
    ctx.strokeStyle = sg0; ctx.lineWidth = 1; ctx.lineJoin = 'round';
    for (const p of parts) {
      ctx.globalAlpha = p.al;
      ctx.beginPath();
      for (let x = 0; x <= xe; x += 7) { const y = yOf(p, x); if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
    // travelling sparks show the direction of flow
    const sp = Math.max(0.8, W / 1100) * dt * 60;
    for (const d of dots) {
      d.x += d.v * sp * (1 + press(d.x) * 0.4);
      if (d.x > xe) { d.x = -Math.random() * W * 0.3; d.p = parts[(Math.random() * parts.length) | 0]; }
      if (d.x < 0) continue;
      const k = d.x / xe;
      ctx.fillStyle = `rgba(234,245,248,${(0.15 + 0.6 * k).toFixed(3)})`;
      ctx.beginPath(); ctx.arc(d.x, yOf(d.p, d.x), 1.3, 0, Math.PI * 2); ctx.fill();
    }

    // clean exit lines: few, thin, short, fading out
    const ex0 = cx + r0 * 1.05, exL = Math.max(40, Math.min(W - ex0 - 6, r0 * 1.8));
    const eg = ctx.createLinearGradient(cx, 0, ex0 + exL, 0);
    eg.addColorStop(0, `rgba(195,241,96,${(0.55 + 0.35 * glow).toFixed(3)})`);
    eg.addColorStop(0.45, `rgba(195,241,96,${(0.4 + 0.4 * glow).toFixed(3)})`); eg.addColorStop(1, 'rgba(195,241,96,0)');
    ctx.strokeStyle = eg; ctx.lineWidth = 1;
    for (let j = 0; j < E; j++) {
      const y = laneY(j);
      ctx.beginPath(); ctx.moveTo(cx + 6, fy);
      ctx.bezierCurveTo(cx + r0 * 0.45, fy, cx + r0 * 0.55, y, ex0, y);
      ctx.lineTo(ex0 + exL, y); ctx.stroke();
    }
    // small signal pulses gliding out along them
    if (Math.random() < dt * 1.2) pulses.push({ lane: (Math.random() * E) | 0, x: ex0, v: 1.6 + Math.random() * 1.2 });
    pulses = pulses.filter((q) => q.x < ex0 + exL);
    for (const q of pulses) {
      q.x += q.v * sp;
      const k = (q.x - ex0) / exL, y = laneY(q.lane);
      ctx.fillStyle = `rgba(214,247,143,${(0.9 * (1 - k)).toFixed(3)})`;
      ctx.beginPath(); ctx.arc(q.x, y, 1.8, 0, Math.PI * 2); ctx.fill();
    }

    // reticle: loosens under pressure, snaps shut on lock (with overshoot)
    const incoming = wave >= 0 ? ss(0, cx - r0, wave) : 0;
    let k = incoming * 0.22;
    if (sinceLock >= 0 && sinceLock < 0.6) { const q = sinceLock / 0.6; k = -0.08 * Math.sin(q * Math.PI) * (1 - q); }
    const r = r0 * (1 + k);
    // scanning sweep
    ctx.save(); ctx.translate(cx, fy); ctx.rotate(spin * 2.4);
    const sg = ctx.createLinearGradient(0, 0, r0, 0);
    sg.addColorStop(0, 'rgba(43,212,227,0)'); sg.addColorStop(1, 'rgba(43,212,227,0.22)');
    ctx.fillStyle = sg; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, r0 * 0.9, -0.5, 0); ctx.closePath(); ctx.fill();
    ctx.restore();
    // bracket arcs
    const lockCol = glow > 0 ? `rgba(${Math.round(mix(43, 195, glow))},${Math.round(mix(212, 241, glow))},${Math.round(mix(227, 96, glow))},0.95)` : 'rgba(43,212,227,0.92)';
    ctx.strokeStyle = lockCol; ctx.lineWidth = 2.4 + glow * 1.2;
    const rot = spin * 0.6 + incoming * 0.9;
    for (let q = 0; q < 4; q++) {
      const a0 = rot + q * Math.PI / 2 + 0.22, a1 = rot + (q + 1) * Math.PI / 2 - 0.22;
      ctx.beginPath(); ctx.arc(cx, fy, r, a0, a1); ctx.stroke();
    }
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(cx, fy - r - 18); ctx.lineTo(cx, fy - r + 9);
    ctx.moveTo(cx, fy + r - 9); ctx.lineTo(cx, fy + r + 18);
    ctx.moveTo(cx - r - 18, fy); ctx.lineTo(cx - r + 9, fy);
    ctx.moveTo(cx + r - 9, fy); ctx.lineTo(cx + r + 18, fy);
    ctx.stroke();
    ctx.setLineDash([3, 9]); ctx.lineDashOffset = -spin * 40;
    ctx.strokeStyle = 'rgba(43,212,227,0.35)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(cx, fy, r0 + 28, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    // lock shockwave
    if (sinceLock >= 0 && sinceLock < 1.1) {
      const q = sinceLock / 1.1;
      ctx.strokeStyle = `rgba(195,241,96,${(0.6 * (1 - q)).toFixed(3)})`; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(cx, fy, r0 * (1 + q * 1.6), 0, Math.PI * 2); ctx.stroke();
    }
    // core
    const pr2 = 4 + Math.sin(t * 3.6) * 1.2 + glow * 4;
    ctx.fillStyle = '#C3F160'; ctx.beginPath(); ctx.arc(cx, fy, pr2, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(195,241,96,0.35)'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.arc(cx, fy, pr2 + 7 + glow * 6, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  };
  const loop = (now) => {
    if (!running) return;
    const dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
    step(dt); raf = requestAnimationFrame(loop);
  };
  const start = () => { if (running || reduce) return; running = true; last = 0; raf = requestAnimationFrame(loop); };
  const stop = () => { running = false; cancelAnimationFrame(raf); };
  const still = () => { for (let i = 0; i < 360; i++) step(1 / 60); wave = -1; };
  resize();
  if (reduce) still();
  // reticle drifts toward the pointer (vertical only, gently)
  const zone = field.closest('.stage') || wrap;
  zone.addEventListener('pointermove', (e) => {
    const r = field.getBoundingClientRect();
    ty = H / 2 + Math.max(-1, Math.min(1, (e.clientY - r.top - H / 2) / (H / 2))) * H * 0.12;
  });
  zone.addEventListener('pointerleave', () => { ty = H / 2; });
  const fieldRO = new ResizeObserver(() => { const was = running; stop(); resize(); if (reduce) still(); else if (was) start(); });
  fieldRO.observe(field);
  const fieldIO = new IntersectionObserver((es) => es.forEach((e) => (e.isIntersecting ? start() : stop())));
  fieldIO.observe(field);
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
}

/* motion pack: scroll progress, card spotlight, method line */
if (!reduce) {
  const bar = document.createElement('div');
  bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.prepend(bar);
  const steps = document.querySelector('.steps');
  const stepEls = steps ? [...steps.querySelectorAll('.step')] : [];
  let ticking = false;
  const frame = () => {
    ticking = false;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.setProperty('--sp', max > 0 ? Math.min(1, scrollY / max) : 0);
    if (steps) {
      const r = steps.getBoundingClientRect();
      const p = Math.max(0, Math.min(1, (innerHeight * 0.75 - r.top) / (r.height + innerHeight * 0.25)));
      steps.style.setProperty('--fp', p.toFixed(3));
      stepEls.forEach((el, i) => el.classList.toggle('lit', p >= (stepEls.length > 1 ? i / (stepEls.length - 1) : 0) - 0.02));
    }
  };
  const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } };
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', req);
  frame();
  if (matchMedia('(hover: hover)').matches) {
    document.addEventListener('pointermove', (ev) => {
      const c = ev.target.closest && ev.target.closest('.card,.stat,.pcard,.aud a');
      if (!c) return;
      const r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (ev.clientX - r.left) + 'px');
      c.style.setProperty('--my', (ev.clientY - r.top) + 'px');
    }, { passive: true });
  }
}
}
