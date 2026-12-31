"""Spanish texts of rulit.app: home page, privacy policy, terms of use. Keep in step with the English originals."""

HOME = {
    "lang": "es",
    "title": "Rulit — mantenimiento del coche y registro de combustible",
    "desc": "Rulit mantiene al día el mantenimiento de tu coche: avisos por kilometraje y fecha, registro de combustible y consumo, lectura del cuentakilómetros, entrada por voz y un garaje familiar compartido.",
    "badge": "Beta · Android",
    "h1": "El mantenimiento de tu coche, <em>a tiempo.</em>",
    "lead": "Rulit te avisa cuándo toca cambiar el aceite, los filtros, los neumáticos y todo lo demás — por kilometraje o por fecha — y lleva un registro claro de combustible, gastos y reparaciones de todos los coches de la familia.",
    "cta": "Unirme a la beta", "cta2": "Qué hace",
    "note": "Gratis. Sin anuncios. Pronto en Google Play.",
    "f_h": "Todo sobre tus coches en un solo lugar",
    "f_sub": "Hecho para la vida real: anota un repostaje en segundos y ve de un vistazo lo que necesita atención.",
    "features": [
        ("bell", "Avisos de mantenimiento", "Por kilómetros o por tiempo, lo que llegue antes. Rojo, amarillo, verde: ves al instante lo que está vencido, y puedes posponer un aviso unos días o kilómetros."),
        ("fuel", "Registro de combustible", "Cada repostaje con precio, litros y kilometraje. Gasto y consumo por semana, mes o año, con gráficos."),
        ("camera", "Escanear en vez de escribir", "Apunta la cámara al cuadro de mandos o a la pantalla del surtidor: Rulit lee los números. También vale una foto de la galería."),
        ("mic", "Entrada por voz", "Di todo el repostaje en una frase, incluso desde una notificación en el reloj."),
        ("users", "Garaje familiar", "Varios teléfonos, un solo garaje: cada uno añade repostajes y reparaciones, y todos ven los mismos datos."),
        ("widget", "Widgets", "Repostaje y kilometraje rápidos, estado del garaje y próximo mantenimiento directamente en la pantalla de inicio."),
        ("wrench", "Reparaciones y facturas", "Mantenimientos y reparaciones con piezas, precios y fotos de las facturas. Informe PDF de un coche con un toque."),
        ("chart", "Números claros", "Cuánto cuesta de verdad el coche, cómo cambia el consumo, cuándo toca el próximo mantenimiento."),
        ("shield", "Tus datos son tuyos", "Funciona sin cuenta y sin conexión. Las copias de seguridad se guardan en tu teléfono, con ajustes y fotos incluidos."),
    ],
    "say_q": "Tank, mileage 254 328, 6.8",
    "say_p": "Eso es un repostaje completo: el coche, el cuentakilómetros y el importe. El precio por litro se toma del repostaje anterior. Por ahora, la entrada por voz entiende inglés y ruso.",
    "p_h": "Reglas sencillas",
    "facts": [("Gratis", "Rulit es gratis durante la beta."), ("Sin anuncios", "Nunca en medio de tus datos."),
              ("Sin registro", "Abre la app y empieza: sin correo ni contraseña."), ("5 idiomas", "Español, inglés, ruso, francés y árabe.")],
    "c_h": "¿Quieres probar Rulit?",
    "c_p": "Escríbenos y te añadiremos a la beta. Preguntas e ideas también son bienvenidas.",
    "c_btn": "support@rulit.app",
    "footer": "© 2026 Rulit",
    "mailto": "mailto:support@rulit.app?subject=Rulit%20beta",
    "priv_link": "Privacidad", "terms_link": "Condiciones de uso",
}

NOTE = "Esta es una traducción. En caso de discrepancia, prevalece la versión en inglés."

PRIVACY = {
    "title": "Rulit — Política de privacidad",
    "h1": "Política de privacidad",
    "updated": "Vigente desde el 31 de diciembre de 2026",
    "note": NOTE,
    "summary_h": "En resumen",
    "summary": [
        "Tus coches, repostajes, reparaciones y fotos se guardan en tu teléfono.",
        "Sin cuenta, sin nombre, sin correo. Sin anuncios ni rastreo publicitario. Nunca vendemos datos.",
        "Tus coches y fotos solo salen del teléfono para las funciones que usas: sincronización y lectura con IA. Aparte de eso, solo se envían breves datos técnicos, descritos más abajo.",
    ],
    "sections": [
        ("Quiénes somos", [
            "Rulit es una app para Android para llevar el mantenimiento del coche y el combustible. Esta política cubre la app Rulit y el sitio web rulit.app. Contacto: <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
        ]),
        ("Datos guardados en tu teléfono", [
            "Todo lo que introduces —coches, kilometraje, repostajes, precios, mantenimientos y reparaciones, avisos, fotos de facturas, ajustes— se guarda en el almacenamiento de la app en tu teléfono.",
            "Las copias de seguridad se guardan como archivos en tu teléfono (carpeta Download/Rulit). Tú decides adónde van después.",
            "Al desinstalar la app se borran sus datos del teléfono; los archivos de copia de seguridad permanecen hasta que los borres.",
        ]),
        ("Cámara y micrófono", [
            "La cámara solo se usa cuando escaneas el cuentakilómetros, la pantalla de un surtidor, una factura o un código QR. Los números y los códigos QR se reconocen en el teléfono.",
            "La entrada por voz usa el reconocimiento de voz integrado en Android (de Google o del fabricante del teléfono). Rulit solo recibe el texto reconocido, nunca el audio.",
        ]),
        ("Google ML Kit", [
            "Google ML Kit reconoce los números, el texto y los códigos QR en el teléfono. Las imágenes no se envían a Google para ello. No obstante, ML Kit transmite a Google diagnósticos técnicos y estadísticas de uso: modelo del teléfono, versiones de Android y de la app, velocidad y errores de reconocimiento, e identificadores del dispositivo o de la instalación. Más detalles en la <a href=\"https://developers.google.com/ml-kit/android-data-disclosure\">página de Google sobre los datos de ML Kit</a>.",
        ]),
        ("Lectura de fotos y frases con IA", [
            "Cuando el reconocimiento en el teléfono no basta, o cuando eliges una foto de la galería o escaneas una factura, Rulit envía esa única foto (o la frase reconocida) al modelo Gemini de Google a través de Firebase AI Logic y recibe los números encontrados.",
            "Rulit no guarda estas fotos en ningún servidor. Google las trata según sus propias condiciones. Rulit usa actualmente el nivel gratuito de Google, en el que Google puede usar el contenido enviado para mejorar sus servicios; por eso, no envíes fotos que muestren algo que quieras mantener en privado.",
            "Cada teléfono tiene un límite diario de lecturas con IA.",
        ]),
        ("Identificador anónimo", [
            "La primera vez que la app necesita los servicios de Google, obtiene un identificador anónimo aleatorio de Firebase Authentication. No está vinculado a tu nombre, correo, número de teléfono ni cuenta de Google.",
            "Firebase App Check confirma que las solicitudes vienen de la app Rulit original.",
        ]),
        ("Sincronización familiar (opcional)", [
            "Si creas un garaje familiar o te unes a uno con un código QR, los datos del garaje —coches, registros, avisos y fotos de facturas comprimidas— se guardan en Google Cloud Firestore para que todos los teléfonos del garaje vean los mismos datos.",
            "Solo los teléfonos miembros de ese garaje pueden leerlos. El teléfono principal del garaje puede quitar miembros; un conductor puede salir del garaje en cualquier momento. Los datos del teléfono se conservan al detener la sincronización.",
        ]),
        ("Copias en tu Google Drive (opcional)", [
            "Si inicias sesión con Google, Rulit guarda copias de sus datos — coches, registros, fotos, ajustes — en una carpeta de aplicación oculta de tu propio Google Drive. La app solo ve esa carpeta con sus copias, no tus otros archivos.",
            "Las copias van directamente de tu teléfono a tu Google Drive. No las recibimos ni podemos abrirlas. Tu nombre, correo y contraseña de Google no se nos envían.",
            "Puedes cerrar sesión o borrar estas copias en cualquier momento en la app: Menú → Copia de seguridad. También puedes retirar el acceso de Rulit en tu cuenta de Google.",
            "Rulit usa la información recibida de las API de Google según la <a href=\"https://developers.google.com/terms/api-services-user-data-policy\">política de datos de usuario de Google</a>.",
        ]),
        ("Información técnica durante la beta", [
            "Mientras Rulit está en beta, cada teléfono envía un breve registro técnico: modelo del teléfono, versión de Android, versión de la app, número de coches, estado de la sincronización y último error. Solo lo usamos para ayudar a los probadores y corregir problemas. No contiene datos de los coches.",
            "También cuenta cuántas veces respondió cada modelo de IA, con qué rapidez y si corregiste su respuesta: solo contadores, sin fotos, textos ni números.",
            "También indica si las copias en Google Drive están activadas, cuándo se hizo la última y por qué falló, si falló; no tu cuenta de Google.",
        ]),
        ("Actualizaciones e informes de problemas", [
            "Las actualizaciones llegan de Google Play. Solo las versiones de prueba antiguas (0.6.11 y anteriores), instaladas fuera de Google Play, buscan una versión nueva en GitHub (github.com), que ve tu dirección IP como cualquier sitio web.",
            "Los informes de problemas se abren en tu app de correo. Ves el texto y decides si lo envías a support@rulit.app. Solo usamos tu correo para responderte.",
            "Las últimas frases dictadas (solo texto) o una foto del escáner se adjuntan solo si envías un informe desde la ventana de voz o del escáner y no las quitas; de la foto se eliminan los datos de lugar y hora.",
        ]),
        ("Lo que no hacemos", [
            ["Sin publicidad ni identificadores publicitarios.",
             "Sin analíticas propias sobre lo que haces en la app, sin rastreo en otras apps o sitios web, sin acceso a la ubicación ni a los contactos.",
             "No vendemos ni alquilamos datos ni los compartimos con nadie, salvo los servicios mencionados arriba (Google Firebase y Gemini, Cloudflare y, para las versiones de prueba antiguas, GitHub)."],
        ]),
        ("El sitio web rulit.app", [
            "El sitio no usa cookies, analíticas ni fuentes externas. Lo sirve Cloudflare, que trata tu dirección IP para mostrar las páginas y proteger el sitio. Si eliges un idioma, tu navegador lo recuerda localmente.",
        ]),
        ("Conservación y borrado", [
            "Los datos del teléfono se conservan hasta que los borres o desinstales la app.",
            "Los datos sincronizados de un garaje permanecen en el servidor hasta que nos pidas borrarlos. Los registros técnicos de la beta se borran al terminar la beta.",
            "Para borrar todo lo que tenemos sobre tu teléfono, escribe a <a href=\"mailto:support@rulit.app?subject=Delete%20my%20data\">support@rulit.app</a> indicando el identificador del teléfono que aparece en los ajustes de la app; en un garaje familiar, la solicitud debe venir del propietario del teléfono principal. Los borraremos en un plazo de 30 días. Paso a paso: <a href=\"../delete/\">eliminar tus datos</a>.",
        ]),
        ("Seguridad", [
            "Todas las conexiones están cifradas (HTTPS). El acceso a los datos sincronizados se comprueba en el servidor mediante reglas de seguridad: solo los teléfonos de un garaje pueden leerlos.",
        ]),
        ("Menores", [
            "Rulit está pensado para conductores y no se dirige a menores de 13 años. No recopilamos a sabiendas datos de menores.",
        ]),
        ("Cambios", [
            "Si esta política cambia, actualizaremos esta página y la fecha de arriba. Los cambios importantes también se anunciarán en la app.",
        ]),
    ],
    "back": "← Volver a Rulit",
}

TERMS = {
    "title": "Rulit — Condiciones de uso",
    "h1": "Condiciones de uso",
    "updated": "Vigentes desde el 30 de diciembre de 2026",
    "note": NOTE,
    "summary_h": "En resumen",
    "summary": [
        "Rulit es gratis para tus propios coches y los de tu familia.",
        "Los avisos y las lecturas con IA te ayudan, pero decides tú: comprueba los números y el plan del fabricante.",
        "No uses nunca la app mientras conduces: solo con el coche parado o si un pasajero sostiene el teléfono.",
    ],
    "sections": [
        ("Sobre estas condiciones", [
            "Estas condiciones se aplican a la app Rulit para Android y al sitio web rulit.app. Al instalar o usar Rulit, las aceptas. Si no estás de acuerdo, por favor no uses la app.",
            "El tratamiento de los datos se describe por separado en la <a href=\"../privacy/\">política de privacidad</a>.",
        ]),
        ("Versión beta", [
            "Rulit está actualmente en beta. Las funciones pueden cambiar, aparecer o desaparecer, y puede haber errores. Tus informes a support@rulit.app nos ayudan mucho.",
        ]),
        ("Uso de la app", [
            "Te concedemos un derecho personal, gratuito y no exclusivo para usar Rulit en tus dispositivos con tus coches y los de tu familia.",
            "Por favor, no:",
            ["copies, revendas ni publiques la app como propia, ni la descompiles salvo donde la ley lo permita;",
             "eludas los límites, App Check u otras protecciones, ni uses versiones modificadas de la app;",
             "sobrecargues ni ataques nuestros servidores, ni uses la IA de la app para nada que no sea leer datos del coche;",
             "uses Rulit para fines ilegales."],
        ]),
        ("Seguridad en la carretera", [
            "No introduzcas datos, no escanees ni mires la app mientras conduces. Usa la entrada por voz o el reloj solo cuando sea seguro y lo permitan las normas de tráfico del lugar donde estés. Tu seguridad y la de los demás van primero.",
        ]),
        ("Los avisos y las lecturas con IA son orientativos", [
            "Los intervalos de mantenimiento en Rulit son avisos basados en lo que introduces. Sigue siempre el plan del fabricante y los consejos de tu mecánico.",
            "Los números leídos por la cámara, desde la galería o por la IA pueden ser erróneos. Compruébalos antes de guardar.",
            "No somos responsables de mantenimientos olvidados o tardíos, averías, multas ni gastos derivados de confiar en los avisos o en las lecturas.",
        ]),
        ("Tus datos", [
            "Todo lo que introduces te pertenece. Las copias de seguridad son responsabilidad tuya: si el teléfono se pierde o se restablece, no podemos recuperar los datos que no estaban respaldados ni sincronizados.",
        ]),
        ("Garaje familiar", [
            "El teléfono que crea un garaje es el principal. Decide quién se une y puede quitar teléfonos. Muestra el código QR del garaje solo a personas de confianza: todos los miembros ven todos sus coches y registros.",
        ]),
        ("Uso razonable y límites", [
            "Algunas funciones, como la lectura con IA, tienen límites diarios por teléfono para que la app pueda seguir siendo gratuita. Podemos cambiar los límites y las funciones, sobre todo durante la beta.",
        ]),
        ("Servicios de terceros", [
            "Rulit usa servicios de otras empresas: Google Firebase y Gemini, el reconocimiento de voz de Android, Google Play (actualizaciones) y Cloudflare (sitio web). Cuando usas esas funciones, también se aplican sus propias condiciones.",
        ]),
        ("Funciones de pago", [
            "Rulit es gratis por ahora. Si aparecen funciones de pago, su precio y lo que incluyen se mostrarán en Google Play antes de pagar. Los pagos y reembolsos siguen las reglas de Google Play.",
        ]),
        ("Fin del uso", [
            "Puedes dejar de usar Rulit en cualquier momento borrando la app. Podemos bloquear la sincronización y las funciones de IA de un teléfono que incumpla estas condiciones o perjudique el servicio, y podemos terminar la beta o dejar de ofrecer el servicio, avisando en la app cuando sea posible.",
        ]),
        ("Sin garantía", [
            "Rulit se ofrece «tal cual» y «según disponibilidad», sin garantías de ningún tipo, en la medida en que lo permita la ley. Hacemos todo lo posible, pero no podemos prometer que la app funcione siempre sin errores ni interrupciones.",
        ]),
        ("Limitación de responsabilidad", [
            "En la medida en que lo permita la ley, no somos responsables de pérdidas indirectas o consecuentes, pérdida de datos ni lucro cesante derivados del uso de Rulit. Nada en estas condiciones limita la responsabilidad que la ley no permite limitar ni tus derechos como consumidor en tu país.",
        ]),
        ("Ley aplicable", [
            "Estas condiciones se rigen por las leyes del Sultanato de Omán, sin perjuicio de las normas imperativas de protección del consumidor del país donde vives.",
        ]),
        ("Cambios", [
            "Podemos actualizar estas condiciones. La nueva versión se publicará en esta página con una nueva fecha; los cambios importantes también se anunciarán en la app. Si sigues usando Rulit después, se aplican las nuevas condiciones.",
        ]),
        ("Contacto", [
            "Preguntas sobre estas condiciones: <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
        ]),
    ],
    "back": "← Volver a Rulit",
}
