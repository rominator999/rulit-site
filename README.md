# rulit.app

Website of the Rulit app, served by Cloudflare Pages (every push to `main` is published in about a minute, other branches get preview links).

- `build.py` makes the home page, `privacy/` and `terms/` in English (root), Russian (`ru/`), French (`fr/`), Spanish (`es/`) and Arabic (`ar/`, right-to-left) from one template.
- Texts: English and Russian home page in `build.py`, privacy policy in `privacy.py`, terms in `terms.py`; French, Spanish and Arabic in `site_fr.py`, `site_es.py`, `site_ar.py`. Edit, then run `python3 build.py` and commit the generated HTML. When a policy changes, update every language and the date.
- `assets/` — styles, icon, language switch. No external fonts, analytics or cookies.
- Contact: support@rulit.app
