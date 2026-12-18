# rulit.app

Website of the Rulit app, served by a Cloudflare Worker with static assets (`wrangler.jsonc`; every push to `main` is published in about a minute, other branches get preview links).

- `build.py` makes `index.html` (English) and `ru/index.html` (Russian) from one template — edit texts there and run `python3 build.py`.
- `assets/` — styles, icon, language switch. No external fonts, analytics or cookies.
- Contact: support@rulit.app
