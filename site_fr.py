"""French texts of rulit.app: home page, privacy policy, terms of use. Keep in step with the English originals."""

HOME = {
    "lang": "fr",
    "title": "Rulit — entretien de la voiture et carnet de carburant",
    "desc": "Rulit garde l'entretien de votre voiture à l'heure : rappels au kilométrage et à la date, carnet de carburant et consommation, lecture du compteur, saisie vocale et garage familial partagé.",
    "badge": "Bêta · Android",
    "h1": "L'entretien de votre voiture, <em>à l'heure.</em>",
    "lead": "Rulit vous rappelle quand changer l'huile, les filtres, les pneus et tout le reste — au kilométrage ou à la date — et tient un carnet clair du carburant, des dépenses et des réparations pour toutes les voitures de la famille.",
    "cta": "Rejoindre la bêta", "cta2": "Fonctionnalités",
    "note": "Gratuit. Sans publicité. Bientôt sur Google Play.",
    "f_h": "Tout sur vos voitures, au même endroit",
    "f_sub": "Pensé pour la vraie vie : un plein noté en quelques secondes, ce qui demande votre attention visible d'un coup d'œil.",
    "features": [
        ("bell", "Rappels d'entretien", "Au kilomètre ou au temps — ce qui arrive en premier. Rouge, jaune, vert : vous voyez tout de suite ce qui est en retard, et vous pouvez reporter un rappel de quelques jours ou kilomètres."),
        ("fuel", "Carnet de carburant", "Chaque plein avec le prix, les litres et le kilométrage. Dépenses et consommation par semaine, mois ou année, avec des graphiques."),
        ("camera", "Scanner au lieu de taper", "Visez le tableau de bord ou l'afficheur de la pompe avec l'appareil photo — Rulit lit les chiffres. Une photo de la galerie fonctionne aussi."),
        ("mic", "Saisie vocale", "Dictez tout le plein en une phrase, même depuis une notification sur votre montre."),
        ("users", "Garage familial", "Plusieurs téléphones, un seul garage : chacun ajoute pleins et réparations, tout le monde voit les mêmes données."),
        ("widget", "Widgets", "Saisie rapide du plein et du kilométrage, état du garage et prochain entretien directement sur l'écran d'accueil."),
        ("wrench", "Réparations et factures", "Entretiens et réparations avec pièces, prix et photos des factures. Rapport PDF d'une voiture en un geste."),
        ("chart", "Des chiffres clairs", "Combien coûte vraiment la voiture, comment évolue la consommation, quand vient le prochain entretien."),
        ("shield", "Vos données restent à vous", "Fonctionne sans compte et hors ligne. Les sauvegardes restent sur votre téléphone, réglages et photos compris."),
    ],
    "say_q": "Tank, mileage 254 328, 6.8",
    "say_p": "Voilà un plein entier : la voiture, le compteur et le montant. Le prix au litre est repris du plein précédent. La saisie vocale comprend pour l'instant l'anglais et le russe.",
    "p_h": "Des règles simples",
    "facts": [("Gratuit", "Rulit est gratuit pendant la bêta."), ("Sans publicité", "Jamais au milieu de vos données."),
              ("Sans inscription", "Ouvrez l'appli et c'est parti — ni e-mail, ni mot de passe."), ("5 langues", "Français, anglais, russe, espagnol et arabe.")],
    "c_h": "Envie d'essayer Rulit ?",
    "c_p": "Écrivez-nous — nous vous ajouterons à la bêta. Questions et idées bienvenues.",
    "c_btn": "support@rulit.app",
    "footer": "© 2026 Rulit",
    "mailto": "mailto:support@rulit.app?subject=Rulit%20beta",
    "priv_link": "Confidentialité", "terms_link": "Conditions d'utilisation",
}

NOTE = "Ceci est une traduction. En cas de divergence, la version anglaise fait foi."

PRIVACY = {
    "title": "Rulit — Politique de confidentialité",
    "h1": "Politique de confidentialité",
    "updated": "En vigueur depuis le 31 décembre 2026",
    "note": NOTE,
    "summary_h": "En bref",
    "summary": [
        "Vos voitures, pleins, réparations et photos sont stockés sur votre téléphone.",
        "Pas de compte, pas de nom, pas d'e-mail. Ni publicité, ni pistage publicitaire. Nous ne vendons jamais de données.",
        "Vos voitures et vos photos ne quittent le téléphone que pour les fonctions que vous utilisez : synchronisation et lecture par l'IA. En dehors de cela, seules de courtes données techniques sont envoyées ; elles sont décrites plus bas.",
    ],
    "sections": [
        ("Qui sommes-nous", [
            "Rulit est une application Android de suivi de l'entretien et du carburant. Cette politique couvre l'application Rulit et le site rulit.app. Contact : <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
        ]),
        ("Données stockées sur votre téléphone", [
            "Tout ce que vous saisissez — voitures, kilométrage, pleins, prix, entretiens et réparations, rappels, photos de factures, réglages — est conservé dans le stockage de l'application sur votre téléphone.",
            "Les sauvegardes sont enregistrées sous forme de fichiers sur votre téléphone (dossier Download/Rulit). C'est vous qui décidez où elles vont ensuite.",
            "Désinstaller l'application supprime ses données du téléphone ; les fichiers de sauvegarde restent jusqu'à ce que vous les supprimiez.",
        ]),
        ("Appareil photo et micro", [
            "L'appareil photo ne sert que lorsque vous scannez le compteur, l'afficheur d'une pompe, une facture ou un code QR. Les chiffres et les codes QR sont reconnus sur le téléphone.",
            "La saisie vocale utilise la reconnaissance vocale intégrée d'Android (fournie par Google ou le fabricant du téléphone). Rulit ne reçoit que le texte reconnu, jamais l'audio.",
        ]),
        ("Google ML Kit", [
            "Les chiffres, le texte et les codes QR sont reconnus sur le téléphone par Google ML Kit. Les images ne sont pas envoyées à Google pour cela. ML Kit transmet toutefois à Google des diagnostics techniques et des statistiques d'utilisation : modèle du téléphone, versions d'Android et de l'application, vitesse et erreurs de reconnaissance, identifiants de l'appareil ou de l'installation. Détails sur la <a href=\"https://developers.google.com/ml-kit/android-data-disclosure\">page de Google consacrée à ML Kit</a>.",
        ]),
        ("Lecture des photos et des phrases par l'IA", [
            "Quand la reconnaissance sur le téléphone ne suffit pas, ou quand vous choisissez une photo de la galerie ou scannez une facture, Rulit envoie cette seule photo (ou la phrase reconnue) au modèle Gemini de Google via Firebase AI Logic et reçoit les chiffres trouvés.",
            "Rulit ne conserve pas ces photos sur un serveur. Google les traite selon ses propres conditions. Rulit utilise actuellement l'offre gratuite de Google, dans laquelle Google peut utiliser le contenu envoyé pour améliorer ses services — n'envoyez donc pas de photos montrant ce que vous voulez garder privé.",
            "Chaque téléphone dispose d'une limite quotidienne de lectures par l'IA.",
        ]),
        ("Identifiant anonyme", [
            "La première fois que l'application a besoin des services de Google, elle obtient un identifiant anonyme aléatoire auprès de Firebase Authentication. Il n'est lié ni à votre nom, ni à votre e-mail, ni à votre numéro de téléphone, ni à votre compte Google.",
            "Firebase App Check vérifie que les requêtes proviennent bien de l'application Rulit authentique.",
        ]),
        ("Synchronisation familiale (facultative)", [
            "Si vous créez un garage familial ou en rejoignez un avec un code QR, les données du garage — voitures, enregistrements, rappels et photos de factures compressées — sont stockées dans Google Cloud Firestore afin que chaque téléphone du garage voie les mêmes données.",
            "Seuls les téléphones membres de ce garage peuvent les lire. Le téléphone principal du garage peut retirer des membres ; un conducteur peut quitter le garage à tout moment. Les données du téléphone restent lorsque la synchronisation s'arrête.",
        ]),
        ("Copies sur votre Google Drive (facultatif)", [
            "Si vous vous connectez avec Google, Rulit enregistre des copies de ses données — voitures, entrées, photos, paramètres — dans un dossier d'application masqué de votre propre Google Drive. L'application ne voit que ce dossier et ses copies, pas vos autres fichiers.",
            "Les copies vont directement de votre téléphone à votre Google Drive. Nous ne les recevons pas et ne pouvons pas les ouvrir. Votre nom, votre e-mail et votre mot de passe Google ne nous sont pas envoyés.",
            "Vous pouvez vous déconnecter ou supprimer ces copies à tout moment dans l'application : Menu → Sauvegarde. Vous pouvez aussi retirer l'accès de Rulit dans votre compte Google.",
            "Rulit utilise les informations reçues des API Google conformément aux <a href=\"https://developers.google.com/terms/api-services-user-data-policy\">règles de Google sur les données utilisateur</a>.",
        ]),
        ("Informations techniques pendant la bêta", [
            "Pendant la bêta de Rulit, chaque téléphone envoie un court relevé technique : modèle du téléphone, version d'Android, version de l'application, nombre de voitures, état de la synchronisation et dernière erreur. Il sert uniquement à aider les testeurs et à corriger les problèmes. Il ne contient aucune donnée sur les voitures.",
            "Il compte aussi combien de fois chaque modèle d'IA a répondu, à quelle vitesse, et si vous avez corrigé sa réponse : uniquement des compteurs, sans photos, textes ni nombres.",
            "Elle indique aussi si les copies Google Drive sont activées, la date de la dernière et la raison d'un échec éventuel — pas votre compte Google.",
        ]),
        ("Mises à jour et signalements", [
            "Les mises à jour viennent de Google Play. Seules les anciennes versions de test (0.6.11 et antérieures), installées hors de Google Play, cherchent une nouvelle version sur GitHub (github.com), qui voit votre adresse IP comme n'importe quel site.",
            "Les signalements de problème s'ouvrent dans votre application de messagerie. Vous voyez le texte et décidez de l'envoyer ou non à support@rulit.app. Nous n'utilisons votre e-mail que pour vous répondre.",
            "Les dernières phrases dictées (texte seul) ou une photo du scanner ne sont jointes que si vous envoyez un signalement depuis la fenêtre de la voix ou du scanner sans les retirer ; le lieu et l'heure sont effacés de la photo.",
        ]),
        ("Ce que nous ne faisons pas", [
            ["Pas de publicité ni d'identifiant publicitaire.",
             "Pas de statistiques de notre part sur ce que vous faites dans l'application, pas de pistage dans d'autres applications ou sites, pas d'accès à la localisation ni aux contacts.",
             "Nous ne vendons ni ne louons de données et ne les partageons avec personne d'autre que les services cités plus haut (Google Firebase et Gemini, Cloudflare, et GitHub pour les anciennes versions de test)."],
        ]),
        ("Le site rulit.app", [
            "Le site n'utilise ni cookies, ni statistiques, ni polices externes. Il est servi par Cloudflare, qui traite votre adresse IP pour afficher les pages et protéger le site. Si vous choisissez une langue, votre navigateur s'en souvient localement.",
        ]),
        ("Conservation et suppression", [
            "Les données du téléphone restent jusqu'à ce que vous les supprimiez ou désinstalliez l'application.",
            "Les données synchronisées d'un garage restent sur le serveur jusqu'à ce que vous nous demandiez de les supprimer. Les relevés techniques de la bêta sont supprimés à la fin de la bêta.",
            "Pour supprimer tout ce que nous détenons sur votre téléphone, écrivez à <a href=\"mailto:support@rulit.app?subject=Delete%20my%20data\">support@rulit.app</a> en indiquant l'identifiant du téléphone affiché dans les réglages de l'application ; pour un garage familial, la demande doit venir du propriétaire du téléphone principal. Nous les supprimerons sous 30 jours. Étape par étape : <a href=\"../delete/\">supprimer vos données</a>.",
        ]),
        ("Sécurité", [
            "Toutes les connexions sont chiffrées (HTTPS). L'accès aux données synchronisées est contrôlé sur le serveur par des règles de sécurité : seuls les téléphones d'un garage peuvent les lire.",
        ]),
        ("Enfants", [
            "Rulit s'adresse aux conducteurs et ne vise pas les enfants de moins de 13 ans. Nous ne collectons pas sciemment de données d'enfants.",
        ]),
        ("Modifications", [
            "Si cette politique change, nous mettrons à jour cette page et la date ci-dessus. Les changements importants seront aussi annoncés dans l'application.",
        ]),
    ],
    "back": "← Retour à Rulit",
}

TERMS = {
    "title": "Rulit — Conditions d'utilisation",
    "h1": "Conditions d'utilisation",
    "updated": "En vigueur depuis le 30 décembre 2026",
    "note": NOTE,
    "summary_h": "En bref",
    "summary": [
        "Rulit est gratuit pour vos propres voitures et celles de votre famille.",
        "Les rappels et les lectures par l'IA vous aident, mais c'est vous qui décidez : vérifiez les chiffres et le calendrier du constructeur.",
        "N'utilisez jamais l'application en conduisant — seulement à l'arrêt ou si un passager tient le téléphone.",
    ],
    "sections": [
        ("À propos de ces conditions", [
            "Ces conditions s'appliquent à l'application Android Rulit et au site rulit.app. En installant ou en utilisant Rulit, vous les acceptez. Si vous n'êtes pas d'accord, merci de ne pas utiliser l'application.",
            "Le traitement des données est décrit séparément dans la <a href=\"../privacy/\">politique de confidentialité</a>.",
        ]),
        ("Version bêta", [
            "Rulit est actuellement en bêta. Des fonctions peuvent changer, apparaître ou disparaître, et des erreurs sont possibles. Vos signalements à support@rulit.app nous aident beaucoup.",
        ]),
        ("Utilisation de l'application", [
            "Nous vous accordons un droit personnel, gratuit et non exclusif d'utiliser Rulit sur vos appareils pour vos voitures et celles de votre famille.",
            "Merci de ne pas :",
            ["copier, revendre ou publier l'application comme la vôtre, ni la décompiler sauf là où la loi le permet ;",
             "contourner les limites, App Check ou d'autres protections, ni utiliser des versions modifiées de l'application ;",
             "surcharger ou attaquer nos serveurs, ni utiliser l'IA de l'application pour autre chose que la lecture de données sur la voiture ;",
             "utiliser Rulit à des fins illégales."],
        ]),
        ("Sécurité sur la route", [
            "Ne saisissez pas de données, ne scannez pas et ne regardez pas l'application en conduisant. Utilisez la saisie vocale ou la montre uniquement lorsque c'est sûr et autorisé par le code de la route du lieu où vous êtes. Votre sécurité et celle des autres passent d'abord.",
        ]),
        ("Les rappels et les lectures par l'IA sont indicatifs", [
            "Les intervalles d'entretien dans Rulit sont des rappels fondés sur ce que vous saisissez. Suivez toujours le calendrier du constructeur et les conseils de votre mécanicien.",
            "Les chiffres lus par l'appareil photo, depuis la galerie ou par l'IA peuvent être faux. Vérifiez-les avant d'enregistrer.",
            "Nous ne sommes pas responsables d'un entretien oublié ou tardif, de pannes, d'amendes ou de frais résultant du fait de s'être fié aux rappels ou aux lectures.",
        ]),
        ("Vos données", [
            "Tout ce que vous saisissez vous appartient. Les sauvegardes relèvent de votre responsabilité : si le téléphone est perdu ou réinitialisé, nous ne pouvons pas restaurer les données qui n'ont été ni sauvegardées ni synchronisées.",
        ]),
        ("Garage familial", [
            "Le téléphone qui crée un garage en est le principal. Il décide qui le rejoint et peut retirer des téléphones. Ne montrez le code QR du garage qu'à des personnes de confiance : tous les membres voient toutes ses voitures et tous ses enregistrements.",
        ]),
        ("Usage raisonnable et limites", [
            "Certaines fonctions, comme la lecture par l'IA, ont des limites quotidiennes par téléphone afin que l'application reste gratuite. Nous pouvons modifier les limites et les fonctions, surtout pendant la bêta.",
        ]),
        ("Services tiers", [
            "Rulit utilise des services d'autres entreprises : Google Firebase et Gemini, la reconnaissance vocale d'Android, Google Play (mises à jour) et Cloudflare (site). Leurs propres conditions s'appliquent aussi lorsque vous utilisez ces fonctions.",
        ]),
        ("Fonctions payantes", [
            "Rulit est gratuit pour l'instant. Si des fonctions payantes apparaissent, leur prix et leur contenu seront affichés dans Google Play avant tout paiement. Les paiements et remboursements suivent les règles de Google Play.",
        ]),
        ("Fin d'utilisation", [
            "Vous pouvez cesser d'utiliser Rulit à tout moment en supprimant l'application. Nous pouvons couper la synchronisation et les fonctions d'IA d'un téléphone qui enfreint ces conditions ou nuit au service, et nous pouvons mettre fin à la bêta ou arrêter le service, avec un avis dans l'application lorsque c'est possible.",
        ]),
        ("Absence de garantie", [
            "Rulit est fourni « tel quel » et « selon disponibilité », sans garantie d'aucune sorte, dans la mesure permise par la loi. Nous faisons de notre mieux, mais nous ne pouvons pas promettre que l'application fonctionnera toujours sans erreur ni interruption.",
        ]),
        ("Limitation de responsabilité", [
            "Dans la mesure permise par la loi, nous ne sommes pas responsables des pertes indirectes ou consécutives, de la perte de données ou du manque à gagner liés à l'utilisation de Rulit. Rien dans ces conditions ne limite une responsabilité qui ne peut l'être par la loi, ni vos droits de consommateur dans votre pays.",
        ]),
        ("Droit applicable", [
            "Ces conditions sont régies par le droit du Sultanat d'Oman, sans préjudice des règles impératives de protection des consommateurs du pays où vous vivez.",
        ]),
        ("Modifications", [
            "Nous pouvons mettre à jour ces conditions. La nouvelle version sera publiée sur cette page avec une nouvelle date ; les changements importants seront aussi annoncés dans l'application. Si vous continuez à utiliser Rulit ensuite, les nouvelles conditions s'appliquent.",
        ]),
        ("Contact", [
            "Questions sur ces conditions : <a href=\"mailto:support@rulit.app\">support@rulit.app</a>.",
        ]),
    ],
    "back": "← Retour à Rulit",
}
