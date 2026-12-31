"""Privacy policy texts (English and Russian; other languages in site_<lang>.py). Built by build.py.
When the app starts collecting anything new, update every language (en, ru, site_fr/es/ar.py) and the date."""

P = {
    "en": {
        "title": "Rulit — Privacy policy",
        "h1": "Privacy policy",
        "updated": "Effective date: 31 December 2026",
        "summary_h": "In short",
        "summary": [
            "Your cars, fill-ups, repairs and photos are stored on your phone.",
            "No account needed, no name, no e-mail. No ads and no ad tracking. We never sell data.",
            "Your cars and photos leave the phone only for features you use: family sync and AI reading. Besides that, only short technical data is sent, described below.",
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
            ("Google ML Kit", [
                "Digits, text and QR codes are recognised on the phone by Google ML Kit. The pictures are not sent to Google for this. ML Kit itself sends Google technical diagnostics and usage statistics: phone model, Android and app version, speed and errors of recognition, and identifiers of the device or installation. Google describes this on its <a href=\"https://developers.google.com/ml-kit/android-data-disclosure\">ML Kit data page</a>.",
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
                "Only phones that are members of that garage can read it. The garage's main phone can remove members; a driver can leave the garage at any time. Data on the phone stays when sync is stopped.",
            ]),
            ("Copies on your Google Drive (optional)", [
                "If you sign in with Google, Rulit saves copies of its data — cars, records, photos, settings — to a hidden app folder on your own Google Drive. The app can see only this folder with its own copies, not your other files.",
                "The copies go straight from your phone to your Google Drive. We don't receive them and can't open them. Your Google name, e-mail and password are not sent to us.",
                "You can sign out or delete these copies at any time in the app: Menu → Backup. You can also remove Rulit's access in your Google Account.",
                "Rulit's use of information received from Google APIs follows the <a href=\"https://developers.google.com/terms/api-services-user-data-policy\">Google API Services User Data Policy</a>.",
            ]),
            ("Technical information during the beta", [
                "While Rulit is in beta, each phone sends a short technical record: phone model, Android version, app version, number of cars, sync status and the last sync error. We use it only to help testers and fix problems. It contains no car data.",
                "It also counts how often each AI model answered, how fast, and whether you corrected its answer: only counters, no pictures, texts or numbers.",
                "It also says whether Google Drive copies are on, when the last one was made and why it failed, if it did — not your Google account.",
            ]),
            ("Updates and problem reports", [
                "Updates come from Google Play. Only old test versions (0.6.11 and earlier), installed outside Google Play, check for a new version on GitHub (github.com), which sees your IP address as with any website.",
                "Problem reports open in your e-mail app. You see the text and decide whether to send it to support@rulit.app. We use your e-mail only to answer you.",
                "The last spoken phrases (text only) or a scanner picture are attached only when you send a report from the voice or scanner window and leave them in; place and time data are removed from the picture.",
            ]),
            ("What we don't do", [
                ["No advertising and no advertising IDs.",
                 "No analytics of our own about what you do in the app, no tracking across other apps or websites, no location access, no access to contacts.",
                 "We don't sell or rent data and don't share it with anyone except the services named above (Google Firebase and Gemini, Cloudflare, and GitHub for old test versions)."],
            ]),
            ("The rulit.app website", [
                "The website has no cookies, analytics or external fonts. It is served by Cloudflare, which processes your IP address to deliver pages and protect the site. If you pick a language, your browser remembers the choice locally.",
            ]),
            ("Keeping and deleting data", [
                "Data on your phone stays until you delete it or uninstall the app.",
                "Synced garage data stays on the server until you ask us to delete it. Beta technical records are deleted when the beta ends.",
                "To delete everything we hold about your phone, write to <a href=\"mailto:support@rulit.app?subject=Delete%20my%20data\">support@rulit.app</a> with the phone ID shown in the app's Settings; for a family garage, write as the owner of the main phone. We will delete it within 30 days. Step by step: <a href=\"../delete/\">delete your data</a>.",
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
        "updated": "Действует с 31 декабря 2026 года",
        "note": "Это перевод. При расхождениях действует английская версия.",
        "summary_h": "Коротко",
        "summary": [
            "Ваши машины, заправки, ремонты и фото хранятся на вашем телефоне.",
            "Аккаунт не нужен, имя и почту не спрашиваем. Без рекламы и рекламной слежки. Данные мы никому не продаём.",
            "Машины и фото покидают телефон только для функций, которыми вы пользуетесь: синхронизация и чтение ИИ. Кроме этого отправляются только короткие технические данные, они описаны ниже.",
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
            ("Google ML Kit", [
                "Цифры, текст и QR-коды распознаёт на телефоне модуль Google ML Kit. Сами снимки для этого в Google не отправляются. Но ML Kit передаёт Google техническую диагностику и статистику использования: модель телефона, версии Android и приложения, скорость и ошибки распознавания, идентификаторы устройства или установки. Подробности — на <a href=\"https://developers.google.com/ml-kit/android-data-disclosure\">странице Google о данных ML Kit</a>.",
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
                "Читать их могут только телефоны — участники этого гаража. Главный телефон может убрать участника, водитель может выйти из гаража в любой момент. Данные на телефоне при остановке синхронизации остаются.",
            ]),
            ("Копии на вашем Google Диске (по желанию)", [
                "Если вы вошли через Google, Rulit сохраняет копии своих данных — машины, записи, фото, настройки — в скрытую папку приложения на вашем Google Диске. Приложение видит только эту папку со своими копиями, а не другие ваши файлы.",
                "Копии идут с телефона прямо на ваш Google Диск. Мы их не получаем и открыть не можем. Имя, почта и пароль Google нам не отправляются.",
                "Выйти или удалить эти копии можно в любой момент в приложении: Меню → Резервная копия. Доступ Rulit можно отозвать и в настройках аккаунта Google.",
                "Rulit использует данные, полученные через API Google, по <a href=\"https://developers.google.com/terms/api-services-user-data-policy\">правилам Google для таких данных</a>.",
            ]),
            ("Техническая информация во время беты", [
                "Пока Rulit в бета-версии, каждый телефон отправляет короткую техническую запись: модель телефона, версию Android и приложения, число машин, состояние синхронизации и последнюю ошибку. Она нужна только чтобы помогать тестерам и исправлять ошибки. Данных о машинах в ней нет.",
                "Ещё телефон считает, как часто и как быстро отвечала каждая модель ИИ и исправили ли вы её ответ: только счётчики, без фото, текстов и чисел.",
                "В ней есть и то, включены ли копии на Google Диск, когда была последняя и почему не получилась, если не получилась, — но не ваш аккаунт Google.",
            ]),
            ("Обновления и сообщения о проблемах", [
                "Обновления приходят из Google Play. Только старые тестовые версии (0.6.11 и раньше), установленные не из Google Play, проверяют новую версию на GitHub (github.com), который, как любой сайт, видит ваш IP-адрес.",
                "Сообщение о проблеме открывается в вашем почтовом приложении. Вы видите текст и сами решаете, отправлять ли его на support@rulit.app. Вашу почту мы используем только для ответа.",
                "Последние фразы голосового ввода (только текст) или снимок сканера прикладываются, только если вы отправляете отчёт из окна голоса или сканера и не убрали их; данные о месте и времени из снимка удаляются.",
            ]),
            ("Чего мы не делаем", [
                ["Никакой рекламы и рекламных идентификаторов.",
                 "Мы не ведём собственной аналитики ваших действий в приложении, не отслеживаем вас в других приложениях и на сайтах, не запрашиваем местоположение и контакты.",
                 "Мы не продаём и не сдаём данные и не передаём их никому, кроме названных выше сервисов (Google Firebase и Gemini, Cloudflare, а для старых тестовых версий ещё GitHub)."],
            ]),
            ("Сайт rulit.app", [
                "На сайте нет cookie, аналитики и внешних шрифтов. Его обслуживает Cloudflare, который обрабатывает ваш IP-адрес, чтобы показывать страницы и защищать сайт. Если вы выбрали язык, браузер запоминает выбор у себя.",
            ]),
            ("Хранение и удаление данных", [
                "Данные на телефоне хранятся, пока вы их не удалите или не удалите приложение.",
                "Данные синхронизированного гаража хранятся на сервере, пока вы не попросите их удалить. Технические записи беты удаляются после её окончания.",
                "Чтобы удалить всё, что у нас есть о вашем телефоне, напишите на <a href=\"mailto:support@rulit.app?subject=%D0%A3%D0%B4%D0%B0%D0%BB%D0%B8%D1%82%D1%8C%20%D0%BC%D0%BE%D0%B8%20%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5\">support@rulit.app</a> и укажите идентификатор телефона из настроек приложения; данные семейного гаража удаляем по просьбе владельца главного телефона. Мы удалим данные в течение 30 дней. По шагам: <a href=\"../delete/\">удаление данных</a>.",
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
