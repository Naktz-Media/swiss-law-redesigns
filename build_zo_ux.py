"""Builds the zanettilaw.ch redesign from _data/zl.json into zanettilaw/ (DE at the root, EN in en/)."""
import json, re, html, os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, os.environ.get('ZL_OUT', 'zanettilaw'))
D = json.load(open(os.path.join(ROOT, '_data/zl.json'), encoding='utf-8'))

KEYS = ['services', 'notary', 'team', 'pubs', 'contact', 'members']
SLUG = {
 'de': dict(home='', services='dienstleistung/', notary='beurkundungen/', team='team/', pubs='publikationen/',
            contact='kontakt/', members='mitgliedschaften/', imprint='impressum/', privacy='datenschutz/'),
 'en': dict(home='en/', services='en/services/', notary='en/memberships-1/', team='en/team/', pubs='en/publications/',
            contact='en/contact/', members='en/memberships/', imprint='en/imprint/', privacy='en/data-protection/'),
}
HEADIMG = dict(home='1_zanetti_home_2x-2.jpg', services='1028_zanetti_dienstleistungen_2x_neu.jpg', notary='1198_shutterstock_364368866.jpg',
               team='1029_zanetti_team_2x-2.jpg', pubs='1030_zanetti_publikationen_2x.jpg', contact='1032_zanetti_kontakt_2x-1.jpg',
               members='1033_zanetti_mitgliedschaften_2x.jpg')
ICONS = ['1045_arbeitsrecht.svg', '1048_familienrecht.svg', '1048_familienrecht.svg', '1049_vertragsrecht.svg', '1044_gesellschaftsrecht.svg',
         '1046_strafrecht.svg', '1047_steuerrecht.svg', '1050_notariat.svg', '1052_zivilprozess.svg', '1053_schuldbetreuung.svg', '1051_schiedsverfahren.svg']
AWARD_YEARS = ['2019', '2022', '2023', '2024', '2025', '2026']
AWARDS = [('1037_pme_bilanz_takch2026_logo_de_ausgabe.jpg', '2026'), ('1038_pme_bilanz_takch2025_logo_de_ausgabe_zugeschnitten.jpg', '2025'),
          ('1039_pme_bilanz_takch2024_logo_de_ausgabe.png', '2024')]
OFFICES = {
 'de': [('Head Office Zug', ['Zanetti Rechtsanwälte AG', 'Blegistrasse 9', '6340 Baar, Zug']),
        ('Office Zürich', ['Zanetti Rechtsanwälte AG', 'Allmendstrasse 2', '8105 Regensdorf, Zürich']),
        ('Office Schwyz', ['Zanetti Rechtsanwälte AG', 'Dorfplatz 2b', '6405 Immensee'])],
 'en': [('Head Office Zug', ['Zanetti Rechtsanwälte AG', 'Blegistrasse 9', '6340 Baar, Zug']),
        ('Office Zürich', ['Zanetti Rechtsanwälte AG', 'Allmendstrasse 2', '8105 Regensdorf, Zürich']),
        ('Office Schwyz', ['Zanetti Rechtsanwälte AG', 'Glorihöchi 4', '6403 Küssnacht am Rigi, Schwyz'])],
}
UI = {
 'de': dict(name='Zanetti Rechtsanwälte', menu='Menü', groups=['Beratung', 'Prozessführung'], more='Mehr', close='Schliessen',
            contact_cta='Kontakt aufnehmen', write='Schreiben Sie uns', write_sub='Ihre Nachricht öffnet sich in Ihrem E-Mail-Programm, adressiert an info@zanettilaw.ch.',
            f_name='Name', f_mail='E-Mail', f_phone='Telefon', f_msg='Ihr Anliegen', send='Nachricht vorbereiten',
            imprint='Impressum', privacy='Datenschutz', lang='Sprache', award='Top Anwaltskanzlei', award_by='Bilanz & PME',
            portrait='Porträt', team_hint='Name wählen für Werdegang, Sprachen und Kontakt', items='{n} Gebiete', pubs_n='{n} Publikationen',
            quote_by='Mahatma Gandhi (1869 – 1948)', skip='Zum Inhalt', home='Startseite', phone_l='Telefon', fax_l='Fax', all_services='Alle Dienstleistungen'),
 'en': dict(name='Zanetti Attorneys at Law', menu='Menu', groups=['Advisory', 'Litigation'], more='More', close='Close',
            contact_cta='Get in touch', write='Write to us', write_sub='Your message opens in your e-mail program, addressed to info@zanettilaw.ch.',
            f_name='Name', f_mail='E-mail', f_phone='Phone', f_msg='Your matter', send='Prepare message',
            imprint='Imprint', privacy='Data protection', lang='Language', award='Top Law Firm', award_by='Bilanz & PME',
            portrait='Portrait', team_hint='Choose a name for background, languages and contact', items='{n} areas', pubs_n='{n} publications',
            quote_by='Mahatma Gandhi (1869 – 1948)', skip='Skip to content', home='Home', phone_l='Phone', fax_l='Fax', all_services='All services'),
}

e = lambda s: html.escape(s or '', quote=True)
T = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def body_html(h):
    """Tidy imported rich text: demote headings, drop empty nodes and asset paths."""
    h = re.sub(r'</?(div|section|main|article|picture|source)[^>]*>', '', h)
    h = re.sub(r'<h1>(.*?)</h1>', r'<h3>\1</h3>', h)
    h = re.sub(r'<h4>(.*?)</h4>', r'<h3>\1</h3>', h)
    h = re.sub(r'<p>\s*(<br\s*/?>\s*)*</p>', '', h)
    h = re.sub(r'<p>\s*<img[^>]*>\s*</p>', '', h)
    h = re.sub(r'<p>(<br\s*/?>\s*)+', '<p>', h)
    h = h.replace('<ul> <li></li>', '<ul>').replace('<li></li>', '')
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', h)
    return h.strip()


def section_parts(h):
    """From an imported page: (headings, body html) of the main <section>."""
    m = re.search(r'<section>(.*)</section>', h, re.S)
    s = m.group(1) if m else h
    heads = [T(x) for x in re.findall(r'<h2>(.*?)</h2>', s, re.S)]
    s = re.sub(r'<h2>.*?</h2>', '', s, flags=re.S)
    s = re.sub(r'<iframe.*?</iframe>', '', s, flags=re.S)
    s = re.sub(r'</?div>', '', s)
    return heads, body_html(s)


class Page:
    def __init__(self, l, key):
        self.l, self.key = l, key
        self.depth = SLUG[l][key].count('/')
        self.b = '../' * self.depth

    def href(self, key, l=None):
        target = SLUG[l or self.l][key]
        return (self.b + target) if target else (self.b or './')


def nav_labels(l):
    return dict(zip(KEYS, D[l]['nav']))



# ================================================================== zo_base
# Page structure taken from the original zanettilaw.ch, not from the modern redesign:
# fixed bar with logo, menu and D/E; a full-width header photograph on every page
# (the Gandhi quote on the home photo); one content section per page; a four-column
# footer (Zug, Zürich, Schwyz, Links). Skins (zo_fd / zo_ux / zo_sf) restyle this
# and may override any function below.

FONTS = ''          # Google Fonts stylesheet URL, set by the skin
BAR_LOGO = 'logo.svg'
FOOT_LOGO = 'logo-white.svg'
BODY_CLASS = ''

TEL, TEL_H, FAX_H, MAIL = '+41417663585', '+41 41 766 35 85', '+41 41 766 35 80', 'info@zanettilaw.ch'
OFFICES['en'] = [('Head Office Zug', ['Zanetti Rechtsanwälte AG', 'Blegistrasse 9', '6340 Baar, Zug']),
                 ('Office Zürich', ['Zanetti Rechtsanwälte AG', 'Allmendstrasse 2', '8105 Regensdorf, Zürich']),
                 ('Office Schwyz', ['Zanetti Rechtsanwälte AG', 'Dorfplatz 2b', '6405 Immensee, Schwyz'])]
MADE_BY = {'de': 'Gestaltet von', 'en': 'Designed by'}
CREDITS = json.load(open(os.path.join(OUT, 'img/credits.json'), encoding='utf-8'))
X = {
 'de': dict(bio='Werdegang', links='Links', maps='Route planen', readmore='Weiterlesen', less='Weniger anzeigen',
            call='Telefon', mail='E-Mail', fax='Fax', pics='Bilder', areas='Rechtsgebiete', mail_person='E-Mail an',
            de_note='Dieser Abschnitt ist auf der englischen Seite der Kanzlei nur auf Deutsch verfügbar.',
            more='Mehr erfahren', team_all='Zum Team', contact='Kontakt aufnehmen', awards='Auszeichnungen',
            jump='Direkt zu', foot_w='Fusszeile', offices='Standorte', reach='Sie erreichen uns wie folgt:'),
 'en': dict(bio='Background', links='Links', maps='Plan route', readmore='Read more', less='Show less',
            call='Phone', mail='E-mail', fax='Fax', pics='Pictures', areas='Areas of law', mail_person='E-mail',
            de_note='This section is only available in German.',
            more='Learn more', team_all='Meet the team', contact='Get in touch', awards='Awards',
            jump='Jump to', foot_w='footer', offices='Offices', reach='You can reach us as follows:'),
}


def body_html(h):
    h = re.sub(r'</?(div|section|main|article|picture|source)[^>]*>', '', h)
    h = re.sub(r'<h1>(.*?)</h1>', r'<h3>\1</h3>', h)
    h = re.sub(r'<h4>(.*?)</h4>', r'<h3>\1</h3>', h)
    h = re.sub(r'<p>\s*(<br\s*/?>\s*)*</p>', '', h)
    h = re.sub(r'<p>\s*<img[^>]*>\s*</p>', '', h)
    h = re.sub(r'<p>(<br\s*/?>\s*)+', '<p>', h)
    h = h.replace('<ul> <li></li>', '<ul>').replace('<li></li>', '')
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', h)
    return h.strip()


def section_parts(h):
    m = re.search(r'<section>(.*)</section>', h, re.S)
    s = m.group(1) if m else h
    heads = [T(x) for x in re.findall(r'<h2>(.*?)</h2>', s, re.S)]
    s = re.sub(r'<h2>.*?</h2>', '', s, flags=re.S)
    s = re.sub(r'<iframe.*?</iframe>', '', s, flags=re.S)
    s = re.sub(r'</?div>', '', s)
    return heads, body_html(s)


class Page:
    def __init__(self, l, key):
        self.l, self.key = l, key
        self.b = '../' * SLUG[l][key].count('/')

    def href(self, key, l=None):
        t = SLUG[l or self.l][key]
        return (self.b + t) if t else (self.b or './')


def nav_labels(l):
    return dict(zip(KEYS, D[l]['nav']))


def services_list(l):
    return [dict(s, icon=ICONS[i], uid=f"{s['id']}-{i}", de_only=(l == 'en' and s['title'] == 'Familienrecht')) for i, s in enumerate(D[l]['services'])]


def team_img(m):
    return f"{m['img'].split('/')[-2]}_{os.path.basename(m['img'])}" if m.get('img') else ''


def roles(m):
    return [x.strip() for x in re.sub(r',\s*$', '', m['role']).split(',') if x.strip()]


def teaser_lines(m):
    return [T(x) for x in re.split(r'<br\s*/?>', m.get('teaser') or '') if T(x)]


def excerpt(h, n=150):
    m = re.search(r'<p>(.*?)</p>', h, re.S)
    t = T(m.group(1)) if m else T(h)
    s = re.match(r'(.+?[.!?])(\s|$)', t)
    t = s.group(1) if s and len(s.group(1)) > 40 else t
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'


def quote_text(l):
    q = re.search(r'<h3>(.*?)</h3>', D[l]['quote'] or '', re.S)
    q = q.group(1) if q else D[l]['quote']
    return ' '.join(T(x) for x in re.split(r'<br\s*/?>', q) if T(x))


def widgets(l):
    return [(x['title'].rstrip(':').strip(), [T(p) for p in re.findall(r'<p>(.*?)</p>', x['html'], re.S) if T(p)]) for x in D[l]['widgets']]


# ------------------------------------------------------------------ frame
def head(pg, title, desc):
    alt = ''.join(f'<link rel="alternate" hreflang="{x}" href="{pg.href(pg.key, x)}">' for x in ('de', 'en'))
    fonts = (f'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
             f'<link href="{FONTS}" rel="stylesheet">\n') if FONTS else ''
    return f'''<!doctype html>
<html lang="{pg.l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc[:300])}">
{alt}
<link rel="icon" href="{pg.b}assets/favicon.svg" type="image/svg+xml">
{fonts}<link rel="stylesheet" href="{pg.b}assets/site.css?v={VER}">
<script>document.documentElement.classList.add('js')</script>
</head>
'''


def top(pg):
    l = pg.l
    n = nav_labels(l)
    links = ''.join(f'<a href="{pg.href(k)}"{" aria-current=\"page\"" if k == pg.key else ""}>{e(n[k])}</a>' for k in KEYS)
    lg = ''.join(f'<a href="{pg.href(pg.key, x)}" hreflang="{x}" lang="{x}"{" aria-current=\"true\"" if x == l else ""} aria-label="{"Deutsch" if x == "de" else "English"}">{"D" if x == "de" else "E"}</a>' for x in ('de', 'en'))
    return f'''<a class="skip" href="#main">{UI[l]["skip"]}</a>
<header class="bar">
  <div class="wrap bar-in">
    <a class="logo" href="{pg.href('home')}" aria-label="{e(UI[l]['name'])} – {UI[l]['home']}"><img src="{pg.b}img/{BAR_LOGO}" alt="{e(UI[l]['name'])}" width="200" height="42"></a>
    <nav class="nav" id="menu" aria-label="{e(UI[l]['name'])}">{links}<span class="langs">{lg}</span></nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="vh">{UI[l]['menu']}</span></button>
  </div>
</header>'''


def banner(pg, img, alt=''):
    """The original's header photograph, full width, on every subpage."""
    return f'<div class="banner"><img src="{pg.b}img/{img}" alt="{e(alt)}" width="2000" height="833"></div>\n'


def title_block(title, lead=''):
    title = title.replace('Gesellschaftsgründungen', 'Gesellschafts­gründungen')
    return f'<div class="title"><h1 id="h1" class="h1">{e(title)}</h1>{f"<p class=lead>{e(lead)}</p>" if lead else ""}</div>'


def credits_html(pg):
    items = [f'<a href="{e(c["page"])}">{e(c["title"])}</a>, {e(c["creator"])}, {e(c["license"])}' for c in CREDITS]
    return f'<p class="credits">{X[pg.l]["pics"]}: ' + '; '.join(items) + '</p>' if items else ''


def office_lines(ln, where=''):
    w = f'<span class="vh"> ({e(where)})</span>' if where else ''
    return f'<p>{"<br>".join(e(x) for x in ln)}</p><p>T <a href="tel:{TEL}">{TEL_H}{w}</a><br>F {FAX_H}<br><a href="mailto:{MAIL}">{MAIL}{w}</a></p>'


def offices_block(pg, cls='offs', maps=True):
    out = ''
    for name, ln in OFFICES[pg.l]:
        q = '+'.join(ln[1:]).replace(' ', '+')
        route = f'<p><a class="route" href="https://www.google.com/maps/search/?api=1&amp;query={e(q)}" rel="noopener">{e(X[pg.l]["maps"])}<span class="vh">: {e(name)}</span></a></p>' if maps else ''
        out += f'<div class="off"><h3>{e(name)}</h3>{office_lines(ln, name)}{route}</div>'
    return f'<div class="{cls}">{out}</div>'


def footer(pg):
    l = pg.l
    offs = ''.join(f'<div class="f-col"><h2>{e(nm.replace("Head Office ", "").replace("Office ", ""))}</h2>{office_lines(ln, nm.replace("Head Office ", "").replace("Office ", "") + " " + X[l]["foot_w"])}</div>' for nm, ln in OFFICES[l])
    other = 'en' if l == 'de' else 'de'
    return f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      {offs}
      <div class="f-col"><h2>{e(X[l]['links'])}</h2><p><a href="{pg.href('imprint')}">{e(UI[l]['imprint'])}</a><br><a href="{pg.href('privacy')}">{e(UI[l]['privacy'])}</a><br><a href="{pg.href(pg.key, other)}" lang="{other}" hreflang="{other}">{'English' if l == 'de' else 'Deutsch'}</a></p></div>
    </div>
    <div class="foot-legal"><img src="{pg.b}img/{FOOT_LOGO}" alt="{e(UI[l]['name'])}" width="160" height="34" class="foot-logo"><p>©2026 Zanetti Rechtsanwälte</p><a class="made" href="https://naktz.com/" rel="noopener"><span>{MADE_BY[l]}</span><img src="{pg.b}img/naktz-logo.png" alt="Naktz Media" width="105" height="30"></a></div>
    {credits_html(pg)}
  </div>
</footer>
<script src="{pg.b}assets/site.js?v={VER}" defer></script>
</body>
</html>
"""


def body_open(cls=''):
    c = ' '.join(x for x in (BODY_CLASS, cls) if x)
    return f'<body{f" class={chr(34)}{c}{chr(34)}" if c else ""}>\n'


# ------------------------------------------------------------------ home (original: photo + quote, intro, three columns with a seal each)
def seal(pg, i):
    f, y = AWARDS[i % len(AWARDS)]
    return f'<img class="seal" src="{pg.b}img/{f}" alt="{e(UI[pg.l]["award"])} {y}, {UI[pg.l]["award_by"]}" width="900" height="900" loading="lazy">'


def home_hero(pg):
    l = pg.l
    return f'''<header class="hero">
  <img class="hero-img" src="{pg.b}img/{HEADIMG['home']}" alt="" width="2000" height="1111">
  <blockquote class="hero-q"><p>{e(quote_text(l))}</p><footer>{e(UI[l]['quote_by'])}</footer></blockquote>
</header>
'''


def home_intro(pg):
    l = pg.l
    cols = ''.join(f'<article class="col"><h2 class="h3">{e(t)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps) + f'{seal(pg, i)}</article>' for i, (t, ps) in enumerate(widgets(l)))
    return f'''<section class="sec intro" aria-labelledby="h1"><div class="wrap">
  <h1 id="h1" class="h1">{e(T(D[l]['home_title']))}</h1>
  <div class="cols">{cols}</div>
</div></section>
'''


def home_extra(pg):
    return ''


def page_home(l):
    pg = Page(l, 'home')
    s = head(pg, f"{UI[l]['name']} – Zug · Zürich · Schwyz", T(D[l]['home_title']))
    s += body_open('home') + top(pg) + home_hero(pg)
    s += '<main id="main">\n' + home_intro(pg) + home_extra(pg) + '</main>\n'
    return s + footer(pg)


# ------------------------------------------------------------------ services (original: side menu Beratung / Prozessführung beside every area)
def page_services(l):
    pg = Page(l, 'services')
    d = D[l]
    svc = services_list(l)
    side = ''
    for g, gk in ((UI[l]['groups'][0], 'beratung'), (UI[l]['groups'][1], 'prozess')):
        side += f'<h2 class="side-h">{e(g)}</h2><ul>' + ''.join(f'<li><a href="#{x["uid"]}"{" lang=de" if x["de_only"] else ""}>{e(x["title"])}</a></li>' for x in svc if x['group'] == gk) + '</ul>'
    secs = ''
    for x in svc:
        lang = ' lang="de"' if x['de_only'] else ''
        note = f'<p class="de-note" lang="{l}">{e(X[l]["de_note"])}</p>' if x['de_only'] else ''
        secs += f'''<article class="svc" id="{x['uid']}"{lang}>
  <div class="svc-h"><img src="{pg.b}img/{x['icon']}" alt="" width="48" height="48"><h2 class="h2">{e(x['title'])}</h2></div>
  <div class="svc-b" id="{x['uid']}-b">{note}<div class="rich">{body_html(x['html'])}</div></div>
  <button class="svc-more" type="button" aria-expanded="false" aria-controls="{x['uid']}-b" data-less="{e(X[l]['less'])}"><span class="lbl">{e(X[l]['readmore'])}</span><span class="vh">: {e(x['title'])}</span></button>
</article>
'''
    s = head(pg, f"{d['nav'][0]} · {UI[l]['name']}", d['services_title'])
    s += body_open('services') + top(pg) + banner(pg, HEADIMG['services'])
    s += f'''<main id="main">
<section class="sec"><div class="wrap">
  {title_block(d['services_title'])}
  <div class="svc-wrap">
    <nav class="side" aria-label="{e(X[l]['areas'])}">{side}</nav>
    <div class="svcs">{secs}</div>
  </div>
</div></section>
</main>
'''
    return s + footer(pg)


# ------------------------------------------------------------------ text pages
def doc_blocks(body):
    body = re.sub(r'<li>\s*<ul>(.*?)</ul>\s*</li>', r'\1', body, flags=re.S)
    body = re.sub(r'<p><strong>([^<]+)</strong>\s*<br\s*/?>\s*', r'<p><strong>\1</strong></p><p>', body)
    parts = re.split(r'<p><strong>([^<]+)</strong></p>', body)
    intro, blocks, closing = parts[0].strip(), [], ''
    for t, h in zip(parts[1::2], parts[2::2]):
        blocks.append([T(t).rstrip(':').strip(), h.strip()])
    if blocks and not blocks[-1][1]:
        closing = blocks.pop()[0]
    if blocks:
        last = blocks[-1][1]
        m = re.search(r'<p>([^<]{8,80})</p>\s*$', last)
        if m and '</ul>' in last:
            closing, blocks[-1][1] = T(m.group(1)), last[:m.start()].strip()
    return intro, blocks, closing


def page_generic(l, key, src, img=None):
    pg = Page(l, key)
    d = D[l]
    heads, body = section_parts(d[src])
    title = heads[0].rstrip(' –') if heads else nav_labels(l).get(key, key)
    lead = ' '.join(heads[1:]) if len(heads) > 1 else ''
    intro, blocks, closing = doc_blocks(body)
    s = head(pg, f"{title} · {UI[l]['name']}", T(body)[:200])
    s += body_open(key) + top(pg) + banner(pg, img or HEADIMG['home'])
    if key == 'notary':
        label = next((t for t, h in blocks if not h), '')
        blocks = [(t, h) for t, h in blocks if h]
        icons = ['1044_gesellschaftsrecht.svg', '1048_familienrecht.svg', '1050_notariat.svg']
        cards = ''.join(f'<article class="nb"><img src="{pg.b}img/{icons[i % 3]}" alt="" width="48" height="48"><h3 class="h3">{e(t)}</h3><div class="rich">{h}</div></article>' for i, (t, h) in enumerate(blocks))
        s += f'''<main id="main">
<section class="sec"><div class="wrap">
  {title_block(title, lead)}
  <div class="n-intro"><div class="rich">{intro}</div>{f'<p class="n-close">{e(closing)}</p>' if closing else ''}<p><a class="btn" href="{pg.href('contact')}">{e(X[l]['contact'])}</a></p></div>
  {f'<h2 class="h2 sub-h">{e(label)}</h2>' if label else ''}
  <div class="nbs">{cards}</div>
</div></section>
'''
    else:
        secs = ''.join(f'<section class="db"><h2 class="h3">{e(t)}</h2><div class="rich">{h}</div></section>' for t, h in blocks)
        s += f'''<main id="main">
<section class="sec"><div class="wrap">
  {title_block(title, lead)}
  <div class="doc">{f'<div class="rich">{intro}</div>' if intro else ''}{secs}{f'<p>{e(closing)}</p>' if closing else ''}</div>
</div></section>
'''
    return s + '</main>\n' + footer(pg)


def page_notary(l):
    return page_generic(l, 'notary', 'notary', HEADIMG['notary'])


def page_members(l):
    pg = Page(l, 'members')
    d = D[l]
    heads, body = section_parts(d['members'])
    lna = re.search(r'<p><strong>(.*?)</strong>(.*?)</p>\s*<p>(<a.*?</a>)</p>', body, re.S)
    rest = re.findall(r'<p>([^<]+)</p>\s*<p>(<a [^>]*>[^<]*</a>)</p>', body)
    logos = {'advokaten': '1114_advokatenverein_500px.jpg', 'sav': '1115_sav_fsa_logo_500px.jpg', 'zav': '1116_zuercher_anwaltsverband_500px.jpg'}
    lna_href = re.search(r'href="([^"]+)"', lna.group(3)).group(1)
    cards = f'''<li class="assoc lna"><span class="as-logo"><img src="{pg.b}img/1033_lna_logo_500px.180x0-is.jpg" alt="" width="180" height="62" loading="lazy"></span>
  <h2 class="h3">{e(T(lna.group(1)))}</h2><p>{e(T(lna.group(2)))}</p><p><a href="{e(lna_href)}" rel="noopener">{e(T(lna.group(3)))}</a></p></li>'''
    for name, a in rest:
        href = re.search(r'href="([^"]+)"', a).group(1)
        logo = next((v for k, v in logos.items() if k in href), '')
        cards += f'<li class="assoc"><span class="as-logo"><img src="{pg.b}img/{logo}" alt="" width="480" height="120" loading="lazy"></span><h2 class="h3">{e(T(name))}</h2><p><a href="{e(href)}" rel="noopener">{e(T(a))}</a></p></li>'
    s = head(pg, f"{d['nav'][5]} · {UI[l]['name']}", ' '.join(heads))
    s += body_open('members') + top(pg) + banner(pg, HEADIMG['members'])
    s += f'<main id="main">\n<section class="sec"><div class="wrap">{title_block(d["nav"][5], " ".join(heads))}<ul class="assocs">{cards}</ul></div></section>\n</main>\n'
    return s + footer(pg)


# ------------------------------------------------------------------ team (original: one grid, every person opens a detail window)
def member_li(pg, m, i):
    l = pg.l
    rs = roles(m)
    tl = teaser_lines(m)
    return f'''<li class="member">
  <button class="m-pic" type="button" data-open="m{i}" aria-haspopup="dialog" aria-label="{e(X[l]['bio'])}: {e(m['name'])}"><img src="{pg.b}img/{team_img(m)}" alt="" width="800" height="660" loading="lazy"></button>
  <h2 class="m-name">{e(m['name'])}</h2>
  <p class="m-role">{e(', '.join(rs))}</p>
  {'<ul class="m-cv">' + ''.join(f'<li>{e(x)}</li>' for x in tl) + '</ul>' if tl else ''}
  <p class="m-acts"><button class="link" type="button" data-open="m{i}" aria-haspopup="dialog">{e(X[l]['bio'])}<span class="vh">: {e(m['name'])}</span></button>{f'<a class="link" href="mailto:{e(m["email"])}">{e(X[l]["mail_person"])}<span class="vh"> {e(m["name"])}</span></a>' if m['email'] else ''}</p>
</li>'''


def member_dialog(pg, m, i):
    l = pg.l
    mail = f'<p><a href="mailto:{e(m["email"])}">{e(m["email"])}</a></p>' if m['email'] else ''
    return f'''<dialog class="t-dialog" id="m{i}" aria-labelledby="m{i}-h">
  <div class="td-grid">
    <div class="td-side"><img src="{pg.b}img/{team_img(m)}" alt="{e(m['name'])}" width="800" height="660" loading="lazy">
      <h2 id="m{i}-h" class="h3">{e(m['name'])}</h2><p class="m-role">{e(', '.join(roles(m)))}</p>{mail}</div>
    <div class="rich">{body_html(m['bio'])}</div>
  </div>
  <form method="dialog"><button class="td-close" type="submit" aria-label="{e(UI[l]['close'])}">✕</button></form>
</dialog>
'''


def page_team(l):
    pg = Page(l, 'team')
    d = D[l]
    items = ''.join(member_li(pg, m, i) for i, m in enumerate(d['team']))
    dialogs = ''.join(member_dialog(pg, m, i) for i, m in enumerate(d['team']))
    s = head(pg, f"{d['nav'][2]} · {UI[l]['name']}", d['team_title'])
    s += body_open('team') + top(pg) + banner(pg, HEADIMG['team'])
    s += f'<main id="main">\n<section class="sec"><div class="wrap">{title_block(d["team_title"])}<ul class="members">{items}</ul></div></section>\n{dialogs}</main>\n'
    return s + footer(pg)


def page_pubs(l):
    pg = Page(l, 'pubs')
    d = D[l]
    idx = {m['name']: i for i, m in enumerate(d['team'])}
    blocks = ''
    for p in d['pubs']:
        items = ''.join(f'<li><span class="y">{e(y)}</span><span><b>{e(t)}</b><span>{e(src)}</span></span></li>' for y, t, src in p['items'])
        i = idx.get(p['name'])
        pic = f'<img src="{pg.b}img/{team_img(d["team"][i])}" alt="" width="800" height="660" loading="lazy">' if i is not None else ''
        role = f'<p class="m-role">{e(", ".join(roles(d["team"][i])[-1:]))}</p>' if i is not None else ''
        link = f'<p><a class="link" href="{pg.href("team")}#m{i}">{e(X[l]["bio"])}<span class="vh">: {e(p["name"])}</span></a></p>' if i is not None else ''
        blocks += f'<section class="pub" aria-labelledby="p{i}"><div class="pub-who">{pic}<h2 class="h3" id="p{i}">{e(p["name"])}</h2>{role}{link}</div><ol class="plist">{items}</ol></section>'
    s = head(pg, f"{d['nav'][3]} · {UI[l]['name']}", d['pubs_title'])
    s += body_open('pubs') + top(pg) + banner(pg, HEADIMG['pubs'])
    s += f'<main id="main">\n<section class="sec"><div class="wrap">{title_block(d["pubs_title"])}<div class="pubs">{blocks}</div></div></section>\n</main>\n'
    return s + footer(pg)


def page_contact(l):
    pg = Page(l, 'contact')
    d = D[l]
    heads, body = section_parts(d['contact'])
    intro = T(re.search(r'<p>(.*?)</p>', body, re.S).group(1))
    notes = re.findall(r'<p>\((.*?)\)</p>', body, re.S)
    note = f'({T(notes[0])})' if notes else ''
    s = head(pg, f"{d['nav'][4]} · {UI[l]['name']}", intro)
    s += body_open('contact') + top(pg) + banner(pg, HEADIMG['contact'])
    s += f'''<main id="main">
<section class="sec"><div class="wrap">
  {title_block(heads[0] if heads else d['nav'][4], intro)}
  <ul class="lines">
    <li><span>{e(X[l]['call'])}</span><a href="tel:{TEL}">{TEL_H}</a></li>
    <li><span>{e(X[l]['mail'])}</span><a href="mailto:{MAIL}">{MAIL}</a></li>
    <li><span>{e(X[l]['fax'])}</span><b>{FAX_H}</b></li>
  </ul>
  <p class="note">{e(note)}</p>
  <div class="contact-grid">
    {offices_block(pg, 'offs stack', True)}
    <div class="map"><iframe title="Google Maps – Zanetti Rechtsanwälte AG, Baar" src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d10840.119222836278!2d8.5708996!3d47.2159991!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0xa08f4c2cdbca22ee!2sZanetti+Rechtsanw%C3%A4lte+AG!5e0!3m2!1sde!2sch!4v1552574030713" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</div></section>
</main>
'''
    return s + footer(pg)

# ================================================================== zo_ux: ui-ux-pro-max skin ("Trust & Authority")
FONTS = 'https://fonts.googleapis.com/css2?family=EB+Garamond:wght@500;600&family=Lato:wght@400;700&display=swap'
UXT = {
 'de': dict(firm='Die Kanzlei', lead='Beratung und Prozessführung aus einer Hand – in Baar, Regensdorf und Immensee.',
            creds='Ausgezeichnet und gut vernetzt', memb='Mitglied in', cta='Schildern Sie uns Ihr Anliegen',
            cta_sub='Sie erreichen uns wie folgt:'),
 'en': dict(firm='The firm', lead='Advice and litigation from one team – in Baar, Regensdorf and Immensee.',
            creds='Recognised and well connected', memb='Member of', cta='Tell us about your matter',
            cta_sub='You can reach us as follows:'),
}


def home_hero(pg):
    l = pg.l
    return f'''<header class="hero">
  <img class="hero-img" src="{pg.b}img/{HEADIMG['home']}" alt="" width="2000" height="1111">
  <div class="wrap hero-in">
    <h1 id="h1" class="hero-h">{e(T(D[l]['home_title']))}</h1>
    <p class="hero-l">{e(UXT[l]['lead'])}</p>
    <p class="acts"><a class="btn gold" href="{pg.href('contact')}">{e(X[l]['contact'])}</a><a class="btn glass" href="{pg.href('services')}">{e(D[l]['services_title'])}</a></p>
  </div>
</header>
'''


def creds(pg):
    l = pg.l
    seals = ''.join(f'<li><img src="{pg.b}img/{f}" alt="{e(UI[l]["award"])} {y}, {UI[l]["award_by"]}" width="900" height="900" loading="lazy"><span>{y}</span></li>' for f, y in AWARDS)
    andw = 'und' if l == 'de' else 'and'
    yrs = ', '.join(AWARD_YEARS[:-1]) + f' {andw} ' + AWARD_YEARS[-1]
    logos = [('1115_sav_fsa_logo_500px.jpg', 'SAV FSA'), ('1116_zuercher_anwaltsverband_500px.jpg', 'Zürcher Anwaltsverband'),
             ('1114_advokatenverein_500px.jpg', 'Advokatenverein des Kantons Zug'), ('1033_lna_logo_500px.180x0-is.jpg', 'Legal Netlink Alliance')]
    lg = ''.join(f'<li><img src="{pg.b}img/{f}" alt="{e(a)}" width="480" height="120" loading="lazy"></li>' for f, a in logos)
    return f'''<section class="creds" aria-labelledby="h-creds"><div class="wrap creds-in">
  <div class="creds-t"><h2 id="h-creds" class="creds-h">{e(UI[l]['award'])}</h2><p>{yrs}<br><span>{e(UI[l]['award_by'])}, Statista</span></p></div>
  <ul class="seals">{seals}</ul>
  <a class="memb" href="{pg.href('members')}"><span class="memb-h">{e(UXT[l]['memb'])}</span><ul class="memb-l">{lg}</ul></a>
</div></section>
'''


def home_intro(pg):
    l = pg.l
    cols = ''.join(f'<article class="col"><h3 class="h3">{e(t)}</h3>' + ''.join(f'<p>{e(p)}</p>' for p in ps) + '</article>' for t, ps in widgets(l))
    return f'''<section class="sec" aria-labelledby="h-firm"><div class="wrap">
  <h2 id="h-firm" class="h2">{e(UXT[l]['firm'])}</h2>
  <div class="cols">{cols}</div>
</div></section>
<section class="quote"><div class="wrap"><blockquote><p>{e(quote_text(l))}</p><footer>{e(UI[l]['quote_by'])}</footer></blockquote></div></section>
'''


def home_extra(pg):
    l = pg.l
    svc = services_list(l)
    groups = ''
    for g, gk in ((UI[l]['groups'][0], 'beratung'), (UI[l]['groups'][1], 'prozess')):
        cards = ''.join(f'<li><a class="card" href="{pg.href("services")}#{x["uid"]}"{" lang=de" if x["de_only"] else ""}><img src="{pg.b}img/{x["icon"]}" alt="" width="40" height="40"><b>{e(x["title"])}</b><span>{e(excerpt(x["html"], 110))}</span></a></li>' for x in svc if x['group'] == gk)
        groups += f'<h3 class="grp-h">{e(g)}</h3><ul class="cards">{cards}</ul>'
    return f'''<section class="sec tint" aria-labelledby="h-areas"><div class="wrap">
  <h2 id="h-areas" class="h2">{e(X[l]['areas'])}</h2>
  {groups}
</div></section>
<section class="cta" aria-labelledby="h-cta"><div class="wrap cta-in">
  <div><h2 id="h-cta" class="h2">{e(UXT[l]['cta'])}</h2><p>{e(UXT[l]['cta_sub'])} <a href="tel:{TEL}">{TEL_H}</a>, <a href="mailto:{MAIL}">{MAIL}</a></p></div>
  <p class="acts"><a class="btn gold" href="{pg.href('contact')}">{e(X[l]['contact'])}</a><a class="btn glass" href="{pg.href('team')}">{e(X[l]['team_all'])}</a></p>
</div></section>
'''


def page_home(l):
    pg = Page(l, 'home')
    s = head(pg, f"{UI[l]['name']} – Zug · Zürich · Schwyz", T(D[l]['home_title']))
    s += body_open('home') + top(pg) + home_hero(pg)
    s += '<main id="main">\n' + creds(pg) + home_intro(pg) + home_extra(pg) + '</main>\n'
    return s + footer(pg)


def banner(pg, img, alt=''):
    return f'<div class="banner"><img src="{pg.b}img/{img}" alt="{e(alt)}" width="2000" height="833"></div>\n'


# ================================================================== zo_run: write every page of one version
def write(rel, s):
    p = os.path.join(OUT, rel, 'index.html')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)


css = open(os.path.join(ROOT, '_src/' + os.environ['ZL_CSS']), encoding='utf-8').read()
js = open(os.path.join(OUT, 'assets/site.js'), encoding='utf-8').read()
VER = __import__('hashlib').md5((css + js + open(__file__, encoding='utf-8').read()).encode()).hexdigest()[:8]
open(os.path.join(OUT, 'assets/site.css'), 'w', encoding='utf-8', newline='\n').write(css)
for l in ('de', 'en'):
    write(SLUG[l]['home'], page_home(l))
    write(SLUG[l]['services'], page_services(l))
    write(SLUG[l]['notary'], page_notary(l))
    write(SLUG[l]['team'], page_team(l))
    write(SLUG[l]['pubs'], page_pubs(l))
    write(SLUG[l]['contact'], page_contact(l))
    write(SLUG[l]['members'], page_members(l))
    write(SLUG[l]['imprint'], page_generic(l, 'imprint', 'imprint'))
    write(SLUG[l]['privacy'], page_generic(l, 'privacy', 'privacy'))
print('built', OUT)
