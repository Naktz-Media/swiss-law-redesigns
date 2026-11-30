
# ================================================================== zo_fd: frontend-design skin ("Columns")
FONTS = 'https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&display=swap'


def home_extra(pg):
    l = pg.l
    svc = services_list(l)
    groups = ''
    for g, gk in ((UI[l]['groups'][0], 'beratung'), (UI[l]['groups'][1], 'prozess')):
        items = ''.join(f'<li><a href="{pg.href("services")}#{x["uid"]}"{" lang=de" if x["de_only"] else ""}><img src="{pg.b}img/{x["icon"]}" alt="" width="36" height="36"><span>{e(x["title"])}</span></a></li>' for x in svc if x['group'] == gk)
        groups += f'<div class="grp"><h3 class="grp-h">{e(g)}</h3><ul class="areas">{items}</ul></div>'
    return f'''<section class="sec sky" aria-labelledby="h-areas"><div class="wrap">
  <h2 id="h-areas" class="h2">{e(X[l]['areas'])}</h2>
  <div class="groups">{groups}</div>
  <p class="acts"><a class="btn" href="{pg.href('services')}">{e(D[l]['services_title'])}</a><a class="btn line" href="{pg.href('team')}">{e(X[l]['team_all'])}</a></p>
</div></section>
'''
