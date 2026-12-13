const B = 'https://bajajpolytechnic.com';
const U = B + '/wp-content/uploads/';

/* ---------- DATA (same as original site) ---------- */
const NAV = [
  {t:'About Us', c:[['About Us','/about-us/'],['Message From President','/about-us/message-from-president/'],['Message From Director','/about-us/message-from-ceo/'],['Principal’s Message','/about-us/principals-message/'],['Vice Principal Message','/vice-principal-message/']]},
  {t:'Governance', c:[['Governance','/governance/'],['Board Of Management','/governance/board-of-management/'],['Administrative Staff','/governance/administrative-staff/'],['Committees','/governance/committees/'],['Mandatory Disclosure','/governance/mandatory-disclosure/'],['Bajaj Polytechnic Policies','/bajaj-chandrapur-polytechnic-policies/'],['AICTE Approval','/aicte-approval-letters/'],['Audit Reports','/audit-reports/']]},
  {t:'Departments', c:[['Civil Engineering','/departments/civil-engineering/'],['Mechanical Engineering','/departments/mechanical-engineering/'],['Computer Engineering','/departments/computer-engineering-information-technology/'],['Mining & Mine Surveying','/departments/mining-mine-surveying/'],['Electrical Engineering','/departments/electrical-engineering/'],['Electronics & Telecommunication','/departments/industrial-electronics/'],['Science & Humanities','/departments/science-humanities/']]},
  {t:'Admission', h:B+'/admission/'},
  {t:'Facilities', c:[['Library','/library/'],['Infrastructure','/infrastructure/'],['Internet Facility','/internet-facility/'],['Sports','/sports/'],['Workshops','/workshops/']]},
  {t:'Placement', c:[['Training & Placement','/training-placement/'],['ED Cell','/ed-cell/'],['Alumni','/pride-of-bajaj-chandrapur-polytechnic/']]},
  {t:'Gallery', c:[['Gallery','/gallery-2/'],['Events','/gallery-2/events/'],['Media Speak','/gallery-2/media-speak/']]},
  {t:'Grievance', c:[['Grievance','/grievance-redressal-2/'],['Student Grievance Redressal','/grievance-redressal/'],['Faculty Grievance Redressal','/faculty-grievance-redressal/'],['Parent Grievance Redressal','/parent-grievance-redressal/']]},
  {t:'More', c:[['ISTE','/iste/'],['Alumni','/pride-of-bajaj-chandrapur-polytechnic/'],['Contact Us','/contact-us/']]}
];
const DEPTS = [
  ['Civil Engineering','/departments/civil-engineering/','i-building'],
  ['Mechanical Engineering','/departments/mechanical-engineering/','i-cog'],
  ['Computer Engineering','/departments/computer-engineering-information-technology/','i-monitor'],
  ['Mining & Mine Surveying','/departments/mining-mine-surveying/','i-pick'],
  ['Electrical Engineering','/departments/electrical-engineering/','i-zap'],
  ['Electronics & Telecommunication','/departments/industrial-electronics/','i-cpu'],
  ['Science & Humanities','/departments/science-humanities/','i-flask']
];
const NEWS = [
  ['E-Newsletter', B+'/?page_id=3600','i-mail'],
  ['Testimonial', B+'/testimonials','i-msg'],
  ['Academic Calendar 2026-27', B+'/institute-academic-calendar-2017-18/','i-cal'],
  ['Excellent Results', B+'/excellent-result-summer-2018/','i-star'],
  ['NBA Accredited', B+'/industrial-meet/','i-award']
];
const EVENTS = ['Ganpati Festival',"Teacher's Day",'Induction Program For Newly Admitted Students 2026-27','Ganpati Festival'];
const FACS = [
  ['Library','/library/','i-book','2016/03/Library-a-68x68.jpg'.replace('-68x68','')],
  ['Infrastructure','/infrastructure/','i-building','2016/03/Drawing-Hall-a-68x68.jpg'.replace('-68x68','')],
  ['Internet Facility','/internet-facility/','i-wifi','2024/09/05.jpg'],
  ['Sports','/sports/','i-trophy','2024/09/08.jpg'],
  ['Workshops','/workshops/','i-wrench','2024/09/11.jpg']
];
const GALLERY = ['01-1','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'].map(n=>U+'2024/09/'+n+'.jpg');

/* ---------- RENDER ---------- */
const svg = id => `<svg class="icon"><use href="#${id}"/></svg>`;
const menu = document.getElementById('menu'), dm = document.getElementById('drawer-menu');
NAV.forEach(n=>{
  if(!n.c){
    menu.insertAdjacentHTML('beforeend',`<li><a href="${n.h}">${n.t}</a></li>`);
    dm.insertAdjacentHTML('beforeend',`<a class="solo" href="${n.h}">${n.t}</a>`);
  } else {
    const items = n.c.map(([t,h])=>`<li><a href="${B+h}">${t}</a></li>`).join('');
    menu.insertAdjacentHTML('beforeend',`<li><button aria-haspopup="true">${n.t}<svg class="icon chev"><use href="#i-chev"/></svg></button><ul class="drop">${items}</ul></li>`);
    dm.insertAdjacentHTML('beforeend',`<details><summary>${n.t}<svg class="icon chev"><use href="#i-chev"/></svg></summary>${n.c.map(([t,h])=>`<a href="${B+h}">${t}</a>`).join('')}</details>`);
  }
});
document.getElementById('depts').innerHTML = DEPTS.map(([t,h,ic],i)=>`
  <a class="dept" href="${B+h}"><span class="num" aria-hidden="true">0${i+1}</span>
    <span class="ic">${svg(ic)}</span><h3>${t}</h3>
    <p>Department of ${t}</p>
    <span class="go">View department ${svg('i-arrow')}</span></a>`).join('');
document.getElementById('news').innerHTML = NEWS.map(([t,h,ic])=>`<li><a href="${h}"><span class="ic">${svg(ic)}</span><b>${t}</b><span class="arrow">${svg('i-arrow')}</span></a></li>`).join('');
document.getElementById('events').innerHTML = EVENTS.map(t=>`<div class="event"><span class="cal"><span>Event</span>${svg('i-cal')}</span><div><b>${t}</b><small>Upcoming event</small></div></div>`).join('');
document.getElementById('facs').innerHTML = FACS.map(([t,h,ic,img])=>`<a class="fac" href="${B+h}"><img src="${U+img}" alt="" loading="lazy"><div class="fac-body">${svg(ic)}<b>${t}</b><span>Learn more ${svg('i-arrow')}</span></div></a>`).join('');
document.getElementById('gtrack').innerHTML = GALLERY.map((s,i)=>`<figure class="g-item"><img src="${s}" alt="Bajaj Polytechnic campus photo ${i+1}" loading="lazy"></figure>`).join('');
const tick = NEWS.map(([t,h])=>`<a href="${h}">${t}</a>`).join('') + EVENTS.map(t=>`<a href="#events">${t}</a>`).join('');
document.getElementById('ticker').innerHTML = tick + `<span aria-hidden="true" style="display:contents">${tick.replaceAll('<a ','<a tabindex="-1" ')}</span>`;

/* ---------- UI behaviour ---------- */
const header = document.querySelector('header.site');
const toTop = document.getElementById('toTop');
let lastY = 0;
function onScroll(y){
  header.classList.toggle('scrolled', y > 10);
  header.classList.toggle('hide', y > lastY && y > 400 && !document.querySelector('.menu li:focus-within'));
  toTop.classList.toggle('show', y > 800);
  lastY = y;
}
// drawer
const drawer = document.getElementById('drawer'), burger = document.getElementById('burger');
function setDrawer(open){
  drawer.classList.toggle('open',open); drawer.setAttribute('aria-hidden',!open);
  burger.setAttribute('aria-expanded',open);
  document.body.style.overflow = open ? 'hidden' : '';
  if(open) drawer.querySelector('[data-close].burger').focus(); else burger.focus();
}
burger.addEventListener('click',()=>setDrawer(true));
drawer.querySelectorAll('[data-close]').forEach(el=>el.addEventListener('click',()=>setDrawer(false)));
document.addEventListener('keydown',e=>{ if(e.key==='Escape' && drawer.classList.contains('open')) setDrawer(false); });

// read more
const tm = document.getElementById('toggle-more'), more = document.getElementById('more');
tm.addEventListener('click',()=>{
  const o = tm.getAttribute('aria-expanded')!=='true';
  tm.setAttribute('aria-expanded',o); more.classList.toggle('open',o);
  tm.querySelector('span').textContent = o ? 'Read less' : 'Read more';
  setTimeout(()=>window.ScrollTrigger && ScrollTrigger.refresh(),650);
});

// hero slider
const slides = [...document.querySelectorAll('#slides img')]; let si = 0, sTimer;
function go(n){ slides[si].classList.remove('on'); si=(n+slides.length)%slides.length; void slides[si].offsetWidth; slides[si].classList.add('on'); }
function auto(){ clearInterval(sTimer); sTimer=setInterval(()=>go(si+1),6500); }
document.getElementById('next').onclick=()=>{go(si+1);auto()};
document.getElementById('prev').onclick=()=>{go(si-1);auto()};

// newsletter (front-end only)
document.getElementById('nl').addEventListener('submit',e=>{
  e.preventDefault();
  const inp = document.getElementById('nl-email'), msg = document.getElementById('nl-msg');
  if(!inp.checkValidity()){ msg.textContent='Please enter a valid email address.'; inp.focus(); return; }
  msg.textContent='Thank you! You are subscribed to our newsletter.'; inp.value='';
});

/* ---------- MOTION ---------- */
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
if(!reduce) auto();

if(!window.gsap || reduce){
  addEventListener('scroll',()=>onScroll(scrollY),{passive:true});
} else {
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  let lenis = null;
  if(window.Lenis){
    lenis = window.lenis = new Lenis({duration:1.1, easing:t=>Math.min(1,1.001-Math.pow(2,-10*t))});
    lenis.on('scroll',e=>{ScrollTrigger.update(); onScroll(e.scroll)});
    gsap.ticker.add(t=>lenis.raf(t*1000)); gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{
      const id=a.getAttribute('href'); if(id.length<2 && id!=='#') return;
      const el = id==='#top'||id==='#' ? 0 : document.querySelector(id); if(el===null) return;
      e.preventDefault(); lenis.scrollTo(el,{offset:-80});
    }));
  } else addEventListener('scroll',()=>onScroll(scrollY),{passive:true});

  // progress bar
  gsap.to('.progress',{scaleX:1,ease:'none',scrollTrigger:{start:0,end:'max',scrub:.3}});

  // split headings into words
  document.querySelectorAll('.split').forEach(el=>{
    const walk = node => {
      [...node.childNodes].forEach(n=>{
        if(n.nodeType===3){
          const frag=document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(p=>{
            if(!p) return;
            if(/^\s+$/.test(p)){frag.append(' ');return;}
            const w=document.createElement('span');w.className='w';
            const i=document.createElement('span');i.textContent=p;w.append(i);frag.append(w);
          });
          n.replaceWith(frag);
        } else if(n.nodeType===1) walk(n);
      });
    };
    el.setAttribute('aria-label',el.textContent.trim()); walk(el);
    [...el.querySelectorAll('.w')].forEach(w=>w.setAttribute('aria-hidden','true'));
  });

  // hero intro
  const tl = gsap.timeline({defaults:{ease:'expo.out'}});
  tl.from('.hero-slides',{scale:1.15,duration:2.2,ease:'power3.out'},0)
    .from('.hero .eyebrow',{y:20,opacity:0,duration:.8},.2)
    .from('#hero-title .w>span',{yPercent:110,rotate:4,duration:1.1,stagger:.07},.3)
    .from('.hero .lead',{y:24,opacity:0,duration:.9},.8)
    .from('.hero-cta>*',{y:20,opacity:0,duration:.8,stagger:.1},.95)
    .from('.hero-stats>div',{y:30,opacity:0,duration:.9,stagger:.08},1.1)
    .from('header.site',{y:-30,opacity:0,duration:.8},0);

  // hero parallax
  gsap.to('.hero-inner',{yPercent:-12,opacity:.3,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});

  // counters
  document.querySelectorAll('.count').forEach(c=>{
    const to=+c.dataset.to, plain=c.hasAttribute('data-plain'), o={v:plain?to-40:0};
    gsap.to(o,{v:to,duration:2.2,ease:'power2.out',delay:1.3,onUpdate:()=>c.textContent=plain?Math.round(o.v):Math.round(o.v).toLocaleString('en-IN')});
  });

  // section heading word reveals
  gsap.utils.toArray('.reveal-split').forEach(h=>{
    gsap.from(h.querySelectorAll('.w>span'),{yPercent:110,duration:1,ease:'expo.out',stagger:.05,scrollTrigger:{trigger:h,start:'top 85%'}});
  });
  // generic reveals (batched)
  gsap.set('.reveal',{y:36,opacity:0});
  ScrollTrigger.batch('.reveal',{start:'top 88%',onEnter:els=>gsap.to(els,{y:0,opacity:1,duration:.9,ease:'expo.out',stagger:.1,overwrite:true})});
  gsap.from('.reveal-l',{x:-60,opacity:0,duration:1.2,ease:'expo.out',scrollTrigger:{trigger:'.reveal-l',start:'top 80%'}});
  gsap.from('.portrait .tag',{y:30,opacity:0,duration:.9,ease:'back.out(1.6)',scrollTrigger:{trigger:'.portrait',start:'top 70%'}});
  gsap.to('.portrait .ring',{rotate:360,duration:30,ease:'none',repeat:-1});
  gsap.to('.portrait img',{yPercent:-8,scale:1.08,ease:'none',scrollTrigger:{trigger:'.portrait',scrub:true}});
  gsap.to('.welcome .blob',{y:200,x:-80,ease:'none',scrollTrigger:{trigger:'.welcome',scrub:true}});

  // stagger grids (skill preset: Stagger List)
  [['.dept','#depts'],['.event','#events'],['.fac','#facs'],['.news-list li','#news']].forEach(([s,t])=>{
    gsap.from(s,{opacity:0,scale:.92,y:24,duration:.6,ease:'back.out(1.4)',stagger:{each:.07,grid:'auto'},scrollTrigger:{trigger:t,start:'top 85%'}});
  });

  // gallery horizontal pin (desktop) / simple scroll (mobile)
  const mm = gsap.matchMedia();
  mm.add('(min-width: 901px)',()=>{
    const track=document.getElementById('gtrack');
    const dist=()=>track.scrollWidth - innerWidth + 40;
    gsap.to(track,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:'.g-pin',start:'center center',end:()=>'+='+dist(),pin:'#glance',scrub:1,invalidateOnRefresh:true,anticipatePin:1}});
    gsap.utils.toArray('.g-item img').forEach(img=>gsap.fromTo(img,{scale:1.25},{scale:1,ease:'none',scrollTrigger:{trigger:'.g-pin',start:'center center',end:()=>'+='+dist(),scrub:true}}));
  });
  mm.add('(max-width: 900px)',()=>{
    const track=document.getElementById('gtrack');
    track.style.overflowX='auto'; track.style.scrollSnapType='x mandatory'; track.style.paddingRight='20px';
    track.querySelectorAll('.g-item').forEach(g=>g.style.scrollSnapAlign='start');
  });

  // magnetic buttons
  if(matchMedia('(hover:hover)').matches){
    document.querySelectorAll('.magnetic').forEach(b=>{
      const xTo=gsap.quickTo(b,'x',{duration:.5,ease:'elastic.out(1,.4)'}), yTo=gsap.quickTo(b,'y',{duration:.5,ease:'elastic.out(1,.4)'});
      b.addEventListener('mousemove',e=>{const r=b.getBoundingClientRect();xTo((e.clientX-r.left-r.width/2)*.25);yTo((e.clientY-r.top-r.height/2)*.35)});
      b.addEventListener('mouseleave',()=>{xTo(0);yTo(0)});
    });
    // dept tilt
    document.querySelectorAll('.dept').forEach(c=>{
      c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect();gsap.to(c,{rotateX:-(e.clientY-r.top-r.height/2)/r.height*6,rotateY:(e.clientX-r.left-r.width/2)/r.width*6,transformPerspective:800,duration:.4})});
      c.addEventListener('mouseleave',()=>gsap.to(c,{rotateX:0,rotateY:0,duration:.6,ease:'expo.out'}));
    });
  }
  addEventListener('load',()=>ScrollTrigger.refresh());
}
