"""«Delete your data» page (rulit.app/delete/) in 5 languages — the Delete data URL in Google Play Data safety. Built by build.py.
Google asks for: the app name, clear steps, what is deleted and kept, how long it takes. Keep in step with the privacy policy."""
from urllib.parse import quote


def mail(subject: str, body: str) -> str:
    return f'<a href="mailto:support@rulit.app?subject={quote(subject)}&amp;body={quote(body)}">support@rulit.app</a>'


D = {
    "en": {
        "title": "Rulit — Delete your data", "h1": "Delete your data", "updated": "For users of the Rulit app",
        "summary_h": "How to ask for deletion",
        "summary": [
            "In Rulit open Menu → Settings. At the bottom, under «About», press and hold the Phone ID and copy it.",
            f"Send it to {mail('Delete my Rulit data', 'Please delete my data. My Phone ID: ')} and write that you want your data deleted.",
            "We delete the data within 30 days and answer you by e-mail.",
        ],
        "sections": [
            ("What we delete", [[
                "the anonymous ID of your phone;",
                "the technical record of the beta: phone model, versions, sync status and last error;",
                "if you ask for a family garage: its cars, records, reminders and receipt photos on our server.",
            ], "To protect the other members, a garage is deleted only at the request of the owner of its main (master) phone. If you joined someone else's garage, you can leave it yourself: Menu → Sync."]),
            ("What stays", [[
                "data on your phone and on the other phones of the garage. To remove it, uninstall Rulit;",
                "backup files in the Download/Rulit folder. Delete them yourself;",
                "what Google received for AI reading or as ML Kit diagnostics. Google keeps it under its own terms, and we can't delete it.",
            ]]),
            ("Don't have the app any more?", [
                "Write to us from any address and tell us your phone model and roughly when you last used Rulit. Without the Phone ID we may not be able to find your data.",
                "More about data: <a href=\"../privacy/\">privacy policy</a>.",
            ]),
        ],
        "back": "← Back to Rulit",
    },
    "ru": {
        "title": "Rulit — Удаление данных", "h1": "Удаление данных", "updated": "Для пользователей приложения Rulit",
        "summary_h": "Как попросить об удалении",
        "summary": [
            "В Rulit откройте Меню → Настройки. Внизу, в разделе «О приложении», нажмите и удерживайте «ID телефона», затем скопируйте его.",
            f"Отправьте его на {mail('Удалить мои данные Rulit', 'Прошу удалить мои данные. ID телефона: ')} и напишите, что хотите удалить данные.",
            "Мы удалим данные в течение 30 дней и ответим вам по почте.",
        ],
        "sections": [
            ("Что мы удаляем", [[
                "анонимный идентификатор вашего телефона;",
                "техническую запись беты: модель телефона, версии, состояние синхронизации и последнюю ошибку;",
                "если вы просите удалить семейный гараж — его машины, записи, напоминания и фото чеков на нашем сервере.",
            ], "Чтобы защитить остальных участников, гараж удаляем только по просьбе владельца главного телефона (мастера). Если вы подключились к чужому гаражу, выйти из него можно самостоятельно: Меню → Синхронизация."]),
            ("Что остаётся", [[
                "данные на вашем телефоне и на других телефонах гаража. Чтобы убрать их, удалите Rulit;",
                "файлы резервных копий в папке Download/Rulit. Их удаляете вы сами;",
                "то, что Google получил для чтения ИИ или как диагностику ML Kit. Google хранит это по своим условиям, удалить это мы не можем.",
            ]]),
            ("Приложения уже нет на телефоне?", [
                "Напишите нам с любого адреса: укажите модель телефона и примерно когда вы последний раз пользовались Rulit. Без ID телефона мы можем не найти ваши данные.",
                "Подробнее о данных — в <a href=\"../privacy/\">политике конфиденциальности</a>.",
            ]),
        ],
        "back": "← На главную Rulit",
    },
    "fr": {
        "title": "Rulit — Supprimer vos données", "h1": "Supprimer vos données", "updated": "Pour les utilisateurs de l'application Rulit",
        "summary_h": "Comment demander la suppression",
        "summary": [
            "Dans Rulit, ouvrez Menu → Paramètres. Tout en bas, appuyez longuement sur « ID du téléphone » et copiez-le.",
            f"Envoyez-le à {mail('Supprimer mes données Rulit', 'Merci de supprimer mes données. ID du téléphone : ')} en précisant que vous voulez supprimer vos données.",
            "Nous supprimons les données sous 30 jours et vous répondons par e-mail.",
        ],
        "sections": [
            ("Ce que nous supprimons", [[
                "l'identifiant anonyme de votre téléphone ;",
                "le relevé technique de la bêta : modèle du téléphone, versions, état de la synchronisation et dernière erreur ;",
                "si vous le demandez pour un garage familial : ses voitures, enregistrements, rappels et photos de factures sur notre serveur.",
            ], "Pour protéger les autres membres, un garage n'est supprimé qu'à la demande du propriétaire du téléphone maître. Si vous avez rejoint le garage de quelqu'un d'autre, vous pouvez le quitter vous-même depuis l'écran de synchronisation."]),
            ("Ce qui reste", [[
                "les données sur votre téléphone et sur les autres téléphones du garage. Pour les effacer, désinstallez Rulit ;",
                "les fichiers de sauvegarde du dossier Download/Rulit. C'est à vous de les supprimer ;",
                "ce que Google a reçu pour la lecture par l'IA ou comme diagnostics de ML Kit. Google le conserve selon ses propres conditions et nous ne pouvons pas le supprimer.",
            ]]),
            ("Vous n'avez plus l'application ?", [
                "Écrivez-nous depuis n'importe quelle adresse en indiquant le modèle du téléphone et la date approximative de votre dernière utilisation de Rulit. Sans l'ID du téléphone, nous ne pourrons peut-être pas retrouver vos données.",
                "En savoir plus : <a href=\"../privacy/\">politique de confidentialité</a>.",
            ]),
        ],
        "back": "← Retour à Rulit",
    },
    "es": {
        "title": "Rulit — Eliminar tus datos", "h1": "Eliminar tus datos", "updated": "Para usuarios de la app Rulit",
        "summary_h": "Cómo pedir la eliminación",
        "summary": [
            "En Rulit abre Menú → Ajustes. Abajo del todo, mantén pulsado «ID del teléfono» y cópialo.",
            f"Envíalo a {mail('Eliminar mis datos de Rulit', 'Por favor, eliminen mis datos. ID del teléfono: ')} e indica que quieres eliminar tus datos.",
            "Eliminamos los datos en un plazo de 30 días y te respondemos por correo.",
        ],
        "sections": [
            ("Qué eliminamos", [[
                "el identificador anónimo de tu teléfono;",
                "el registro técnico de la beta: modelo del teléfono, versiones, estado de la sincronización y último error;",
                "si lo pides para un garaje familiar: sus coches, registros, avisos y fotos de facturas en nuestro servidor.",
            ], "Para proteger a los demás miembros, un garaje solo se elimina a petición del propietario del teléfono maestro. Si te uniste al garaje de otra persona, puedes salir tú mismo desde la pantalla de sincronización."]),
            ("Qué permanece", [[
                "los datos de tu teléfono y de los demás teléfonos del garaje. Para borrarlos, desinstala Rulit;",
                "los archivos de copia de seguridad de la carpeta Download/Rulit. Debes borrarlos tú;",
                "lo que Google recibió para la lectura con IA o como diagnóstico de ML Kit. Google lo conserva según sus propias condiciones y nosotros no podemos borrarlo.",
            ]]),
            ("¿Ya no tienes la app?", [
                "Escríbenos desde cualquier dirección e indica el modelo del teléfono y cuándo usaste Rulit por última vez, aproximadamente. Sin el ID del teléfono quizá no podamos encontrar tus datos.",
                "Más información: <a href=\"../privacy/\">política de privacidad</a>.",
            ]),
        ],
        "back": "← Volver a Rulit",
    },
    "ar": {
        "title": "Rulit — حذف بياناتك", "h1": "حذف بياناتك", "updated": "لمستخدمي تطبيق Rulit",
        "summary_h": "كيف تطلب الحذف",
        "summary": [
            "في Rulit افتح القائمة ← الإعدادات. في أسفل الصفحة اضغط مطوّلًا على «معرّف الهاتف» ثم انسخه.",
            f"أرسله إلى {mail('حذف بياناتي في Rulit', 'أرجو حذف بياناتي. معرّف الهاتف: ')} واكتب أنك تريد حذف بياناتك.",
            "نحذف البيانات خلال 30 يومًا ونرد عليك بالبريد الإلكتروني.",
        ],
        "sections": [
            ("ما الذي نحذفه", [[
                "المعرّف المجهول لهاتفك؛",
                "السجل التقني للنسخة التجريبية: طراز الهاتف والإصدارات وحالة المزامنة وآخر خطأ؛",
                "إذا طلبت حذف مرآب عائلي: سياراته وسجلاته وتذكيراته وصور فواتيره على خادمنا.",
            ], "لحماية بقية الأعضاء، لا يُحذف المرآب إلا بطلب من مالك الهاتف الرئيسي. وإذا انضممت إلى مرآب شخص آخر، يمكنك مغادرته بنفسك من شاشة المزامنة."]),
            ("ما الذي يبقى", [[
                "البيانات على هاتفك وعلى الهواتف الأخرى في المرآب. لإزالتها احذف تطبيق Rulit؛",
                "ملفات النسخ الاحتياطية في مجلد Download/Rulit. عليك حذفها بنفسك؛",
                "ما تلقته Google للقراءة بالذكاء الاصطناعي أو كبيانات تشخيص من ML Kit. تحتفظ به Google وفق شروطها الخاصة ولا يمكننا حذفه.",
            ]]),
            ("لم يعد التطبيق على هاتفك؟", [
                "راسلنا من أي عنوان واذكر طراز الهاتف ومتى استخدمت Rulit آخر مرة تقريبًا. من دون معرّف الهاتف قد لا نتمكن من العثور على بياناتك.",
                "لمزيد من التفاصيل: <a href=\"../privacy/\">سياسة الخصوصية</a>.",
            ]),
        ],
        "back": "→ العودة إلى Rulit",
    },
}
