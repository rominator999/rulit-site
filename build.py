#!/usr/bin/env python3
"""Builds index.html (English) and ru/index.html (Russian) from one template, so both pages always match.
Run: python3 build.py   (no dependencies)."""
import datetime
from pathlib import Path

# Year in the footer. assets/lang.js puts the current year there; this one is only for browsers without JavaScript.
YEAR = datetime.date.today().year

ICONS = {
    "bell": '<path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "fuel": '<path d="M4 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16"/><path d="M3 21h13"/><path d="M15 9h2a2 2 0 0 1 2 2v6a1.5 1.5 0 0 0 3 0V8l-3-3"/><path d="M7 8h5"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "widget": '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
    "wrench": '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
}

T = {
    "en": {
        "lang": "en", "dir": "", "other": "ru/", "home": "./",
        "title": "Rulit — car maintenance and fuel log",
        "desc": "Rulit keeps your car's service on time: reminders by mileage and date, fuel log and consumption, odometer scan, voice input and a shared family garage.",
        "badge": "Beta · Android",
        "h1": "Your car's service, <em>on time.</em>",
        "lead": "Rulit reminds you when oil, filters, tires and everything else are due — by mileage or by date — and keeps a clear log of fuel, costs and repairs for every car in the family.",
        "cta": "Join the beta", "cta2": "How it works",
        "note": "Free. No ads. Coming to Google Play soon.",
        "f_h": "Everything about your cars in one place",
        "f_sub": "Made for real life: enter a fill-up in seconds, see what needs attention at a glance.",
        "features": [
            ("bell", "Service reminders", "By kilometres or by time — whichever comes first. Red, yellow, green: you see at once what's overdue, and can postpone a reminder by days or kilometres."),
            ("fuel", "Fuel log", "Every fill-up with price, litres and mileage. Spending and consumption by week, month or year, with charts."),
            ("camera", "Scan instead of typing", "Point the camera at the dashboard or the pump display — Rulit reads the numbers. A photo from the gallery works too."),
            ("mic", "Voice input", "Say the whole fill-up in one phrase, also from a smartwatch notification."),
            ("users", "Family garage", "Several phones, one garage: everyone adds fill-ups and repairs, everyone sees the same data."),
            ("widget", "Widgets", "Quick fuel and mileage entry, garage status and next service right on the home screen."),
            ("wrench", "Repairs and receipts", "Maintenance and repair records with parts, prices and photos of receipts. PDF report for a car in one tap."),
            ("chart", "Clear numbers", "How much the car really costs, how consumption changes, when the next service is due."),
            ("shield", "Your data stays yours", "Works without an account and offline. Backups are kept on your phone; settings and photos included."),
        ],
        "say_q": "Tank, mileage 254 328, 6.8",
        "say_p": "That's a whole fill-up: the car, the odometer and the amount. The price per litre is taken from the last fill-up.",
        "p_h": "Simple rules",
        "facts": [("Free", "Rulit is free during the beta."), ("No ads", "Never in the middle of your data."),
                  ("No sign-up", "Open the app and start — no e-mail, no password."), ("5 languages", "English, Russian, French, Spanish and Arabic.")],
        "c_h": "Want to try Rulit?",
        "c_p": "Write to us — we'll add you to the beta. Questions and ideas are welcome too.",
        "c_btn": "support@rulit.app",
        "mailto": "mailto:support@rulit.app?subject=Rulit%20beta",
        "lang_en": 'aria-current="page"', "lang_ru": "",
        "priv_link": "Privacy policy", "priv_href": "privacy/", "terms_link": "Terms of use",
    },
    "ru": {
        "lang": "ru", "dir": "../", "other": "../", "home": "./",
        "title": "Rulit — обслуживание машины и учёт топлива",
        "desc": "Rulit следит, чтобы обслуживание машины было вовремя: напоминания по пробегу и времени, журнал топлива и расход, сканирование пробега, голосовой ввод и общий семейный гараж.",
        "badge": "Бета · Android",
        "h1": "Обслуживание машины — <em>вовремя.</em>",
        "lead": "Rulit напомнит, когда менять масло, фильтры, шины и всё остальное — по пробегу или по времени — и аккуратно ведёт учёт топлива, расходов и ремонтов для всех машин семьи.",
        "cta": "Попасть в бету", "cta2": "Что умеет",
        "note": "Бесплатно. Без рекламы. Скоро в Google Play.",
        "f_h": "Всё о ваших машинах в одном месте",
        "f_sub": "Сделано для обычной жизни: заправку записать за секунды, что требует внимания — видно сразу.",
        "features": [
            ("bell", "Напоминания об обслуживании", "По километрам или по времени — что наступит раньше. Красный, жёлтый, зелёный: сразу видно, что просрочено. Напоминание можно отложить на дни или километры."),
            ("fuel", "Журнал топлива", "Каждая заправка с ценой, литрами и пробегом. Траты и расход по неделям, месяцам и годам, с графиками."),
            ("camera", "Сканировать, а не набирать", "Наведите камеру на приборную панель или табло колонки — Rulit прочитает цифры. Подойдёт и фото из галереи."),
            ("mic", "Голосовой ввод", "Скажите всю заправку одной фразой — даже с умных часов, через уведомление."),
            ("users", "Семейный гараж", "Несколько телефонов — один гараж: каждый добавляет заправки и ремонты, у всех одни и те же данные."),
            ("widget", "Виджеты", "Быстрая заправка и пробег, состояние гаража и следующее ТО прямо на рабочем столе."),
            ("wrench", "Ремонты и чеки", "Записи обслуживания и ремонтов с деталями, ценами и фото чеков. PDF-отчёт по машине в одно нажатие."),
            ("chart", "Понятные цифры", "Сколько на самом деле стоит машина, как меняется расход, когда следующее ТО."),
            ("shield", "Ваши данные — ваши", "Работает без регистрации и без интернета. Резервные копии хранятся на телефоне — вместе с настройками и фото."),
        ],
        "say_q": "Танк, пробег 254 328, залил на 6.8",
        "say_p": "Это вся заправка: машина, пробег и сумма. Цена за литр берётся с прошлой заправки.",
        "p_h": "Простые правила",
        "facts": [("Бесплатно", "Во время беты Rulit бесплатный."), ("Без рекламы", "Никогда — посреди ваших данных."),
                  ("Без регистрации", "Открыли и пользуетесь — без почты и пароля."), ("5 языков", "Русский, английский, французский, испанский и арабский.")],
        "c_h": "Хотите попробовать Rulit?",
        "c_p": "Напишите нам — добавим вас в бету. Вопросы и идеи тоже приветствуются.",
        "c_btn": "support@rulit.app",
        "mailto": "mailto:support@rulit.app?subject=Rulit%20%D0%B1%D0%B5%D1%82%D0%B0",
        "lang_en": "", "lang_ru": 'aria-current="page"',
        "priv_link": "Политика конфиденциальности", "priv_href": "privacy/", "terms_link": "Условия использования",
    },
}


import site_fr, site_es, site_ar  # noqa: E402
from delete_page import D
from privacy import P  # noqa: E402
from terms import TERMS  # noqa: E402

# Languages of the website (not of the app). Order = order in the language switch.
LANGS = [("en", "EN"), ("ru", "RU"), ("fr", "FR"), ("es", "ES"), ("ar", "AR")]
RTL = {"ar"}
HOME = {"en": T["en"], "ru": T["ru"], "fr": site_fr.HOME, "es": site_es.HOME, "ar": site_ar.HOME}
DOCS = {
    "privacy": {"en": P["en"], "ru": P["ru"], "fr": site_fr.PRIVACY, "es": site_es.PRIVACY, "ar": site_ar.PRIVACY},
    "terms": {"en": TERMS["en"], "ru": TERMS["ru"], "fr": site_fr.TERMS, "es": site_es.TERMS, "ar": site_ar.TERMS},
    "delete": D,
}


def prefix(lang: str) -> str:
    return "" if lang == "en" else lang + "/"


def icon(name: str) -> str:
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def head_html(lang: str, title: str, slug: str, d: str, desc: str = "") -> str:
    tail = f"{slug}/" if slug else ""
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="https://rulit.app/{prefix(l)}{tail}">' for l, _ in LANGS)
    url = f"https://rulit.app/{prefix(lang)}{tail}"
    meta = ""
    if desc:
        meta = (f'  <meta name="description" content="{desc}">\n  <meta property="og:title" content="{title}">\n'
                f'  <meta property="og:description" content="{desc}">\n  <meta property="og:url" content="{url}">\n'
                f'  <meta property="og:type" content="website">\n')
    rtl = ' dir="rtl"' if lang in RTL else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}"{rtl}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
{meta}  <meta name="theme-color" content="#0F3D2E">
  <link rel="icon" href="{d}favicon.svg" type="image/svg+xml">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="x-default" href="https://rulit.app/{tail}">
{alts}
  <link rel="stylesheet" href="{d}assets/style.css">
</head>"""


def top(lang: str, slug: str, d: str) -> str:
    tail = f"{slug}/" if slug else ""
    links = "\n".join(
        f'        <a href="/{prefix(l)}{tail}" hreflang="{l}" lang="{l}" data-lang="{l}"'
        f'{" aria-current=" + chr(34) + "page" + chr(34) if l == lang else ""}>{label}</a>'
        for l, label in LANGS)
    return f"""<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="/{prefix(lang)}" dir="ltr"><img src="{d}assets/icon.svg" alt="">Rulit</a>
      <nav class="lang" aria-label="Language">
{links}
      </nav>
    </div>
  </header>
"""


def bottom(t: dict, lang: str, d: str) -> str:
    p = "/" + prefix(lang)
    return f"""  <footer>
    <div class="wrap">
      <span dir="ltr">© <span data-year>{YEAR}</span> Rulit</span>
      <span class="links"><a href="{p}privacy/">{t['priv_link']}</a> · <a href="{p}terms/">{t['terms_link']}</a> · <a href="mailto:support@rulit.app" dir="ltr">support@rulit.app</a></span>
    </div>
  </footer>
  <script src="{d}assets/lang.js" defer></script>
</body>
</html>
"""


def page(lang: str) -> str:
    t = HOME[lang]
    d = "" if lang == "en" else "../"
    cards = "\n".join(
        f'        <article class="card"><div class="ico">{icon(i)}</div><h3>{h}</h3><p>{p}</p></article>'
        for i, h, p in t["features"]
    )
    facts = "\n".join(f'        <div class="fact"><b>{b}</b><span>{s}</span></div>' for b, s in t["facts"])
    return head_html(lang, t["title"], "", d, t["desc"]) + "\n" + top(lang, "", d) + f"""
  <main>
    <section class="hero">
      <div class="wrap">
        <div>
          <span class="badge">{t['badge']}</span>
          <h1>{t['h1']}</h1>
          <p class="lead">{t['lead']}</p>
          <div class="actions">
            <a class="btn primary" href="{t['mailto']}">{t['cta']}</a>
            <a class="btn ghost" href="#features">{t['cta2']}</a>
          </div>
          <p class="note">{t['note']}</p>
        </div>
        <div class="hero-art"><img src="{d}assets/icon.svg" alt="Rulit"></div>
      </div>
    </section>

    <section id="features">
      <div class="wrap">
        <h2>{t['f_h']}</h2>
        <p class="sub">{t['f_sub']}</p>
        <div class="grid">
{cards}
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap">
        <div class="say">
          <div class="mic">{icon('mic')}</div>
          <div><q>{t['say_q']}</q><p>{t['say_p']}</p></div>
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap">
        <h2>{t['p_h']}</h2>
        <div class="facts" style="margin-top:24px">
{facts}
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap">
        <div class="contact">
          <div><h2>{t['c_h']}</h2><p>{t['c_p']}</p></div>
          <a class="btn" href="{t['mailto']}" dir="ltr">{t['c_btn']}</a>
        </div>
      </div>
    </section>
  </main>

""" + bottom(t, lang, d)


def block(x) -> str:
    if isinstance(x, list):
        return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    return f"<p>{x}</p>"


def doc_page(slug: str, lang: str) -> str:
    p = DOCS[slug][lang]
    t = HOME[lang]
    d = "../" if lang == "en" else "../../"
    summary = "".join(f"<li>{s}</li>" for s in p["summary"])
    body = "\n".join(f"        <h2>{h}</h2>\n        " + "".join(block(x) for x in blocks) for h, blocks in p["sections"])
    note = f"<p class=\"tr-note\">{p['note']}</p>" if p.get("note") else ""
    return head_html(lang, p["title"], slug, d) + "\n" + top(lang, slug, d) + f"""
  <main>
    <section class="doc-head">
      <div class="wrap">
        <h1>{p['h1']}</h1>
        <p>{p['updated']}</p>{note}
      </div>
    </section>
    <section class="doc">
      <div class="wrap">
        <div class="summary"><b>{p['summary_h']}</b><ul>{summary}</ul></div>
{body}
        <p style="margin-top:40px"><a href="/{prefix(lang)}">{p['back']}</a></p>
      </div>
    </section>
  </main>

""" + bottom(t, lang, d)


def sitemap() -> str:
    """All pages in all languages, each with its language versions (the same as the hreflang links in the pages)."""
    urls = []
    for slug in ["", *DOCS]:
        tail = f"{slug}/" if slug else ""
        alts = "".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="https://rulit.app/{prefix(l)}{tail}"/>\n' for l, _ in LANGS)
        alts += f'    <xhtml:link rel="alternate" hreflang="x-default" href="https://rulit.app/{tail}"/>\n'
        urls += [f"  <url>\n    <loc>https://rulit.app/{prefix(l)}{tail}</loc>\n{alts}  </url>\n" for l, _ in LANGS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(urls) + "</urlset>\n")


if __name__ == "__main__":
    root = Path(__file__).parent
    for lang, _ in LANGS:
        base = root / prefix(lang)
        base.mkdir(exist_ok=True)
        (base / "index.html").write_text(page(lang), encoding="utf-8")
        for slug in DOCS:
            (base / slug).mkdir(exist_ok=True)
            (base / slug / "index.html").write_text(doc_page(slug, lang), encoding="utf-8")
    (root / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (root / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: https://rulit.app/sitemap.xml\n", encoding="utf-8")
    print("built", ", ".join(l for l, _ in LANGS), "× home, privacy, terms, delete")
