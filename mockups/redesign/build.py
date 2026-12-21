"""Builds the three Gallery concepts from projects.json (extracted from the live site's content).
Run from this folder: python3 build.py"""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
P = json.loads((HERE / 'projects.json').read_text())
E = html.escape

NAME = 'Yancy Tupas'
ROLE = 'Graphic and brand designer'
PLACE = 'Davao City, Philippines'
INTRO = 'I’m a brand and graphic designer based in Davao, Philippines. I build identities, shape stories and give everyday communication a clear point of view.'
AVAIL = 'Open to full-time, freelance and contract work. Remote-friendly.'
EMAIL = 'tupas.leandro.lt@gmail.com'
RESUME = '../../public/portfolio/yancy-tupas-resume.pdf'
PROFILES = [('LinkedIn', 'https://www.linkedin.com/in/lmbtupas/'), ('Behance', 'https://www.behance.net/leandrotupas')]
SECTIONS = {
    'case-studies': 'Case studies',
    'freelance-work': 'Freelance work',
    'professional-work': 'Professional work',
    'misc': 'Personal work',
}

cases = [p for p in P if p['section'] == 'case-studies']
others = [p for p in P if p['section'] != 'case-studies']
by_section = {key: [p for p in P if p['section'] == key] for key in SECTIONS}


def ratio(p):
    return p['w'] / p['h']


def img(p, cls='', thumb=False, sizes='100vw', eager=False):
    src = p['thumb'] if thumb else p['img']
    srcset = f"{p['thumb']} 560w, {p['img']} {min(p['w'], 1200)}w"
    return (f'<img class="{cls}" src="{src}" srcset="{srcset}" sizes="{sizes}" width="{p["w"]}" height="{p["h"]}" '
            f'alt="{E(p["caption"] or p["title"])}" {"" if eager else "loading=\"lazy\""} decoding="async" />')


def head(title, css):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{E(title)}</title>
<link rel="preload" href="fonts/satoshi-400.woff2" as="font" type="font/woff2" crossorigin />
<link rel="preload" href="fonts/satoshi-700.woff2" as="font" type="font/woff2" crossorigin />
<link rel="stylesheet" href="gallery.css" />
<script>document.documentElement.classList.add('js')</script>
<style>{css}</style>
</head>
<body>
<header class="site-head">
  <a class="stamp" href="#top"><img src="img/lmt.png" alt="" width="32" height="32" />{NAME}</a>
  <nav class="site-nav" aria-label="Main">
    <a href="#work">Work</a>
    <a href="#about">About</a>
    <a href="{RESUME}">Résumé <span class="quiet">(PDF)</span></a>
    <a class="mail" href="mailto:{EMAIL}"><span class="full">{EMAIL}</span><span class="short">Email</span></a>
  </nav>
</header>
'''


def foot():
    ways = ''.join(f'<a class="link" href="{u}">{n}</a>' for n, u in PROFILES)
    return f'''<footer class="site-foot" id="about">
  <p class="ask">{E(AVAIL)}</p>
  <div class="ways">
    <a class="link" href="mailto:{EMAIL}">{EMAIL}</a>
    <a class="link" href="{RESUME}">Download résumé (PDF, 2 pages)</a>
    {ways}
  </div>
  <small>© 2026 {NAME}, {PLACE}</small>
</footer>
<script>
  // Each piece settles once as it first comes into view.
  const io = new IntersectionObserver((entries) => entries.forEach((e) => {{
    if (e.isIntersecting) {{ e.target.classList.add('is-in'); io.unobserve(e.target); }}
  }}), {{ rootMargin: '0px 0px -8% 0px' }});
  document.querySelectorAll('.settle').forEach((el) => io.observe(el));
</script>
'''


def label(p, case=False):
    lines = [f'<span class="title">{E(p["title"])}</span>, {E(p["year"])}']
    lines.append(f'<span class="quiet">{E(p["role"])}</span>')
    if case:
        lines.append('<span class="cta">View case study</span>')
    return '<p class="label">' + '<br />'.join(lines) + '</p>'


# 1. Salon wall ---------------------------------------------------------------------------------------------
def salon():
    # Two rows of case studies, hung on a shared centre line. Each frame is as tall as the tallest piece in its
    # row; the piece sits centred in it, and every label lines up underneath.
    rows = [(cases[0], 56, cases[1], 36), (cases[2], 31, cases[3], 45)]
    wall = []
    for i, (a, wa, b, wb) in enumerate(rows):
        h = max(wa / ratio(a), wb / ratio(b))
        pieces = ''
        for p, w in ((a, wa), (b, wb)):
            pieces += (f'<a class="piece settle" href="{p["href"]}" style="--w:{w}%;--frame:{w / h:.4f}">'
                       f'<span class="frame">{img(p, sizes=f"(max-width: 48em) 100vw, {w}vw", eager=i == 0)}</span>'
                       f'{label(p, case=True)}</a>')
        wall.append(f'<div class="row row-{i + 1}">{pieces}</div>')

    more = ''
    for key in ('freelance-work', 'professional-work', 'misc'):
        items = ''.join(
            f'<li><a class="small-piece settle" href="{p["href"]}"><span class="small-frame">{img(p, thumb=True, sizes="22rem")}</span>'
            f'<span class="label"><span class="title">{E(p["title"])}</span>, {E(p["year"])}<br /><span class="quiet">{E(p["role"])}</span></span></a></li>'
            for p in by_section[key])
        more += f'<section class="group"><h2>{SECTIONS[key]} <span class="quiet">{len(by_section[key])}</span></h2><ul>{items}</ul></section>'

    css = '''
  .intro { display: grid; gap: 2rem; padding: clamp(2.5rem, 9vh, 6rem) var(--margin) clamp(3rem, 9vh, 6rem); }
  .intro h1 { font-size: var(--t-title); font-weight: 700; line-height: 1.1; letter-spacing: -0.01em; }
  .intro .wall-text { max-inline-size: 34ch; margin-block-start: 1rem; font-size: var(--t-lead); line-height: 1.4; }
  .facts { display: grid; gap: 0.25rem; align-content: end; font-size: var(--t-label); }
  .facts a { display: inline-flex; align-items: center; min-block-size: 2.75rem; }
  @media (min-width: 64em) { .intro { grid-template-columns: 7fr 4fr; align-items: end; } }

  .wall { display: grid; gap: clamp(3.5rem, 10vh, 7rem); padding-inline: var(--margin); }
  .row { display: flex; flex-wrap: wrap; gap: 2.5rem 4%; align-items: flex-start; }
  .row-2 { padding-inline-start: 9%; justify-content: flex-start; }
  .piece { inline-size: var(--w); text-decoration: none; }
  .frame { display: grid; align-items: center; aspect-ratio: var(--frame); }
  .frame img { inline-size: 100%; }
  .piece .label { margin-block-start: 1rem; }
  .cta { color: var(--link); text-decoration: underline; text-underline-offset: 0.2em; }
  .piece:hover .cta { text-decoration-thickness: 2px; }
  @media (max-width: 48em) {
    .row, .row-2 { padding: 0; }
    .piece { inline-size: 100%; }
    .frame { aspect-ratio: auto; }
  }

  .more { display: grid; gap: clamp(3rem, 8vh, 5rem); margin-block-start: clamp(6rem, 16vh, 10rem); padding-inline: var(--margin); }
  .group h2 { margin-block-end: 1.5rem; padding-block-end: 0.75rem; border-block-end: 1px solid var(--rule); font-size: var(--t-lead); font-weight: 700; }
  .group ul { display: flex; flex-wrap: wrap; gap: 2.5rem clamp(1.5rem, 3vw, 3rem); align-items: flex-start; }
  .small-piece { display: grid; gap: 0.75rem; inline-size: min(17rem, 40vw); text-decoration: none; }
  /* Hung on the row's centre line: every small frame is the same height, each piece centred in it. */
  .small-frame { display: block; block-size: 11rem; }
  .small-frame img { inline-size: 100%; block-size: 100%; object-fit: contain; object-position: left center; }
  .small-piece:hover .title { text-decoration: underline; text-underline-offset: 0.2em; }
  @media (max-width: 48em) { .small-frame { block-size: 7.5rem; } }
'''
    facts = ''.join(f'<a class="link" href="{u}">{n}</a>' for n, u in PROFILES)
    body = f'''<main id="top">
  <section class="intro" aria-labelledby="name">
    <div>
      <h1 id="name">{NAME}<br /><span class="quiet">{ROLE}, {PLACE}</span></h1>
      <p class="wall-text">{E(INTRO)}</p>
    </div>
    <div class="facts">
      <p>{E(AVAIL)}</p>
      <a class="link" href="{RESUME}">Download résumé (PDF, 2 pages)</a>
      <a class="link" href="mailto:{EMAIL}">{EMAIL}</a>
      {facts}
    </div>
  </section>
  <section class="wall" id="work" aria-label="Case studies">{''.join(wall)}</section>
  <div class="more">{more}</div>
</main>
'''
    return head(f'{NAME}: Salon wall concept', css) + body + foot() + '</body></html>'


# 2. Monograph ----------------------------------------------------------------------------------------------
def monograph():
    contents = ''.join(
        f'<li><a href="#plate-{i}"><span class="n">{i}</span><span>{E(p["title"])}</span><span class="quiet">{E(p["year"])}</span></a></li>'
        for i, p in enumerate(cases, 1))
    plates = ''.join(
        f'''<section class="plate" id="plate-{i}" aria-labelledby="plate-{i}-title">
  <figure>
  <a class="plate-art settle" href="{p['href']}">{img(p, sizes='(max-width: 48em) 100vw, 70vw')}</a>
  <figcaption class="plate-caption">
    <p class="quiet">Plate {i}</p>
    <h2 id="plate-{i}-title">{E(p['title'])}, {E(p['year'])}</h2>
    <p>{E(p['role'])}. <em>{E(p['caption'])}</em></p>
    <a class="link" href="{p['href']}">Read the case study</a>
  </figcaption>
  </figure>
</section>''' for i, p in enumerate(cases, 1))
    index = ''
    for key in ('freelance-work', 'professional-work', 'misc'):
        items = ''.join(
            f'<li><a href="{p["href"]}"><img src="{p["thumb"]}" width="{p["w"]}" height="{p["h"]}" alt="" loading="lazy" />'
            f'<span><span class="title">{E(p["title"])}</span> <span class="quiet">{E(p["year"])}</span><br /><span class="quiet">{E(p["role"])}</span></span></a></li>'
            for p in by_section[key])
        index += f'<section><h3>{SECTIONS[key]}</h3><ul>{items}</ul></section>'
    css = '''
  .title-page { display: grid; gap: 3rem; min-block-size: calc(100svh - 5.5rem); align-content: space-between; padding: clamp(2rem, 8vh, 5rem) var(--margin) 3rem; }
  .title-page h1 { font-size: var(--t-display); font-weight: 900; line-height: 0.98; letter-spacing: -0.02em; }
  .title-page h1 span { display: block; font-weight: 400; color: var(--quiet); }
  .title-page .intro { max-inline-size: 36ch; margin-block-start: 1.5rem; font-size: var(--t-lead); line-height: 1.4; }
  .title-page .avail { margin-block-start: 1rem; }
  .contents h2 { margin-block-end: 0.75rem; font-size: var(--t-label); font-weight: 500; color: var(--quiet); }
  .contents a { display: grid; grid-template-columns: 2rem minmax(0, 1fr) auto; gap: 1rem; overflow-wrap: anywhere; padding-block: 0.6rem; border-block-start: 1px solid var(--rule); text-decoration: none; font-size: var(--t-lead); font-weight: 500; }
  .contents a:hover span:nth-child(2) { text-decoration: underline; text-underline-offset: 0.2em; }
  .contents .n { color: var(--quiet); font-variant-numeric: tabular-nums; }
  .contents .extra a { grid-template-columns: 2rem minmax(0, 1fr); font-size: var(--t-body); }
  @media (max-width: 48em) { .contents a { font-size: var(--t-body); } }
  @media (min-width: 64em) { .title-page { grid-template-columns: 7fr 5fr; align-items: end; } }

  /* Each plate takes a page: the piece at its own proportions, the caption set like a book's. */
  .plate { display: grid; align-content: center; gap: 1.5rem; min-block-size: 100svh; padding: 3rem var(--margin); border-block-start: 1px solid var(--rule); }
  .plate figure { display: grid; gap: 1.25rem; justify-self: center; inline-size: fit-content; max-inline-size: 100%; }
  .plate-art img { max-block-size: 70svh; inline-size: auto; max-inline-size: min(100%, 72rem); }
  .plate-caption { display: grid; gap: 0.25rem; contain: inline-size; font-size: var(--t-label); }
  .plate-caption h2 { font-size: var(--t-lead); font-weight: 700; }
  .plate-caption em { font-style: italic; }
  .plate-caption .link { justify-self: start; margin-block-start: 0.5rem; min-block-size: 2.75rem; display: inline-flex; align-items: center; }

  .book-index { padding: clamp(4rem, 12vh, 8rem) var(--margin) 0; border-block-start: 1px solid var(--rule); }
  .book-index h2 { font-size: var(--t-title); font-weight: 700; margin-block-end: 2rem; }
  .book-index .cols { display: grid; gap: 3rem 4rem; }
  @media (min-width: 64em) { .book-index .cols { grid-template-columns: repeat(3, 1fr); } }
  .book-index h3 { margin-block-end: 0.5rem; font-size: var(--t-label); font-weight: 500; color: var(--quiet); }
  .book-index a { display: grid; grid-template-columns: 4rem 1fr; gap: 1rem; align-items: center; padding-block: 0.75rem; border-block-start: 1px solid var(--rule); text-decoration: none; font-size: var(--t-label); }
  .book-index img { inline-size: 4rem; block-size: 3rem; object-fit: contain; object-position: left center; }
  .book-index .title { font-weight: 700; }
  .book-index a:hover .title { text-decoration: underline; text-underline-offset: 0.2em; }
'''
    body = f'''<main id="top">
  <section class="title-page" aria-labelledby="name">
    <div>
      <h1 id="name">{NAME}<span>{ROLE}, 2021 to now</span></h1>
      <p class="intro">{E(INTRO)}</p>
      <p class="avail quiet">{E(AVAIL)}</p>
    </div>
    <nav class="contents" id="work" aria-label="Contents">
      <h2>Contents</h2>
      <ol>{contents}</ol>
      <ul class="extra"><li><a href="#index"><span class="n"></span><span>Other work, {len(others)} projects</span></a></li><li><a href="#about"><span class="n"></span><span>Colophon and contact</span></a></li></ul>
    </nav>
  </section>
  {plates}
  <section class="book-index" id="index" aria-labelledby="index-title">
    <h2 id="index-title">Other work</h2>
    <div class="cols">{index}</div>
  </section>
</main>
'''
    return head(f'{NAME}: Monograph concept', css) + body + foot().replace(
        '<small>', '<small>Set in Satoshi. ') + '</body></html>'


# 3. Contact sheet ------------------------------------------------------------------------------------------
def contact_sheet():
    filters = '<button type="button" aria-pressed="true" data-filter="all">All work <span class="quiet">22</span></button>' + ''.join(
        f'<button type="button" aria-pressed="false" data-filter="{k}">{v} <span class="quiet">{len(by_section[k])}</span></button>'
        for k, v in SECTIONS.items())
    frames = ''.join(
        f'''<li class="shot" data-section="{p['section']}" style="--r:{ratio(p):.4f}">
  <a href="{p['href']}">{img(p, thumb=True, sizes='(max-width: 48em) 50vw, 25vw')}
  <span class="label">{'<span class="mark" aria-hidden="true"></span>' if p['section'] == 'case-studies' else ''}<span class="title">{E(p['title'])}</span>, {E(p['year'])}{'<span class="visually-hidden">, case study</span>' if p['section'] == 'case-studies' else ''}<br /><span class="quiet">{E(p['role'])}</span></span></a>
</li>''' for p in P)
    css = '''
  .hire { display: grid; gap: 1.5rem; padding: clamp(2rem, 7vh, 4.5rem) var(--margin) 2.5rem; }
  .hire h1 { max-inline-size: 26ch; font-size: var(--t-title); font-weight: 700; line-height: 1.15; letter-spacing: -0.01em; }
  .hire h1 .quiet { font-weight: 400; }
  .hire p { max-inline-size: 60ch; font-size: var(--t-label); }
  @media (min-width: 64em) { .hire { grid-template-columns: 7fr 4fr; align-items: end; } }

  .filters { position: sticky; top: 0; z-index: 2; display: flex; flex-wrap: wrap; gap: 0.5rem; padding: 0.75rem var(--margin); background: var(--wall); border-block: 1px solid var(--rule); }
  .filters button { min-block-size: 2.75rem; padding: 0 1rem; border: 1px solid var(--rule); border-radius: 999px; background: none; color: var(--ink); font: 500 var(--t-label) Satoshi, sans-serif; cursor: pointer; }
  .filters button:hover { border-color: var(--ink); }
  .filters button[aria-pressed='true'] { background: var(--ink); border-color: var(--ink); color: var(--wall); }
  .filters button[aria-pressed='true'] .quiet { color: #b5b5b5; }

  /* A contact sheet: every project at its true proportions, rows justified to the same height. */
  .sheet { display: flex; flex-wrap: wrap; gap: 2.5rem 1.5rem; padding: 2.5rem var(--margin) 0; }
  .sheet::after { content: ''; flex-grow: 999; }
  .shot { flex: var(--r) 1 calc(var(--r) * var(--row)); --row: 13rem; max-inline-size: calc(var(--r) * 22rem); }
  .shot[hidden] { display: none; }
  .shot a { display: grid; gap: 0.75rem; text-decoration: none; }
  .shot img { inline-size: 100%; aspect-ratio: var(--r); }
  .shot .label { font-size: var(--t-small); line-height: 1.45; }
  .shot .title { font-size: var(--t-label); }
  .shot a:hover .title { text-decoration: underline; text-underline-offset: 0.2em; }
  .mark { display: inline-block; inline-size: 0.6em; block-size: 0.6em; margin-inline-end: 0.4em; background: var(--ink); vertical-align: 0.05em; }
  @media (max-width: 48em) { .shot { --row: 7.5rem; } .sheet { gap: 1.75rem 1rem; } }
  @media (prefers-reduced-motion: no-preference) {
    ::view-transition-group(*) { animation-duration: 320ms; animation-timing-function: var(--ease); }
  }
'''
    body = f'''<main id="top">
  <section class="hire" aria-labelledby="name">
    <h1 id="name">{NAME} <span class="quiet">is a {ROLE.lower()} in {PLACE}.</span></h1>
    <p>{E(INTRO)} <strong>{E(AVAIL)}</strong> <a class="link" href="{RESUME}">Résumé (PDF)</a></p>
  </section>
  <div class="filters" role="group" aria-label="Show work by section" id="work">{filters}</div>
  <ul class="sheet" aria-live="polite">{frames}</ul>
</main>
'''
    script = '''<script>
  // Filters show one section at a time; the sheet re-flows with a short transition where supported.
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const shots = [...document.querySelectorAll('.shot')];
  shots.forEach((s, i) => { s.style.viewTransitionName = `shot-${i}`; });
  buttons.forEach((b) => b.addEventListener('click', () => {
    const apply = () => {
      buttons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      shots.forEach((s) => { s.hidden = b.dataset.filter !== 'all' && s.dataset.section !== b.dataset.filter; });
    };
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (document.startViewTransition && !still) document.startViewTransition(apply); else apply();
  }));
</script>'''
    return head(f'{NAME}: Contact sheet concept', css) + body + foot() + script + '</body></html>'


(HERE / '1-salon-wall.html').write_text(salon())
(HERE / '2-monograph.html').write_text(monograph())
(HERE / '3-contact-sheet.html').write_text(contact_sheet())
print('built')
