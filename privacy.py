"""Privacy policy texts (English and Russian) and the page template. Built by build.py.
When the app starts collecting anything new, update both languages and the date."""

P = {
    "en": {
        "title": "Rulit — Privacy policy",
        "h1": "Privacy policy",
        "updated": "Effective date: 18 December 2026",
        "summary_h": "In short",
        "summary": [
            "Your cars, fill-ups, repairs and photos are stored on your phone.",
            "No account, no name, no e-mail. No ads, no analytics, no tracking. We never sell data.",
            "Data leaves your phone only for features you use: family sync, AI reading of photos, update checks.",
        ],
        "sections": [
            ("Who we are", [
                "Rulit is a car maintenance and fuel log app for Android. This policy covers the Rulit app and the rulit.app website. Contact: <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
            ]),
            ("Data stored on your phone", [
                "Everything you enter — cars, mileage, fill-ups, prices, maintenance and repair records, reminders, photos of receipts, settings — is kept in the app's storage on your phone.",
                "Backups are saved as files on your phone (the Download/Rulit folder). You decide where they go next.",
                "Uninstalling the app deletes its data from the phone; backup files stay until you delete them.",
            ]),
            ("Camera and microphone", [
                "The camera is used only when you scan the odometer, a pump display, a receipt or a QR code. Digits and QR codes are recognised on the phone.",
                "Voice input uses the speech recognition built into Android (provided by Google or your phone's maker). Rulit receives only the recognised text, never the audio.",
            ]),
            ("AI reading of photos and phrases", [
                "When on-phone recognition is not enough, or when you choose a photo from the gallery or scan a receipt, Rulit sends that one photo (or the recognised phrase) to Google's Gemini model through Firebase AI Logic and gets back the numbers it found.",
                "Rulit does not keep these photos on any server. Google processes them under its own terms. Rulit currently uses Google's free tier, under which Google may use submitted content to improve its services — please don't send photos showing things you want to keep private.",
                "Each phone has a daily limit of AI readings.",
            ]),
            ("Anonymous ID", [
                "The first time the app needs Google's services, it gets a random anonymous ID from Firebase Authentication. It is not linked to your name, e-mail, phone number or Google account.",
                "Firebase App Check confirms that requests come from the genuine Rulit app.",
            ]),
            ("Family sync (optional)", [
                "If you create a family garage or join one with a QR code, the garage's data — cars, records, reminders and compressed receipt photos — is stored in Google Cloud Firestore so that every phone in the garage sees the same data.",
                "Only phones that are members of that garage can read it. The garage's master phone can remove members; a driver can leave the garage at any time. Data on the phone stays when sync is stopped.",
            ]),
            ("Technical information during the beta", [
                "While Rulit is in beta, each phone sends a short technical record: phone model, Android version, app version, number of cars, sync status and the last sync error. We use it only to help testers and fix problems. It contains no car data.",
            ]),
            ("Updates and problem reports", [
                "To check for a new version, the app contacts GitHub (github.com), which sees your IP address as with any website.",
                "Problem reports open in your e-mail app. You see the text and decide whether to send it to support@rulit.app. We use your e-mail only to answer you.",
            ]),
            ("What we don't do", [
                ["No advertising and no advertising IDs.",
                 "No analytics or tracking SDKs, no location access, no access to contacts.",
                 "We don't sell or rent data and don't share it with anyone except the services named above (Google Firebase and Gemini, GitHub, Cloudflare)."],
            ]),
            ("The rulit.app website", [
                "The website has no cookies, analytics or external fonts. It is served by Cloudflare, which processes your IP address to deliver pages and protect the site. If you pick a language, your browser remembers the choice locally.",
            ]),
            ("Keeping and deleting data", [
                "Data on your phone stays until you delete it or uninstall the app.",
                "Synced garage data stays on the server until you ask us to delete it. Beta technical records are deleted when the beta ends.",
                "To delete everything we hold about your phone, write to <a href=\"mailto:support@rulit.app?subject=Delete%20my%20data\">support@rulit.app</a> with the phone ID shown in the app's Settings; for a family garage, write from the master phone's owner. We will delete it within 30 days.",
            ]),
            ("Security", [
                "All connections use encryption (HTTPS). Access to synced data is checked on the server by security rules: only phones of a garage can read it.",
            ]),
            ("Children", [
                "Rulit is meant for drivers and is not directed at children under 13. We don't knowingly collect data from children.",
            ]),
            ("Changes", [
                "If this policy changes, we will update this page and the date above. Important changes will also be announced in the app.",
            ]),
        ],
        "back": "← Back to Rulit",
    },
    "ru": {
        "title": "Rulit — Политика конфиденциальности",
        "h1": "Политика конфиденциальности",
        "updated": "Действует с 18 декабря 2026 года",
        "summary_h": "Коротко",
        "summary": [
            "Ваши машины, заправки, ремонты и фото хранятся на вашем телефоне.",
            "Без аккаунта, имени и почты. Без рекламы, аналитики и слежки. Данные мы никому не продаём.",
            "Данные покидают телефон только для функций, которыми вы пользуетесь: синхронизация, чтение фото ИИ, проверка обновлений.",
        ],
        "sections": [
            ("Кто мы", [
                "Rulit — приложение для Android для учёта обслуживания машины и топлива. Эта политика относится к приложению Rulit и сайту rulit.app. Связь: <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
            ]),
            ("Что хранится на телефоне", [
                "Всё, что вы вводите, — машины, пробег, заправки, цены, записи обслуживания и ремонтов, напоминания, фото чеков, настройки — хранится в памяти приложения на телефоне.",
                "Резервные копии сохраняются файлами на телефоне (папка Download/Rulit). Куда их отправить дальше, решаете вы.",
                "При удалении приложения его данные удаляются с телефона; файлы резервных копий остаются, пока вы их не удалите.",
            ]),
            ("Камера и микрофон", [
                "Камера включается только когда вы сканируете пробег, табло колонки, чек или QR-код. Цифры и QR-коды распознаются на телефоне.",
                "Голосовой ввод использует встроенное распознавание речи Android (от Google или производителя телефона). Rulit получает только распознанный текст, а не запись голоса.",
            ]),
            ("Чтение фото и фраз с помощью ИИ", [
                "Если распознавания на телефоне не хватило, или вы выбрали фото из галереи, или сканируете чек, Rulit отправляет это одно фото (или распознанную фразу) модели Google Gemini через Firebase AI Logic и получает обратно найденные числа.",
                "Rulit не хранит эти фото на сервере. Google обрабатывает их по своим условиям. Сейчас Rulit использует бесплатный тариф Google, при котором Google может использовать присланное для улучшения своих сервисов, — поэтому не отправляйте фото, на которых есть то, что вы хотите сохранить в тайне.",
                "У каждого телефона есть дневной лимит чтений ИИ.",
            ]),
            ("Анонимный идентификатор", [
                "Когда приложению впервые нужны сервисы Google, оно получает случайный анонимный идентификатор в Firebase Authentication. Он не связан с вашим именем, почтой, номером телефона или аккаунтом Google.",
                "Firebase App Check подтверждает, что запросы идут из настоящего приложения Rulit.",
            ]),
            ("Синхронизация (по желанию)", [
                "Если вы создали семейный гараж или подключились к нему по QR-коду, данные гаража — машины, записи, напоминания и сжатые фото чеков — хранятся в Google Cloud Firestore, чтобы на всех телефонах гаража были одни и те же данные.",
                "Читать их могут только телефоны — участники этого гаража. Телефон-мастер может убрать участника, водитель может выйти из гаража в любой момент. Данные на телефоне при остановке синхронизации остаются.",
            ]),
            ("Техническая информация во время беты", [
                "Пока Rulit в бета-версии, каждый телефон отправляет короткую техническую запись: модель телефона, версию Android и приложения, число машин, состояние синхронизации и последнюю ошибку. Она нужна только чтобы помогать тестерам и исправлять ошибки. Данных о машинах в ней нет.",
            ]),
            ("Обновления и сообщения о проблемах", [
                "Чтобы проверить новую версию, приложение обращается к GitHub (github.com), который, как любой сайт, видит ваш IP-адрес.",
                "Сообщение о проблеме открывается в вашем почтовом приложении. Вы видите текст и сами решаете, отправлять ли его на support@rulit.app. Вашу почту мы используем только для ответа.",
            ]),
            ("Чего мы не делаем", [
                ["Никакой рекламы и рекламных идентификаторов.",
                 "Никаких SDK аналитики и слежки, доступа к местоположению и контактам.",
                 "Мы не продаём и не сдаём данные и не передаём их никому, кроме названных выше сервисов (Google Firebase и Gemini, GitHub, Cloudflare)."],
            ]),
            ("Сайт rulit.app", [
                "На сайте нет cookie, аналитики и внешних шрифтов. Его обслуживает Cloudflare, который обрабатывает ваш IP-адрес, чтобы показывать страницы и защищать сайт. Если вы выбрали язык, браузер запоминает выбор у себя.",
            ]),
            ("Хранение и удаление данных", [
                "Данные на телефоне хранятся, пока вы их не удалите или не удалите приложение.",
                "Данные синхронизированного гаража хранятся на сервере, пока вы не попросите их удалить. Технические записи беты удаляются после её окончания.",
                "Чтобы удалить всё, что у нас есть о вашем телефоне, напишите на <a href=\"mailto:support@rulit.app?subject=%D0%A3%D0%B4%D0%B0%D0%BB%D0%B8%D1%82%D1%8C%20%D0%BC%D0%BE%D0%B8%20%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5\">support@rulit.app</a> и укажите идентификатор телефона из настроек приложения; данные семейного гаража удаляем по просьбе владельца телефона-мастера. Мы удалим данные в течение 30 дней.",
            ]),
            ("Безопасность", [
                "Все соединения шифруются (HTTPS). Доступ к синхронизированным данным проверяется на сервере правилами безопасности: читать их могут только телефоны гаража.",
            ]),
            ("Дети", [
                "Rulit создан для водителей и не предназначен для детей младше 13 лет. Мы сознательно не собираем данные детей.",
            ]),
            ("Изменения", [
                "Если политика изменится, мы обновим эту страницу и дату вверху. О важных изменениях сообщим и в приложении.",
            ]),
        ],
        "back": "← На главную Rulit",
    },
}


def _block(x):
    if isinstance(x, list):
        return "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    return f"<p>{x}</p>"


def privacy_page(p: dict, t: dict, slug: str = "privacy") -> str:
    ru = t["lang"] == "ru"
    d = "../../" if ru else "../"
    en_href = f"../../{slug}/" if ru else "./"
    ru_href = "./" if ru else f"../ru/{slug}/"
    url = "https://rulit.app/" + ("ru/" if ru else "") + f"{slug}/"
    summary = "".join(f"<li>{s}</li>" for s in p["summary"])
    body = "\n".join(
        f"        <h2>{h}</h2>\n        " + "".join(_block(x) for x in blocks)
        for h, blocks in p["sections"]
    )
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{p['title']}</title>
  <meta name="theme-color" content="#0F3D2E">
  <link rel="icon" href="{d}favicon.svg" type="image/svg+xml">
  <link rel="alternate" hreflang="en" href="https://rulit.app/{slug}/">
  <link rel="alternate" hreflang="ru" href="https://rulit.app/ru/{slug}/">
  <link rel="canonical" href="{url}">
  <link rel="stylesheet" href="{d}assets/style.css">
</head>
<body>
  <header class="top">
    <div class="wrap">
      <a class="brand" href="../"><img src="{d}assets/icon.svg" alt="">Rulit</a>
      <nav class="lang" aria-label="Language">
        <a href="{en_href}" hreflang="en" lang="en" {t['lang_en']} data-lang="en">EN</a>
        <a href="{ru_href}" hreflang="ru" lang="ru" {t['lang_ru']} data-lang="ru">RU</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="doc-head">
      <div class="wrap">
        <h1>{p['h1']}</h1>
        <p>{p['updated']}</p>
      </div>
    </section>
    <section class="doc">
      <div class="wrap">
        <div class="summary"><b>{p['summary_h']}</b><ul>{summary}</ul></div>
{body}
        <p style="margin-top:40px"><a href="../">{p['back']}</a></p>
      </div>
    </section>
  </main>

  <footer>
    <div class="wrap">
      <span>{t['footer']}</span>
      <span class="links"><a href="../privacy/">{t['priv_link']}</a> · <a href="../terms/">{t['terms_link']}</a> · <a href="mailto:support@rulit.app">support@rulit.app</a></span>
    </div>
  </footer>
  <script src="{d}assets/lang.js" defer></script>
</body>
</html>
"""
