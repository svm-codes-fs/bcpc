/* Shared behaviour for every page */
(function () {
  const doc = document.documentElement;
  doc.classList.remove('no-js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = !!window.gsap && !reduce;
  const SITE = window.SITE = { reduce, hasGsap, lenis: null };

  /* ---------- header, back-to-top ---------- */
  const header = document.querySelector('header.site');
  const toTop = document.getElementById('toTop');
  let lastY = 0;
  function onScroll(y) {
    if (header) {
      header.classList.toggle('scrolled', y > 10);
      const menuOpen = document.querySelector('.menu li:focus-within');
      header.classList.toggle('hide', y > lastY && y > 400 && !menuOpen);
    }
    if (toTop) toTop.classList.toggle('show', y > 800);
    lastY = y;
  }
  SITE.onScroll = onScroll;

  /* ---------- mobile drawer ---------- */
  const drawer = document.getElementById('drawer');
  const burger = document.getElementById('burger');
  function setDrawer(open) {
    if (!drawer) return;
    drawer.classList.toggle('open', open);
    drawer.setAttribute('aria-hidden', String(!open));
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (SITE.lenis) open ? SITE.lenis.stop() : SITE.lenis.start();
    if (open) drawer.querySelector('[data-close].burger').focus(); else burger.focus();
  }
  if (burger) burger.addEventListener('click', () => setDrawer(true));
  if (drawer) drawer.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', () => setDrawer(false)));

  /* ---------- read more toggles ---------- */
  document.querySelectorAll('[data-toggle-more]').forEach(btn => {
    const target = document.getElementById(btn.getAttribute('aria-controls'));
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      target.classList.toggle('open', open);
      btn.querySelector('span').textContent = open ? 'Read less' : 'Read more';
      setTimeout(() => window.ScrollTrigger && ScrollTrigger.refresh(), 650);
    });
  });

  /* ---------- newsletter (front-end only) ---------- */
  const nl = document.getElementById('nl');
  if (nl) nl.addEventListener('submit', e => {
    e.preventDefault();
    const inp = nl.querySelector('input[type=email]'), msg = nl.querySelector('.nl-msg');
    if (!inp.checkValidity()) { msg.textContent = 'Please enter a valid email address.'; inp.focus(); return; }
    msg.textContent = 'Thank you! You are subscribed to our newsletter.'; inp.value = '';
  });

  /* ---------- grievance forms: validate, then open the visitor's email app ---------- */
  document.querySelectorAll('form[data-mailto]').forEach(form => {
    form.addEventListener('submit', e => {
      e.preventDefault();
      let first = null;
      form.querySelectorAll('.field').forEach(f => {
        const inp = f.querySelector('input,textarea'), err = f.querySelector('.err');
        let msg = '';
        if (inp.required && !inp.value.trim()) msg = 'This field is required.';
        else if (inp.type === 'email' && inp.value && !inp.checkValidity()) msg = 'Enter a valid email address.';
        else if (inp.dataset.phone !== undefined && inp.value && !/^[0-9+\-\s]{7,15}$/.test(inp.value)) msg = 'Enter a valid mobile number.';
        f.classList.toggle('invalid', !!msg);
        inp.setAttribute('aria-invalid', msg ? 'true' : 'false');
        if (err) err.textContent = msg;
        if (msg && !first) first = inp;
      });
      if (first) { first.focus(); return; }
      const lines = [...form.querySelectorAll('.field')].map(f => f.querySelector('label').textContent.replace('*', '').trim() + ': ' + f.querySelector('input,textarea').value.trim());
      const subject = form.dataset.subject + ' – ' + (form.querySelector('[name="your-subject"]').value.trim() || 'Grievance');
      location.href = 'mailto:' + form.dataset.mailto + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      const st = form.querySelector('.form-status');
      if (st) st.textContent = 'Your email app should open with the grievance filled in. Send it from there to complete your submission.';
    });
  });

  /* ---------- lightbox ---------- */
  const lb = document.createElement('div');
  lb.className = 'lb'; lb.setAttribute('data-lenis-prevent', ''); lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Image viewer');
  lb.innerHTML = '<div class="lb-scrim" data-lb-close></div><span class="lb-count"></span>' +
    '<button class="lb-btn lb-close" data-lb-close aria-label="Close image"><svg class="icon"><use href="#i-x"/></svg></button>' +
    '<button class="lb-btn lb-prev" aria-label="Previous image"><svg class="icon"><use href="#i-left"/></svg></button>' +
    '<button class="lb-btn lb-next" aria-label="Next image"><svg class="icon"><use href="#i-right"/></svg></button>' +
    '<figure><img alt=""><figcaption></figcaption></figure>';
  document.body.appendChild(lb);
  const lbImg = lb.querySelector('img'), lbCap = lb.querySelector('figcaption'), lbCount = lb.querySelector('.lb-count');
  let set = [], idx = 0, opener = null;
  function show(i, dir) {
    idx = (i + set.length) % set.length;
    const a = set[idx], cap = a.dataset.cap || '';
    lbImg.src = a.href; lbImg.alt = a.querySelector('img')?.alt || cap;
    lbCap.textContent = cap;
    lbCount.textContent = set.length > 1 ? (idx + 1) + ' / ' + set.length : '';
    lb.querySelector('.lb-prev').hidden = lb.querySelector('.lb-next').hidden = set.length < 2;
    if (hasGsap && dir) gsap.fromTo(lbImg, { x: 60 * dir, opacity: 0 }, { x: 0, opacity: 1, duration: .45, ease: 'expo.out' });
  }
  function openLb(a) {
    const group = a.closest('[data-gallery]') || a.closest('.prose') || document.body;
    set = [...group.querySelectorAll('a.g, a.zoom')];
    opener = a;
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
    if (SITE.lenis) SITE.lenis.stop();
    show(set.indexOf(a));
    if (hasGsap) {
      const r = a.getBoundingClientRect();
      gsap.fromTo(lb.querySelector('.lb-scrim'), { opacity: 0 }, { opacity: 1, duration: .35 });
      lbImg.decode?.().catch(() => {}).finally(() => {
        const f = lbImg.getBoundingClientRect();
        if (!f.width) return;
        gsap.fromTo(lbImg, { x: r.left + r.width / 2 - (f.left + f.width / 2), y: r.top + r.height / 2 - (f.top + f.height / 2), scale: Math.max(r.width / f.width, .2), opacity: .4 },
          { x: 0, y: 0, scale: 1, opacity: 1, duration: .6, ease: 'expo.out' });
      });
      gsap.fromTo('.lb-btn, .lb figcaption, .lb-count', { opacity: 0 }, { opacity: 1, duration: .4, delay: .2 });
    }
    lb.querySelector('.lb-close').focus();
  }
  function closeLb() {
    const done = () => { lb.classList.remove('open'); document.body.style.overflow = ''; if (SITE.lenis) SITE.lenis.start(); if (opener) opener.focus(); };
    if (hasGsap) gsap.to(lb, { opacity: 0, duration: .25, onComplete: () => { gsap.set(lb, { opacity: 1 }); done(); } });
    else done();
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a.g, a.zoom');
    if (a) { e.preventDefault(); openLb(a); }
  });
  lb.addEventListener('click', e => { if (e.target.closest('[data-lb-close]')) closeLb(); });
  lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1, -1));
  lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1, 1));
  document.addEventListener('keydown', e => {
    if (lb.classList.contains('open')) {
      if (e.key === 'Escape') closeLb();
      else if (e.key === 'ArrowRight') show(idx + 1, 1);
      else if (e.key === 'ArrowLeft') show(idx - 1, -1);
      else if (e.key === 'Tab') { // keep focus inside
        const f = [...lb.querySelectorAll('button:not([hidden])')];
        const i = f.indexOf(document.activeElement);
        e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
      }
    } else if (e.key === 'Escape' && drawer && drawer.classList.contains('open')) setDrawer(false);
  });
  // swipe on touch
  let tx = null;
  lb.addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => { if (tx === null) return; const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1); tx = null; });

  /* ---------- page transitions ---------- */
  const curtain = document.querySelector('.curtain');
  function isInternal(a) {
    if (!a || a.target === '_blank' || a.hasAttribute('download') || a.matches('a.g, a.zoom')) return false;
    const href = a.getAttribute('href') || '';
    if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return false;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || /\.(pdf|jpe?g|png|zip)$/i.test(u.pathname)) return false;
    return !(u.pathname === location.pathname && u.hash);
  }
  if (curtain && hasGsap) {
    gsap.set(curtain, { yPercent: 0 });
    curtain.classList.remove('cover');
    gsap.to(curtain, { yPercent: -100, duration: .9, ease: 'expo.inOut', delay: .05 });
    document.addEventListener('click', e => {
      const a = e.target.closest('a');
      if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0 || !isInternal(a)) return;
      e.preventDefault();
      gsap.fromTo(curtain, { yPercent: 100 }, { yPercent: 0, duration: .55, ease: 'expo.in', onComplete: () => { location.href = a.href; } });
    });
    addEventListener('pageshow', e => { if (e.persisted) gsap.set(curtain, { yPercent: -100 }); });
  } else if (curtain) curtain.style.display = 'none';

  /* ---------- sticky sidebar ----------
     A sidebar shorter than the screen sticks below the header. A taller one
     scrolls with the page until its bottom is in view, then sticks there, so
     every card stays reachable and the wheel always scrolls the page. */
  const side = document.querySelector('.side');
  if (side) {
    const fitSide = () => { side.style.top = Math.min(96, innerHeight - side.offsetHeight - 16) + 'px'; };
    fitSide();
    addEventListener('resize', fitSide);
    if (window.ResizeObserver) new ResizeObserver(fitSide).observe(side);
  }

  /* ---------- motion ---------- */
  if (!hasGsap) {
    addEventListener('scroll', () => onScroll(scrollY), { passive: true });
    return;
  }
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  if (window.Lenis) {
    const lenis = SITE.lenis = new Lenis({ lerp: 0.12, wheelMultiplier: 1 });
    lenis.on('scroll', e => { ScrollTrigger.update(); onScroll(e.scroll); });
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href');
      if (id === '#main') return;
      const el = id === '#top' || id === '#' ? 0 : document.querySelector(id);
      if (el === null) return;
      e.preventDefault(); lenis.scrollTo(el, { offset: -80 });
    }));
  } else addEventListener('scroll', () => onScroll(scrollY), { passive: true });

  // progress bar
  gsap.to('.progress', { scaleX: 1, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: .3 } });

  // split headings into words (keeps accessible text via aria-label)
  document.querySelectorAll('.split').forEach(el => {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(p => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w'; w.setAttribute('aria-hidden', 'true');
            const i = document.createElement('span'); i.textContent = p; w.append(i); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    el.setAttribute('aria-label', el.textContent.trim().replace(/\s+/g, ' '));
    walk(el);
  });

  // inner page hero
  const ph = document.querySelector('.page-hero');
  if (ph) {
    const tl = gsap.timeline({ defaults: { ease: 'expo.out' }, delay: .25 });
    tl.from('.ph-bg', { scale: 1.2, opacity: 0, duration: 1.8, ease: 'power3.out' }, 0)
      .from('.crumbs > *', { y: 12, opacity: 0, duration: .6, stagger: .05 }, .1)
      .from('.page-hero .eyebrow', { x: -20, opacity: 0, duration: .7 }, .2)
      .from('.page-hero h1 .w > span', { yPercent: 115, rotate: 3, duration: 1.05, stagger: .06 }, .25)
      .from('.page-hero .lead', { y: 18, opacity: 0, duration: .8 }, .6);
    gsap.to('.ph-bg', { yPercent: 18, ease: 'none', scrollTrigger: { trigger: ph, start: 'top top', end: 'bottom top', scrub: true } });
    gsap.to('.page-hero .container', { y: -40, opacity: .4, ease: 'none', scrollTrigger: { trigger: ph, start: 'top top', end: 'bottom top', scrub: true } });
    gsap.from('.side > *', { x: 40, opacity: 0, duration: .9, ease: 'expo.out', stagger: .12, delay: .6 });
  }

  // heading word reveals
  gsap.utils.toArray('.reveal-split').forEach(h => {
    gsap.from(h.querySelectorAll('.w>span'), { yPercent: 110, duration: 1, ease: 'expo.out', stagger: .05, scrollTrigger: { trigger: h, start: 'top 85%' } });
  });

  // prose blocks reveal in sequence as they enter
  const prose = document.querySelector('.prose');
  if (prose) {
    const blocks = [...prose.children].filter(el => !el.matches('.gal, .testis, .hub, ul.docs, .vm-pair, .form'));
    blocks.forEach(el => el.classList.add('reveal'));
  }
  gsap.set('.reveal', { y: 36, opacity: 0 });
  ScrollTrigger.batch('.reveal', { start: 'top 90%', onEnter: els => gsap.to(els, { y: 0, opacity: 1, duration: .9, ease: 'expo.out', stagger: .08, overwrite: true }) });

  // staggered grids: galleries, doc lists, cards, table rows
  const stagger = (sel, from) => gsap.utils.toArray(sel).forEach(group => {
    const kids = group.children;
    if (!kids.length) return;
    gsap.set(kids, from);
    ScrollTrigger.batch(kids, { start: 'top 92%', onEnter: els => gsap.to(els, { opacity: 1, y: 0, scale: 1, x: 0, duration: .7, ease: 'back.out(1.3)', stagger: .06, overwrite: true }) });
  });
  stagger('.gal', { opacity: 0, y: 30, scale: .94 });
  stagger('ul.docs', { opacity: 0, y: 18 });
  stagger('.hub, .testis, .contact-cards, .vm-pair, .pager', { opacity: 0, y: 30 });
  gsap.utils.toArray('.table-wrap tbody').forEach(tb => {
    gsap.from(tb.children, { opacity: 0, x: -14, duration: .5, ease: 'power2.out', stagger: .025, scrollTrigger: { trigger: tb, start: 'top 88%' } });
  });
  gsap.utils.toArray('.portrait-fig').forEach(f => {
    gsap.from(f, { opacity: 0, x: 50, rotate: 2, duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: f, start: 'top 85%' } });
    gsap.to(f.querySelector('img'), { yPercent: -6, ease: 'none', scrollTrigger: { trigger: f, scrub: true } });
  });

  // magnetic buttons
  if (matchMedia('(hover:hover)').matches) {
    document.querySelectorAll('.magnetic').forEach(b => {
      const xTo = gsap.quickTo(b, 'x', { duration: .5, ease: 'elastic.out(1,.4)' }), yTo = gsap.quickTo(b, 'y', { duration: .5, ease: 'elastic.out(1,.4)' });
      b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); xTo((e.clientX - r.left - r.width / 2) * .25); yTo((e.clientY - r.top - r.height / 2) * .35); });
      b.addEventListener('mouseleave', () => { xTo(0); yTo(0); });
    });
  }
  addEventListener('load', () => ScrollTrigger.refresh());
  // page height changes (lazy images, fonts): recalculate trigger positions once it settles
  if (window.ResizeObserver) {
    let lastH = document.body.scrollHeight, rt;
    ScrollTrigger.addEventListener('refresh', () => { lastH = document.body.scrollHeight; });
    new ResizeObserver(() => {
      clearTimeout(rt);
      rt = setTimeout(() => { if (Math.abs(document.body.scrollHeight - lastH) > 2) ScrollTrigger.refresh(); }, 250);
    }).observe(document.body);
  }
})();
