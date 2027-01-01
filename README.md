# rulit.app

Website of the Rulit app, served by Cloudflare Pages (every push to `main` is published in about a minute, other branches get preview links).

- `build.py` makes the home page, `privacy/`, `terms/` and `delete/` (data deletion, linked in Google Play Data safety) in English (root), Russian (`ru/`), French (`fr/`), Spanish (`es/`) and Arabic (`ar/`, right-to-left) from one template.
- Texts: English and Russian home page in `build.py`, privacy policy in `privacy.py`, terms in `terms.py`, data deletion in `delete_page.py` (all 5 languages); French, Spanish and Arabic in `site_fr.py`, `site_es.py`, `site_ar.py`. Edit, then run `python3 build.py` and commit the generated HTML. When a policy changes, update every language and the date.
- `sitemap.xml` and `robots.txt` are also written by `build.py`.
- The year in the footer updates by itself (`assets/lang.js`, `data-year`). The dates of the policies don't: they change only with the text.
- `assets/` — styles, icon, language switch. No external fonts, analytics or cookies.
- Contact: support@rulit.app
