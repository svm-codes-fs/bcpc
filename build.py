"""Build the Bajaj Chandrapur Polytechnic site.

Reads the content saved from the original site in _source/ and writes
index.html plus one folder per inner page (each with its own index.html).
Run:  python build.py
"""
import hashlib
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, '_source')
OLD = 'https://bajajpolytechnic.com'
UPL = OLD + '/wp-content/uploads/'
EMAIL = 'principalcpc@gmail.com'
FACEBOOK = 'https://www.facebook.com/Bajaj-Chandrapur-Polytechnic-369901006532966/'

# ---------------------------------------------------------------- structure
# (section label, plain-link?, hero image, [(page label, old path, icon)])
SECTIONS = [
    ('About Us', False, '2024/09/banner-a.jpg', [
        ('About Us', '/about-us/', 'i-building'),
        ('Message From President', '/about-us/message-from-president/', 'i-msg'),
        ('Message From Director', '/about-us/message-from-ceo/', 'i-msg'),
        ('Principal’s Message', '/about-us/principals-message/', 'i-msg'),
        ('Vice Principal Message', '/vice-principal-message/', 'i-msg'),
    ]),
    ('Governance', False, '2024/09/Banner-b.jpg', [
        ('Governance', '/governance/', 'i-shield'),
        ('Board Of Management', '/governance/board-of-management/', 'i-award'),
        ('Administrative Staff', '/governance/administrative-staff/', 'i-building'),
        ('Committees', '/governance/committees/', 'i-target'),
        ('Mandatory Disclosure', '/governance/mandatory-disclosure/', 'i-file'),
        ('Bajaj Polytechnic Policies', '/bajaj-chandrapur-polytechnic-policies/', 'i-book'),
        ('AICTE Approval', '/aicte-approval-letters/', 'i-check'),
        ('Audit Reports', '/audit-reports/', 'i-file'),
    ]),
    ('Departments', False, '2024/09/03.jpg', [
        ('All Departments', '/departments/', 'i-building'),
        ('Civil Engineering', '/departments/civil-engineering/', 'i-building'),
        ('Mechanical Engineering', '/departments/mechanical-engineering/', 'i-cog'),
        ('Computer Engineering', '/departments/computer-engineering-information-technology/', 'i-monitor'),
        ('Mining & Mine Surveying', '/departments/mining-mine-surveying/', 'i-pick'),
        ('Electrical Engineering', '/departments/electrical-engineering/', 'i-zap'),
        ('Electronics & Telecommunication', '/departments/industrial-electronics/', 'i-cpu'),
        ('Science & Humanities', '/departments/science-humanities/', 'i-flask'),
    ]),
    ('Admission', True, '2024/09/banner-a.jpg', [
        ('Admission', '/admission/', 'i-file'),
        ('Academic Calendar 2026-27', '/institute-academic-calendar-2017-18/', 'i-cal'),
    ]),
    ('Facilities', False, '2024/09/05.jpg', [
        ('Library', '/library/', 'i-book'),
        ('Infrastructure', '/infrastructure/', 'i-building'),
        ('Internet Facility', '/internet-facility/', 'i-wifi'),
        ('Sports', '/sports/', 'i-trophy'),
        ('Workshops', '/workshops/', 'i-wrench'),
    ]),
    ('Placement', False, '2024/09/08.jpg', [
        ('Training & Placement', '/training-placement/', 'i-building'),
        ('ED Cell', '/ed-cell/', 'i-zap'),
        ('Alumni', '/pride-of-bajaj-chandrapur-polytechnic/', 'i-award'),
    ]),
    ('Gallery', False, '2024/09/11.jpg', [
        ('Gallery', '/gallery-2/', 'i-images'),
        ('Events', '/gallery-2/events/', 'i-cal'),
        ('Media Speak', '/gallery-2/media-speak/', 'i-file'),
        ('BCPC at a Glance', '/gallery-2/bcpc-at-a-glance/', 'i-images'),
    ]),
    ('Grievance', False, '2024/09/Banner-b.jpg', [
        ('Grievance', '/grievance-redressal-2/', 'i-msg'),
        ('Student Grievance Redressal', '/grievance-redressal/', 'i-msg'),
        ('Faculty Grievance Redressal', '/faculty-grievance-redressal/', 'i-msg'),
        ('Parent Grievance Redressal', '/parent-grievance-redressal/', 'i-msg'),
    ]),
    ('More', False, '2024/09/14.jpg', [
        ('E-Newsletter', '/?page_id=3600', 'i-mail'),
        ('Testimonials', '/testimonials', 'i-msg'),
        ('Excellent Results', '/excellent-result-summer-2018/', 'i-star'),
        ('NBA Accredited', '/industrial-meet/', 'i-award'),
        ('ISTE', '/iste/', 'i-award'),
        ('Contact Us', '/contact-us/', 'i-pin'),
    ]),
]
AC = ' aria-current="page"'
SPECIAL_DIRS = {'/': '', '/?page_id=3600': 'e-newsletter/', '/testimonials': 'testimonials/'}


def asset(rel, name):
    """Link to a file in assets/ with a content hash, so browsers fetch it again after every change."""
    data = open(os.path.join(ROOT, 'assets', name), 'rb').read()
    return f'{rel}assets/{name}?v={hashlib.md5(data).hexdigest()[:8]}'


def out_dir(path):
    return SPECIAL_DIRS.get(path, path.strip('/') + '/')


PAGE_SECTION = {}
for label, plain, img, pages in SECTIONS:
    for name, path, icon in pages:
        PAGE_SECTION[path] = (label, name, icon)
KNOWN = set(PAGE_SECTION) | {'/'}


def norm(path):
    if path in KNOWN:
        return path
    if path.startswith('/?'):
        return path
    p = path.split('#')[0].split('?')[0]
    if not p.endswith('/'):
        p += '/'
    return p


def link(rel, path):
    return rel + out_dir(path) + 'index.html'


def esc(s):
    return html.escape(s, quote=True)


def icon(i, cls='icon'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{i}"/></svg>'


# ---------------------------------------------------------------- content
def read_sources():
    pages = {}
    for fn in ('pages1.txt', 'pages2.txt', 'pages3.txt'):
        txt = open(os.path.join(SRC, fn), encoding='utf-8').read()
        for block in txt.split('=== ')[1:]:
            head, _, body = block.partition('\n')
            path, _, title = head.partition(' | ')
            pages[path.strip()] = (html.unescape(title.strip()), body.strip())
    return pages


def full_size(src):
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', src)


def rewrite_links(s, rel):
    def repl(m):
        url = m.group(1)
        if url.startswith(UPL):
            return m.group(0)
        p = norm(url[len(OLD):] or '/')
        if p in KNOWN:
            return f'href="{link(rel, p)}"'
        return m.group(0)
    return re.sub(r'href="(' + re.escape(OLD) + r'[^"]*)"', repl, s)


def transform(body, path, title, rel):
    s = body.replace('@U/', UPL)
    s = re.sub(r'<p>\s*(<br>\s*)*</p>', '', s)

    # galleries
    def gal(m):
        inner = m.group(2)
        imgs = re.findall(r'<img src="([^"]+)"(?: alt="([^"]*)")?>', inner)
        out = []
        for src, alt in imgs:
            cap = alt or ''
            out.append(f'<a class="g" href="{full_size(src)}" data-cap="{esc(cap)}"><img src="{src}" alt="{esc(cap or title + " photo")}" loading="lazy">'
                       + (f'<span class="cap">{esc(cap)}</span>' if cap else '') + '</a>')
        return f'<p class="gal-count">{len(imgs)} photos · tap any photo to enlarge</p><div class="{m.group(1)}" data-gallery>' + ''.join(out) + '</div>' if len(imgs) > 3 else f'<div class="{m.group(1)}" data-gallery>' + ''.join(out) + '</div>'
    s = re.sub(r'<div class="(gal[^"]*)">(.*?)</div>', gal, s, flags=re.S)

    # testimonials portraits
    s = re.sub(r'(<article class="testi">)<img src="([^"]+)" alt="([^"]*)">', r'\1<img src="\2" alt="\3" loading="lazy" width="72" height="72">', s)

    # portrait on message / department pages
    if path.startswith('/departments/') or path in ('/about-us/message-from-president/', '/about-us/message-from-ceo/', '/about-us/principals-message/', '/vice-principal-message/'):
        def portrait(m):
            src, alt = m.group(1), m.group(2) or ''
            alt_txt = alt or title
            cap = f'<figcaption>{esc(alt)}</figcaption>' if alt else ''
            cls = ''
            return (f'<figure class="portrait-fig"><a class="zoom" href="{src}" data-cap="{esc(alt)}"><img src="{src}" alt="{esc(alt_txt)}" loading="lazy" data-done></a>{cap}</figure><p{cls}>')
        s = re.sub(r'^<p><img src="([^"]+)"(?: alt="([^"]*)")?>\s*', portrait, s, count=1)

    # vision / mission cards (departments)
    s = re.sub(r'<h2>Vision</h2>\s*<p>(.*?)</p>\s*<h2>Mission</h2>\s*<ul>(.*?)</ul>',
               lambda m: ('<div class="vm-pair"><article class="vm-card"><h3><span class="ic">' + icon('i-eye') + '</span>Vision</h3>'
                          f'<p>{m.group(1)}</p></article><article class="vm-card"><h3><span class="ic">' + icon('i-target') + '</span>Mission</h3>'
                          f'<ul>{m.group(2)}</ul></article></div>'), s, flags=re.S)

    # remaining single images -> zoomable
    def single(m):
        src, alt = m.group(1), m.group(2) or ''
        return f'<a class="zoom" href="{full_size(src)}" data-cap="{esc(alt)}"><img src="{src}" alt="{esc(alt or title)}" loading="lazy"></a>'
    s = re.sub(r'<img src="([^"]+)"(?: alt="([^"]*)")?>', single, s)
    s = s.replace(' data-done', '')

    # tables
    def table(m):
        t = m.group(0)
        kv = '<thead>' not in t and re.search(r'<tr><td>[^\n]*?</td><td>[^\n]*?</td></tr>', t) and t.count('<td') == 2 * t.count('<tr>')
        return f'<div class="table-wrap{" kv" if kv else ""}" role="region" aria-label="{esc(title)} table" tabindex="0">{t}</div>'
    s = re.sub(r'<table>.*?</table>', table, s, flags=re.S)

    # document lists (lists made only of PDF links)
    def doclist(m):
        cls, inner = m.group(1) or '', m.group(2)
        items = re.findall(r'<li>(.*?)</li>', inner, flags=re.S)
        if not items or not all(re.fullmatch(r'\s*<a href="[^"]+\.pdf">[^<]*</a>\s*', it) for it in items):
            return m.group(0)
        lis = []
        for it in items:
            h, t = re.search(r'<a href="([^"]+)">([^<]*)</a>', it).groups()
            lis.append(f'<li><a href="{h}" target="_blank" rel="noopener"><span class="fi">PDF</span><span>{t.strip()}</span>{icon("i-arrow", "icon dl")}<span class="sr-only"> (opens PDF in new tab)</span></a></li>')
        return '<ul class="docs">' + ''.join(lis) + '</ul>'
    s = re.sub(r'<ul( class="docs")?>(.*?)</ul>', doclist, s, flags=re.S)

    # other PDFs / external links open in a new tab
    s = re.sub(r'<a href="([^"]+\.pdf)">', r'<a href="\1" target="_blank" rel="noopener">', s)
    s = re.sub(r'<a href="(https?://(?!bajajpolytechnic\.com)[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', s)
    s = rewrite_links(s, rel)
    return s


# ---------------------------------------------------------------- shell
SPRITE = open(os.path.join(SRC, 'sprite.svg'), encoding='utf-8').read()


def nav_html(rel, cur_path):
    cur_sec = PAGE_SECTION.get(cur_path, (None,))[0]
    items, drawer = [], []
    for label, plain, img, pages in SECTIONS:
        is_cur = label == cur_sec
        cls = ' class="current"' if is_cur else ''
        if plain:
            href = link(rel, pages[0][1])
            ac = ' aria-current="page"' if cur_path == pages[0][1] else ''
            items.append(f'<li{cls}><a href="{href}"{ac}>{label}</a></li>')
            drawer.append(f'<a class="solo" href="{href}"{ac}>{label}</a>')
            continue
        sub = ''.join(f'<li><a href="{link(rel, p)}"{AC if p == cur_path else ""}>{esc(n)}</a></li>' for n, p, _ in pages)
        items.append(f'<li{cls}><button aria-haspopup="true">{label}{icon("i-chev", "icon chev")}</button><ul class="drop">{sub}</ul></li>')
        dsub = ''.join(f'<a href="{link(rel, p)}"{AC if p == cur_path else ""}>{esc(n)}</a>' for n, p, _ in pages)
        drawer.append(f'<details{" open" if is_cur else ""}><summary>{label}{icon("i-chev", "icon chev")}</summary>{dsub}</details>')
    return ''.join(items), ''.join(drawer)


def shell(rel, cur_path, title, description, main, scripts=''):
    menu, drawer = nav_html(rel, cur_path)
    home = rel + 'index.html'
    logo = UPL + '2024/09/logo-3.png'
    page_title = 'Bajaj Chandrapur Polytechnic, Chandrapur' if cur_path == '/' else f'{title} – Bajaj Chandrapur Polytechnic, Chandrapur'
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page_title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#0B3B38">
<meta name="robots" content="noindex, nofollow">
<meta name="author" content="Shivam Raj">
<link rel="icon" href="{asset(rel, 'icons/favicon.ico')}" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="32x32" href="{asset(rel, 'icons/favicon-32.png')}">
<link rel="apple-touch-icon" href="{asset(rel, 'icons/apple-touch-icon.png')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Work+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset(rel, 'site.css')}">
<link rel="stylesheet" href="{asset(rel, 'pages.css')}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="curtain cover" aria-hidden="true"><img src="{logo}" alt=""></div>
<div class="progress" aria-hidden="true"></div>
{SPRITE}
<div class="concept-note" role="note">Unofficial redesign concept · The official website is <a href="https://bajajpolytechnic.com/" rel="noopener">bajajpolytechnic.com</a></div>
<div class="topbar">
  <div class="container">
    <div class="tb-left">
      <a href="tel:07172250540">{icon("i-phone")}07172-250540</a>
      <a href="tel:+919209441985" class="hide-sm">{icon("i-phone")}9209441985</a>
      <a href="mailto:{EMAIL}" class="hide-sm">{icon("i-mail")}{EMAIL}</a>
    </div>
    <div class="tb-right">
      <span class="chip">NBA Accredited</span>
      <span class="chip">AICTE · MSBTE</span>
    </div>
  </div>
</div>

<header class="site" id="top">
  <div class="container nav">
    <a href="{home}" class="brand" aria-label="Bajaj Chandrapur Polytechnic home">
      <img src="{logo}" alt="Bajaj Chandrapur Polytechnic logo" width="290" height="41">
    </a>
    <nav aria-label="Primary"><ul class="menu">{menu}</ul></nav>
    <a href="{link(rel, '/admission/')}" class="btn btn-accent magnetic">Admission {icon("i-arrow", "icon arrow")}</a>
    <button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer" id="burger">{icon("i-menu")}</button>
  </div>
</header>

<div class="drawer" id="drawer" aria-hidden="true">
  <div class="scrim" data-close></div>
  <div class="panel" data-lenis-prevent role="dialog" aria-modal="true" aria-label="Menu">
    <div class="drawer-h">
      <img src="{logo}" alt="" style="width:200px;height:auto">
      <button class="burger" style="display:inline-flex" aria-label="Close menu" data-close>{icon("i-x")}</button>
    </div>
    <a class="solo" href="{home}"{' aria-current="page"' if cur_path == '/' else ''}>Home</a>
    {drawer}
    <a href="{link(rel, '/admission/')}" class="btn btn-accent" style="width:100%;margin-top:20px">Admission Enquiry</a>
  </div>
</div>

<main id="main">
{main}
</main>

<footer>
  <div class="container">
    <div class="f-grid">
      <div class="f-brand">
        <img src="{logo}" alt="Bajaj Chandrapur Polytechnic" loading="lazy">
        <h4>About Us</h4>
        <p>Bajaj Chandrapur Polytechnic Chandrapur is the flagship institute of Sarvodaya Mahila Mandal (SMM). It is the first premier Institution in Chandrapur &amp; Gadchiroli region, which has coveted status of excellence in Technical Education. Since its inception in the year 1985, it has continuously and successfully nurtured young Engineering professionals.</p>
        <div class="social">
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{icon("i-fb")}</a>
          <a href="tel:07172250540" aria-label="Call 07172-250540">{icon("i-phone")}</a>
          <a href="mailto:{EMAIL}" aria-label="Email {EMAIL}">{icon("i-mail")}</a>
        </div>
      </div>
      <div>
        <h4>Institute</h4>
        <ul>
          <li><a href="{link(rel, '/about-us/')}">About Us</a></li>
          <li><a href="{link(rel, '/governance/')}">Governance</a></li>
          <li><a href="{link(rel, '/governance/mandatory-disclosure/')}">Mandatory Disclosure</a></li>
          <li><a href="{link(rel, '/aicte-approval-letters/')}">AICTE Approval</a></li>
          <li><a href="{link(rel, '/audit-reports/')}">Audit Reports</a></li>
          <li><a href="{link(rel, '/iste/')}">ISTE</a></li>
        </ul>
      </div>
      <div>
        <h4>Students</h4>
        <ul>
          <li><a href="{link(rel, '/admission/')}">Admission</a></li>
          <li><a href="{link(rel, '/training-placement/')}">Training &amp; Placement</a></li>
          <li><a href="{link(rel, '/ed-cell/')}">ED Cell</a></li>
          <li><a href="{link(rel, '/pride-of-bajaj-chandrapur-polytechnic/')}">Alumni</a></li>
          <li><a href="{link(rel, '/grievance-redressal/')}">Student Grievance Redressal</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>Chandrapur Campus, Balaji Ward, Chandrapur-442402 Maharashtra</li>
          <li><a href="tel:07172250540">07172-250540</a></li>
          <li><a href="tel:+919209441985">9209441985</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{link(rel, '/contact-us/')}">Contact Us</a></li>
        </ul>
      </div>
    </div>
    <div class="credit">
      <span class="credit-mark" aria-hidden="true">SR</span>
      <div class="credit-body">
        <p class="credit-kicker">Website redesigned &amp; developed by</p>
        <p class="credit-name">Shivam Raj</p>
        <p class="credit-meta">{icon("i-cap")}<span>B.E. Computer Engineering, 3rd Year · Thapar Institute of Engineering and Technology</span></p>
        <p class="credit-meta">{icon("i-building")}<span>Alumnus, Computer Engineering Department, Bajaj Chandrapur Polytechnic · Batch of 2025</span></p>
      </div>
      <a class="credit-btn" href="mailto:sraj.coe@gmail.com">{icon("i-mail")}sraj.coe@gmail.com</a>
    </div>
    <div class="f-bot">
      <span>Copyright 2016 All Right Reserved By Bajaj Polytechnic Chandrapur</span>
      <span>Original website by Attrait Solutions</span>
    </div>
  </div>
</footer>

<a href="#top" class="to-top" id="toTop" aria-label="Back to top">{icon("i-up")}</a>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{asset(rel, 'site.js')}"></script>
{scripts}
</body>
</html>
'''


def page_hero(rel, path, title, lead=''):
    sec = PAGE_SECTION[path][0]
    img = next(i for l, p, i, _ in SECTIONS if l == sec)
    first = next(p for l, _, _, pages in SECTIONS if l == sec for _, p, _ in pages[:1])
    crumbs = [f'<a href="{rel}index.html">Home</a>']
    if first != path:
        crumbs.append(f'<a href="{link(rel, first)}">{esc(sec)}</a>')
    crumbs.append(f'<span aria-current="page">{esc(title)}</span>')
    sep = '<span class="sep" aria-hidden="true">/</span>'
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    return f'''<section class="page-hero">
  <div class="ph-bg" style="background-image:url('{UPL}{img}')"></div>
  <div class="grid-lines" aria-hidden="true"></div>
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb">{sep.join(crumbs)}</nav>
    <span class="eyebrow">{esc(sec)}</span>
    <h1 class="split">{esc(title)}</h1>
    {lead_html}
  </div>
</section>'''


def sidebar(rel, path):
    sec = PAGE_SECTION[path][0]
    pages = next(pg for l, _, _, pg in SECTIONS if l == sec)
    nav = ''.join(f'<li><a href="{link(rel, p)}"{AC if p == path else ""}><span>{esc(n)}</span>{icon("i-right")}</a></li>' for n, p, _ in pages)
    cta = '' if path == '/admission/' else f'''<div class="side-card side-cta"><h2>Admission 2026-27</h2><p>DTE code 4229. See vacant seats, eligibility, fees and documents required.</p><a class="btn btn-accent" style="width:100%" href="{link(rel, '/admission/')}">Admission details {icon("i-arrow", "icon arrow")}</a></div>'''
    return f'''<aside class="side" aria-label="{esc(sec)} pages">
  <nav class="side-card" aria-label="In this section"><h2>{esc(sec)}</h2><ul class="side-nav">{nav}</ul></nav>
  <div class="side-card side-contact"><h2>Contact Address</h2>
    <p><b>Head Office</b>Bajaj Chandrapur Polytechnic, Chandrapur Campus, Balaji Ward, Chandrapur-442402 Maharashtra</p>
    <p><b>Contact Numbers</b><a href="tel:07172250540">07172-250540</a>, <a href="tel:+919209441985">9209441985</a></p>
    <p><b>E-mail Address</b><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  {cta}
</aside>'''


def pager(rel, path):
    sec = PAGE_SECTION[path][0]
    pages = next(pg for l, _, _, pg in SECTIONS if l == sec)
    i = [p for _, p, _ in pages].index(path)
    out = ''
    if i > 0:
        n, p, _ = pages[i - 1]
        out += f'<a class="prev" href="{link(rel, p)}"><small>{icon("i-left")}Previous</small><b>{esc(n)}</b></a>'
    if i < len(pages) - 1:
        n, p, _ = pages[i + 1]
        out += f'<a class="next" href="{link(rel, p)}"><small>Next{icon("i-right")}</small><b>{esc(n)}</b></a>'
    return f'<nav class="pager" aria-label="More in {esc(sec)}">{out}</nav>' if out else ''


def inner_page(path, title, content, description, full=False, lead=''):
    rel = '../' * out_dir(path).count('/')
    if not full:
        body = f'<div class="container page-grid"><article class="prose">{content}{pager(rel, path)}</article>{sidebar(rel, path)}</div>'
    else:
        body = f'<div class="container page-grid full"><div class="prose">{content}{pager(rel, path)}</div></div>'
    main = page_hero(rel, path, title, lead) + f'\n<section class="page-body">{body}</section>'
    write(path, shell(rel, path, title, description, main))


# photos stored in assets/img (see _source/import_images.py): old upload path -> local path
_IMAGES = os.path.join(ROOT, '_source', 'images.json')
LOCAL_IMAGES = json.load(open(_IMAGES, encoding='utf-8')) if os.path.exists(_IMAGES) else {}
MISSING_IMAGES = set()


def localize_images(doc, rel):
    """Point every photo on the old site at its local copy; keep the old address only if there is none."""
    def repl(m):
        local = LOCAL_IMAGES.get(m.group(1))
        if local is None:
            MISSING_IMAGES.add(m.group(1))
            return m.group(0)
        return f'{rel}assets/img/{local}'
    return re.sub(re.escape(UPL) + r'([^"\')\s]+\.(?:jpe?g|png|gif|webp))', repl, doc, flags=re.I)


def write(path, doc):
    doc = localize_images(doc, '../' * out_dir(path).count('/'))
    d = os.path.join(ROOT, out_dir(path))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)


def describe(content, fallback):
    txt = re.sub(r'<[^>]+>', ' ', content)
    txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
    txt = re.sub(r'^\d+ photos · tap any photo to enlarge\s*', '', txt)
    if len(txt) < 40:
        return fallback
    return (txt[:152].rsplit(' ', 1)[0] + '…') if len(txt) > 155 else txt


# ---------------------------------------------------------------- special pages
def hub(rel, path, plain=True, covers=None):
    sec = PAGE_SECTION[path][0]
    pages = next(pg for l, _, _, pg in SECTIONS if l == sec)
    cards = []
    for n, p, ic in pages:
        if p == path:
            continue
        img = f'<img src="{UPL}{covers[p]}" alt="" loading="lazy">' if covers and p in covers else ''
        cls = 'hub-card' + (' plain' if not img else '')
        cards.append(f'<a class="{cls}" href="{link(rel, p)}">{img}<span class="ic">{icon(ic)}</span><b>{esc(n)}</b><span class="go">Open {icon("i-arrow")}</span></a>')
    return '<div class="hub">' + ''.join(cards) + '</div>'


GRIEVANCE = {
    '/grievance-redressal/': ('Student Grievance', [
        ('Your Name', 'your-name', 'text', True), ('Your Branch', 'Branch', 'text', True), ('Your Year', 'Year', 'text', True),
        ('Your Mobile Number', 'Number', 'tel', True), ('Your Email', 'your-email', 'email', True), ('Complaint Type', 'your-subject', 'text', False),
        ('Your Message', 'your-message', 'textarea', False)]),
    '/faculty-grievance-redressal/': ('Faculty Grievance', [
        ('Faculty Name', 'your-name', 'text', True), ('Department', 'Branch', 'text', True), ('Your Mobile Number', 'Number', 'tel', True),
        ('Your Email', 'your-email', 'email', True), ('Complaint Type', 'your-subject', 'text', False), ('Your Message', 'your-message', 'textarea', False)]),
    '/parent-grievance-redressal/': ('Parent Grievance', [
        ('Your Name', 'your-name', 'text', True), ('Students Branch', 'Branch', 'text', True), ('Year', 'Year', 'text', True),
        ('Students’ Enroll Number', 'Enroll', 'text', True), ('Relationship with Student', 'Relation', 'text', True),
        ('Your Mobile Number', 'Number', 'tel', True), ('Your Email', 'your-email', 'email', True), ('Complaint Type', 'your-subject', 'text', False),
        ('Your Message', 'your-message', 'textarea', False)]),
}


def grievance_form(path):
    subject, fields = GRIEVANCE[path]
    rows = []
    for label, name, typ, req in fields:
        fid = 'f-' + re.sub(r'[^a-z0-9]+', '-', name.lower())
        r = ' required' if req else ''
        star = '<span class="req" aria-hidden="true">*</span>' if req else ''
        extra = ' data-phone inputmode="tel" autocomplete="tel"' if typ == 'tel' else (' autocomplete="email"' if typ == 'email' else (' autocomplete="name"' if name == 'your-name' else ''))
        wide = ' wide' if typ == 'textarea' else ''
        ctl = (f'<textarea id="{fid}" name="{name}"{r} aria-describedby="{fid}-e"></textarea>' if typ == 'textarea'
               else f'<input id="{fid}" name="{name}" type="{typ}"{r}{extra} aria-describedby="{fid}-e">')
        rows.append(f'<div class="field{wide}"><label for="{fid}">{esc(label)}{star}</label>{ctl}<span class="err" id="{fid}-e" aria-live="polite"></span></div>')
    return (f'<p>Fields marked <span style="color:#B91C1C">*</span> are required.</p>'
            f'<form class="form" novalidate data-mailto="{EMAIL}" data-subject="{subject}">' + ''.join(rows) +
            '<div class="form-foot"><p class="form-note">Submitting opens your email app with this grievance addressed to the Principal (' + EMAIL + ').</p>'
            f'<button class="btn btn-primary" type="submit">Submit grievance {icon("i-arrow", "icon arrow")}</button></div>'
            '<p class="form-status" role="status" aria-live="polite"></p></form>')


def contact_page():
    return f'''<div class="contact-cards">
  <div class="c-card"><span class="ic">{icon("i-pin")}</span><h3>Head Office</h3><p>Bajaj Chandrapur Polytechnic<br>Chandrapur Campus<br>Balaji Ward,<br>Chandrapur-442402 Maharashtra</p></div>
  <div class="c-card"><span class="ic">{icon("i-phone")}</span><h3>Contact Numbers</h3><a class="l" href="tel:07172250540">07172-250540</a><a class="l" href="tel:+919209441985">9209441985</a></div>
  <div class="c-card"><span class="ic">{icon("i-mail")}</span><h3>E-mail Address</h3><a class="l" href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div class="c-card"><span class="ic">{icon("i-fb")}</span><h3>Follow Us</h3><a class="l" href="{FACEBOOK}" target="_blank" rel="noopener">Facebook — Bajaj Chandrapur Polytechnic</a></div>
</div>'''


# ---------------------------------------------------------------- home
def build_home():
    rel = ''
    main = open(os.path.join(SRC, 'home.html'), encoding='utf-8').read()
    L = lambda p: link(rel, p)
    depts = next(pg for l, _, _, pg in SECTIONS if l == 'Departments')[1:]
    main = main.replace('<div class="depts" id="depts"></div>', '<div class="depts" id="depts">' + ''.join(
        f'<a class="dept" href="{L(p)}"><span class="num" aria-hidden="true">0{i + 1}</span><span class="ic">{icon(ic)}</span><h3>{esc(n)}</h3>'
        f'<p>Department of {esc(n)}</p><span class="go">View department {icon("i-arrow")}</span></a>' for i, (n, p, ic) in enumerate(depts)) + '</div>')
    news = [('E-Newsletter', '/?page_id=3600', 'i-mail'), ('Testimonial', '/testimonials', 'i-msg'),
            ('Academic Calendar 2026-27', '/institute-academic-calendar-2017-18/', 'i-cal'),
            ('Excellent Results', '/excellent-result-summer-2018/', 'i-star'), ('NBA Accredited', '/industrial-meet/', 'i-award')]
    main = main.replace('<ul class="news-list" id="news"></ul>', '<ul class="news-list" id="news">' + ''.join(
        f'<li><a href="{L(p)}"><span class="ic">{icon(ic)}</span><b>{n}</b><span class="arrow">{icon("i-arrow")}</span></a></li>' for n, p, ic in news) + '</ul>')
    events = ['Ganpati Festival', "Teacher's Day", 'Induction Program For Newly Admitted Students 2026-27', 'Ganpati Festival']
    main = main.replace('<div class="events" id="events"></div>', '<div class="events" id="events">' + ''.join(
        f'<div class="event"><span class="cal"><span>Event</span>{icon("i-cal")}</span><div><b>{esc(e)}</b><small>Upcoming event</small></div></div>' for e in events) + '</div>')
    facs = [('Library', '/library/', 'i-book', '2016/03/Library-a.jpg'), ('Infrastructure', '/infrastructure/', 'i-building', '2016/03/Drawing-Hall-a.jpg'),
            ('Internet Facility', '/internet-facility/', 'i-wifi', '2024/09/05.jpg'), ('Sports', '/sports/', 'i-trophy', '2024/09/08.jpg'),
            ('Workshops', '/workshops/', 'i-wrench', '2024/09/11.jpg')]
    main = main.replace('<div class="facs" id="facs"></div>', '<div class="facs" id="facs">' + ''.join(
        f'<a class="fac" href="{L(p)}"><img src="{UPL}{img}" alt="" loading="lazy"><div class="fac-body">{icon(ic)}<b>{n}</b><span>Learn more {icon("i-arrow")}</span></div></a>' for n, p, ic, img in facs) + '</div>')
    gal = ['01-1'] + [f'{i:02d}' for i in range(2, 21)]
    main = main.replace('<div class="g-track" id="gtrack"></div>', '<div class="g-track" id="gtrack">' + ''.join(
        f'<figure class="g-item"><img src="{UPL}2024/09/{n}.jpg" alt="Bajaj Polytechnic campus photo {i + 1}" loading="lazy"></figure>' for i, n in enumerate(gal)) + '</div>')
    tick = ''.join(f'<a href="{L(p)}">{n}</a>' for n, p, _ in news) + ''.join(f'<a href="#events">{esc(e)}</a>' for e in events)
    dup = tick.replace('<a ', '<a tabindex="-1" ')
    main = main.replace('<div class="ticker-track" id="ticker"></div>', f'<div class="ticker-track" id="ticker">{tick}<span aria-hidden="true" style="display:contents">{dup}</span></div>')
    main = main.replace('id="toggle-more"', 'id="toggle-more" data-toggle-more')
    main = rewrite_links(main, rel)
    desc = 'Bajaj Chandrapur Polytechnic Chandrapur — flagship institute of Sarvodaya Mahila Mandal, nurturing engineering professionals since 1985. Affiliated to MSBTE, approved by AICTE.'
    write('/', shell(rel, '/', 'Home', desc, main, f'<script src="{asset(rel, "home.js")}"></script>'))


# ---------------------------------------------------------------- run
def main():
    src = read_sources()
    build_home()
    count = 1
    for path, (title, body) in src.items():
        rel = '../' * out_dir(path).count('/')
        name = PAGE_SECTION[path][1]
        content = transform(body, path, name, rel)
        full = path in ('/testimonials', '/gallery-2/events/', '/gallery-2/media-speak/', '/gallery-2/bcpc-at-a-glance/')
        inner_page(path, name, content, describe(content, f'{name} – Bajaj Chandrapur Polytechnic, Chandrapur.'), full=full)
        count += 1

    hubs = {
        '/governance/': ('Governance', None, 'Board of management, administrative staff, committees, disclosures, policies, approvals and audit reports.'),
        '/departments/': ('Departments', None, 'Diploma courses approved by AICTE, New Delhi and affiliated to MSBTE.'),
        '/gallery-2/': ('Gallery', {'/gallery-2/events/': '2024/09/12.jpg', '/gallery-2/media-speak/': '2024/09/15.jpg', '/gallery-2/bcpc-at-a-glance/': '2024/09/18.jpg'}, 'Events, media coverage and moments from BCPC.'),
        '/grievance-redressal-2/': ('Grievance', None, 'Student, faculty and parent grievance redressal.'),
    }
    for path, (title, covers, lead) in hubs.items():
        rel = '../' * out_dir(path).count('/')
        inner_page(path, title, hub(rel, path, covers=covers), lead, lead=lead)
        count += 1
    for path in GRIEVANCE:
        name = PAGE_SECTION[path][1]
        inner_page(path, name, grievance_form(path), f'{name} form – Bajaj Chandrapur Polytechnic, Chandrapur.')
        count += 1
    inner_page('/contact-us/', 'Contact Us', contact_page(), 'Bajaj Chandrapur Polytechnic, Chandrapur Campus, Balaji Ward, Chandrapur-442402 Maharashtra. Phone 07172-250540, 9209441985.')
    count += 1
    print(f'built {count} pages')
    if MISSING_IMAGES:
        print(f'{len(MISSING_IMAGES)} photos not stored locally yet (still loaded from the old site)')


if __name__ == '__main__':
    main()
