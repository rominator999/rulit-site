#!/usr/bin/env python3
"""Builds index.html (English) and ru/index.html (Russian) from one template, so both pages always match.
Run: python3 build.py   (no dependencies)."""
from pathlib import Path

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
                  ("No sign-up", "Open the app and start — no e-mail, no password."), ("English and Russian", "More languages are coming.")],
        "c_h": "Want to try Rulit?",
        "c_p": "Write to us — we'll add you to the beta. Questions and ideas are welcome too.",
        "c_btn": "support@rulit.app",
        "footer": "© 2026 Rulit",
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
                  ("Без регистрации", "Открыли и пользуетесь — без почты и пароля."), ("Русский и английский", "Скоро будут и другие языки.")],
        "c_h": "Хотите попробовать Rulit?",
        "c_p": "Напишите нам — добавим вас в бету. Вопросы и идеи тоже приветствуются.",
        "c_btn": "support@rulit.app",
        "footer": "© 2026 Rulit",
        "mailto": "mailto:support@rulit.app?subject=Rulit%20%D0%B1%D0%B5%D1%82%D0%B0",
        "lang_en": "", "lang_ru": 'aria-current="page"',
        "priv_link": "Политика конфиденциальности", "priv_href": "privacy/", "terms_link": "Условия использования",
    },
}


def icon(name: str) -> str:
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def page(t: dict) -> str:
    d = t["dir"]
    en_href = d or "./"
    ru_href = "./" if t["lang"] == "ru" else "ru/"
    cards = "\n".join(
        f'        <article class="card"><div class="ico">{icon(i)}</div><h3>{h}</h3><p>{p}</p></article>'
        for i, h, p in t["features"]
    )
    facts = "\n".join(f'        <div class="fact"><b>{b}</b><span>{s}</span></div>' for b, s in t["facts"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']}</title>
  <meta name="description" content="{t['desc']}">
  <meta name="theme-color" content="#0F3D2E">
  <link rel="icon" href="{d}favicon.svg" type="image/svg+xml">
  <link rel="alternate" hreflang="en" href="https://rulit.app/">
  <link rel="alternate" hreflang="ru" href="https://rulit.app/ru/">
  <meta property="og:title" content="{t['title']}">
  <meta property="og:description" content="{t['desc']}">
  <meta property="og:url" content="https://rulit.app/{'ru/' if t['lang'] == 'ru' else ''}">
  <meta property="og:type" content="website">
  <link rel="stylesheet" href="{d}assets/style.css">
</head>
<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="./"><img src="{d}assets/icon.svg" alt="">Rulit</a>
      <nav class="lang" aria-label="Language">
        <a href="{en_href}" hreflang="en" lang="en" {t['lang_en']} data-lang="en">EN</a>
        <a href="{ru_href}" hreflang="ru" lang="ru" {t['lang_ru']} data-lang="ru">RU</a>
      </nav>
    </div>
  </header>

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
          <a class="btn" href="{t['mailto']}">{t['c_btn']}</a>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <div class="wrap">
      <span>{t['footer']}</span>
      <span class="links"><a href="{t['priv_href']}">{t['priv_link']}</a> · <a href="terms/">{t['terms_link']}</a> · <a href="mailto:support@rulit.app">support@rulit.app</a></span>
    </div>
  </footer>
  <script src="{d}assets/lang.js" defer></script>
</body>
</html>
"""


from privacy import privacy_page, P  # noqa: E402
from terms import TERMS  # noqa: E402


if __name__ == "__main__":
    root = Path(__file__).parent
    (root / "index.html").write_text(page(T["en"]), encoding="utf-8")
    (root / "ru").mkdir(exist_ok=True)
    (root / "ru" / "index.html").write_text(page(T["ru"]), encoding="utf-8")
    (root / "privacy").mkdir(exist_ok=True)
    (root / "privacy" / "index.html").write_text(privacy_page(P["en"], T["en"]), encoding="utf-8")
    (root / "ru" / "privacy").mkdir(exist_ok=True)
    (root / "ru" / "privacy" / "index.html").write_text(privacy_page(P["ru"], T["ru"]), encoding="utf-8")
    for lang, base in (("en", root), ("ru", root / "ru")):
        (base / "terms").mkdir(exist_ok=True)
        (base / "terms" / "index.html").write_text(privacy_page(TERMS[lang], T[lang], "terms"), encoding="utf-8")
    print("built home, privacy and terms pages (en + ru)")
