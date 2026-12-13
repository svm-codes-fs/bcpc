# BCPC — Website Redesign

A modern redesign of the website of **Bajaj Chandrapur Polytechnic, Chandrapur**, with the same content as the original site, a cleaner layout, smooth scrolling and motion.

**Live site:** https://svm-codes-fs.github.io/bcpc/

> This is an unofficial redesign concept. The official website is [bajajpolytechnic.com](https://bajajpolytechnic.com/).

## Highlights

- 46 pages: home, about, governance, all seven departments, admission, facilities, placement, galleries, grievance forms and contact
- Responsive layout from phones to large screens, with a slide-out menu on small screens
- Motion built with GSAP and ScrollTrigger: page transitions, staggered reveals, a pinned photo strip, and Lenis smooth scrolling
- Respects the visitor's reduced-motion setting
- Photo galleries with a full-screen viewer (keyboard, swipe and arrow controls)
- Grievance forms with field-by-field checks
- All 529 photos stored in the repository and sized for the web

## Structure

| Path | What it holds |
| --- | --- |
| `index.html`, `*/index.html` | The generated pages (one folder per page) |
| `assets/site.css`, `assets/pages.css` | Shared styles: design tokens, layout, components |
| `assets/site.js`, `assets/home.js` | Shared behaviour and motion; homepage-only animations |
| `assets/img/` | Photos, in the original year/month folders |
| `assets/icons/` | Favicon and home-screen icon, cut from the college emblem |
| `build.py` | Builds every page from one template |
| `_source/` | Page content, the homepage body, the icon sprite and the photo import script |

## Editing

Pages are generated, so change the content in `_source/` or the template in `build.py`, then rebuild:

```bash
python build.py
```

To add photos from a zip whose entries are named by their old upload path (for example `2024/09/05.jpg`):

```bash
python _source/import_images.py photos.zip
python build.py
```

## Running locally

```bash
python -m http.server 5173
```

Then open http://localhost:5173.

## Credits

Redesigned and developed by **Shivam Raj** — B.E. Computer Engineering (3rd year), Thapar Institute of Engineering and Technology; alumnus of the Computer Engineering Department, Bajaj Chandrapur Polytechnic (batch of 2025). Contact: sraj.coe@gmail.com

Content and photos belong to Bajaj Chandrapur Polytechnic, Chandrapur (Sarvodaya Mahila Mandal). Fonts: Outfit and Work Sans (Google Fonts).
