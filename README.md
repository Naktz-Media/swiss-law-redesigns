# Swiss law redesigns

Design refreshes of two Swiss law websites. Each keeps the original page structure, page names and content.

| Site | Original | Preview |
|---|---|---|
| Fachanwälte SAV Arbeitsrecht | http://avocat-droit-du-travail.ch/ | `avocat-droit-du-travail/` |
| Zanetti Rechtsanwälte | http://www.zanettilaw.ch/ | `zanettilaw-modern/` |

Both are static HTML/CSS/JS, served by GitHub Pages from the repository root.

## Rebuilding

The pages are generated from the content in `_data/`. The shared stylesheet is `_src/law.css`; the Zanetti site uses `_src/zl6.css`, and the avocat site adds `_src/fa.css`. The build scripts are assembled from `_src/*_top.py` and `_src/*_rest.py`.

```
python build_fa.py   # avocat-droit-du-travail/{fr,de,it,en}/
ZL_VIDEO=1 python build_zl.py   # zanettilaw-modern/ (DE) and zanettilaw-modern/en/, with the hero films in zanettilaw-modern/video/
```

Picture credits for the open-licence images are listed in `avocat-droit-du-travail/assets/credits.json` and in the site footer.
