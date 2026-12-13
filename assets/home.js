/* Home page only: hero slider, intro, counters, pinned gallery */
(function () {
  const SITE = window.SITE || {};

  // hero slider
  const slides = [...document.querySelectorAll('#slides img')];
  let si = 0, timer;
  function go(n) { slides[si].classList.remove('on'); si = (n + slides.length) % slides.length; void slides[si].offsetWidth; slides[si].classList.add('on'); }
  function auto() { clearInterval(timer); timer = setInterval(() => go(si + 1), 6500); }
  document.getElementById('next').onclick = () => { go(si + 1); auto(); };
  document.getElementById('prev').onclick = () => { go(si - 1); auto(); };
  if (!SITE.reduce) auto();

  if (!SITE.hasGsap) return;

  const tl = gsap.timeline({ defaults: { ease: 'expo.out' }, delay: .3 });
  tl.from('.hero-slides', { scale: 1.15, duration: 2.2, ease: 'power3.out' }, 0)
    .from('.hero .eyebrow', { y: 20, opacity: 0, duration: .8 }, .2)
    .from('#hero-title .w>span', { yPercent: 110, rotate: 4, duration: 1.1, stagger: .07 }, .3)
    .from('.hero .lead', { y: 24, opacity: 0, duration: .9 }, .8)
    .from('.hero-cta>*', { y: 20, opacity: 0, duration: .8, stagger: .1 }, .95)
    .from('.hero-stats>div', { y: 30, opacity: 0, duration: .9, stagger: .08 }, 1.1);

  gsap.to('.hero-inner', { yPercent: -12, opacity: .3, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });

  document.querySelectorAll('.count').forEach(c => {
    const to = +c.dataset.to, plain = c.hasAttribute('data-plain'), o = { v: plain ? to - 40 : 0 };
    gsap.to(o, { v: to, duration: 2.2, ease: 'power2.out', delay: 1.6, onUpdate: () => c.textContent = plain ? Math.round(o.v) : Math.round(o.v).toLocaleString('en-IN') });
  });

  gsap.from('.reveal-l', { x: -60, opacity: 0, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.reveal-l', start: 'top 80%' } });
  gsap.from('.portrait .tag', { y: 30, opacity: 0, duration: .9, ease: 'back.out(1.6)', scrollTrigger: { trigger: '.portrait', start: 'top 70%' } });
  gsap.to('.portrait .ring', { rotate: 360, duration: 30, ease: 'none', repeat: -1 });
  gsap.to('.portrait img', { yPercent: -8, scale: 1.08, ease: 'none', scrollTrigger: { trigger: '.portrait', scrub: true } });
  gsap.to('.welcome .blob', { y: 200, x: -80, ease: 'none', scrollTrigger: { trigger: '.welcome', scrub: true } });

  [['.dept', '#depts'], ['.event', '#events'], ['.fac', '#facs'], ['.news-list li', '#news']].forEach(([s, t]) => {
    gsap.from(s, { opacity: 0, scale: .92, y: 24, duration: .6, ease: 'back.out(1.4)', stagger: { each: .07, grid: 'auto' }, scrollTrigger: { trigger: t, start: 'top 85%' } });
  });

  const mm = gsap.matchMedia();
  mm.add('(min-width: 901px)', () => {
    const track = document.getElementById('gtrack');
    const dist = () => track.scrollWidth - innerWidth + 40;
    // how long the section stays pinned: the strip moves faster than the wheel,
    // so the page is never held for more than ~3 screens of scrolling
    const pinLen = () => Math.round(Math.min(dist() * .4, innerHeight * 3));
    gsap.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: '.g-pin', start: 'center center', end: () => '+=' + pinLen(), pin: '#glance', scrub: .5, invalidateOnRefresh: true, anticipatePin: 1 } });
    gsap.utils.toArray('.g-item img').forEach(img => gsap.fromTo(img, { scale: 1.25 }, { scale: 1, ease: 'none', scrollTrigger: { trigger: '.g-pin', start: 'center center', end: () => '+=' + pinLen(), scrub: true, invalidateOnRefresh: true } }));
  });
  mm.add('(max-width: 900px)', () => {
    const track = document.getElementById('gtrack');
    track.style.overflowX = 'auto'; track.style.scrollSnapType = 'x mandatory'; track.style.paddingRight = '20px';
    track.querySelectorAll('.g-item').forEach(g => g.style.scrollSnapAlign = 'start');
  });

  if (matchMedia('(hover:hover)').matches) {
    document.querySelectorAll('.dept').forEach(c => {
      c.addEventListener('mousemove', e => { const r = c.getBoundingClientRect(); gsap.to(c, { rotateX: -(e.clientY - r.top - r.height / 2) / r.height * 6, rotateY: (e.clientX - r.left - r.width / 2) / r.width * 6, transformPerspective: 800, duration: .4 }); });
      c.addEventListener('mouseleave', () => gsap.to(c, { rotateX: 0, rotateY: 0, duration: .6, ease: 'expo.out' }));
    });
  }
})();
