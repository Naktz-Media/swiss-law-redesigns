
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
