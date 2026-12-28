"""Languages for dataclinic.com. See _build/I18N.md for the design and how to add a language.

English stays at the root. Every other language lives under /<dir>/ with the SAME path as its English
original (/pricing/ -> /es/pricing/), so hreflang pairs are found by path.

A language is LIVE only when its core set is ready (I18N.md). Until then its pages are built with noindex,
carry no hreflang, are left out of every sitemap and are not linked from English pages.
"""

# code: (directory, hreflang, <html lang>, og:locale, name in the language menu)
LANG_INFO = {
    "en": ("", "en", "en", "en_GB", "English"),
    "es": ("es", "es", "es", "es_ES", "Español"),
    "de": ("de", "de", "de", "de_DE", "Deutsch"),
    "fr": ("fr", "fr", "fr", "fr_FR", "Français"),
    "it": ("it", "it", "it", "it_IT", "Italiano"),
    "pt-br": ("pt-br", "pt-BR", "pt-BR", "pt_BR", "Português (Brasil)"),
    "nl": ("nl", "nl", "nl", "nl_NL", "Nederlands"),
    "pl": ("pl", "pl", "pl", "pl_PL", "Polski"),
    "tr": ("tr", "tr", "tr", "tr_TR", "Türkçe"),
    "ru": ("ru", "ru", "ru", "ru_RU", "Русский"),
    "hi": ("hi", "hi", "hi", "hi_IN", "हिन्दी"),
    "ja": ("ja", "ja", "ja", "ja_JP", "日本語"),
    "zh-cn": ("zh-cn", "zh-Hans", "zh-Hans", "zh_CN", "简体中文"),
}

# Languages switched live (indexed, in sitemaps, hreflang, linked from the language menu).
# Add a code here only when its core set is complete (I18N.md "Going live").
LIVE = {"es", "de", "fr"}  # Spanish live 14-12-2026, German live 21-12-2026, French live 28-12-2026

# Core set a language needs before it can go live (English paths). Plus at least 5 guides and the licence page strings.
CORE = ["/", "/hard-drive-recovery-software/", "/memory-card-recovery-software/", "/pricing/",
        "/which-software/", "/download/", "/support/"]
MIN_GUIDES = 5


def prefix(lang):
    d = LANG_INFO[lang][0]
    return f"/{d}" if d else ""


# ---------------------------------------------------------------- interface strings
# English values reproduce the English pages exactly; never change an English value here without
# meaning to change every English page.
UI = {
    "en": {
        "nav": ["Hard Drives", "Memory Cards", "Photo & Video Repair", "Health Check", "Pricing", "Guides", "Support"],
        "download": "Download",
        "menu": "Menu",
        "close": "Close",
        "coming_soon": "coming soon",
        "ukbar": "In the UK? Our UK site and data recovery lab are at",
        "home": "Home",
        "guides": "Guides",
        "breadcrumb": "Breadcrumb",
        "foot_about": "Data recovery software from Data Clinic Ltd, a data recovery company working since 2002.",
        "foot_software": "Software",
        "foot_links": ["Recovery for Hard Drives", "Recovery for Memory Cards (free)", "Drive Health Check (free)",
                       "Photo &amp; Video Repair", "Which one do I need?", "Pricing", "Downloads"],
        "foot_help": "Help",
        "foot_help_links": ["Guides", "Support", "About Data Clinic", "UK data recovery lab"],
        "foot_legal": "Legal",
        "foot_legal_links": ["Refund policy", "Licence agreement", "Privacy", "Cookie settings"],
        "foot_legal_note": "",
        "foot_tm": "Windows is a trademark of Microsoft Corporation; Mac, APFS and FileVault are trademarks of Apple Inc. Other names are the property of their owners.",
        "ck_label": "Cookie choice",
        "ck_text": "May we use Google Analytics cookies to see which pages help people? Nothing is set unless you say yes.",
        "ck_privacy": "Privacy",
        "ck_no": "No, thanks",
        "ck_yes": "Yes, that's fine",
    },
    "es": {
        "nav": ["Discos duros", "Tarjetas de memoria", "Fotos y videos", "Estado del disco", "Precios", "Guías", "Soporte"],
        "download": "Descargar",
        "menu": "Menú",
        "close": "Cerrar",
        "coming_soon": "próximamente",
        "ukbar": "¿Estás en el Reino Unido? Nuestra web y nuestro laboratorio británicos están en",
        "home": "Inicio",
        "guides": "Guías",
        "breadcrumb": "Ruta de navegación",
        "foot_about": "Software de recuperación de datos de Data Clinic Ltd, una empresa de recuperación de datos en activo desde 2002.",
        "foot_software": "Software",
        "foot_links": ["Recovery for Hard Drives", "Recovery for Memory Cards (gratis)", "Drive Health Check (gratis)",
                       "Photo &amp; Video Repair", "¿Cuál necesito?", "Precios", "Descargas"],
        "foot_help": "Ayuda",
        "foot_help_links": ["Guías", "Soporte", "Sobre Data Clinic", "Laboratorio de recuperación en el Reino Unido"],
        "foot_legal": "Legal",
        "foot_legal_links": ["Política de reembolso", "Acuerdo de licencia", "Privacidad", "Configuración de cookies"],
        "foot_legal_note": "Los documentos legales están en inglés, y el texto en inglés es el que tiene validez.",
        "foot_tm": "Windows es una marca de Microsoft Corporation; Mac, APFS y FileVault son marcas de Apple Inc. Los demás nombres pertenecen a sus propietarios.",
        "ck_label": "Elección de cookies",
        "ck_text": "¿Podemos usar cookies de Google Analytics para ver qué páginas ayudan a la gente? No se guarda nada si no dices que sí.",
        "ck_privacy": "Privacidad (en inglés)",
        "ck_no": "No, gracias",
        "ck_yes": "Sí, de acuerdo",
        # used by translated page bodies
        "not_windows": ('Este software funciona en un PC con Windows 10 u 11, no en móviles, tabletas ni Mac. '
                        'Abre esta página en tu PC con Windows para descargarlo, o <button class="linkbtn" onclick="dcCopy(this)">copia el enlace</button>.'),
        "copied": "enlace copiado",
        "cur_note": ('Los precios están fijados en libras esterlinas (GBP). <b>En el pago verás el precio en tu propia moneda</b>, '
                     'con los impuestos que correspondan a tu país calculados automáticamente. El pago lo gestiona Stripe.'),
    },
    "de": {
        "nav": ["Festplatten", "Speicherkarten", "Foto- & Videoreparatur", "Laufwerkszustand", "Preise", "Ratgeber", "Support"],
        "download": "Herunterladen",
        "menu": "Menü",
        "close": "Schließen",
        "coming_soon": "demnächst",
        "ukbar": "Sie sind in Großbritannien? Unsere britische Website und unser Datenrettungslabor finden Sie unter",
        "home": "Startseite",
        "guides": "Ratgeber",
        "breadcrumb": "Navigationspfad",
        "foot_about": "Datenrettungssoftware von Data Clinic Ltd, einem Datenrettungsunternehmen, das seit 2002 tätig ist.",
        "foot_software": "Software",
        "foot_links": ["Recovery for Hard Drives", "Recovery for Memory Cards (kostenlos)", "Drive Health Check (kostenlos)",
                       "Photo &amp; Video Repair", "Welches Programm brauche ich?", "Preise", "Downloads"],
        "foot_help": "Hilfe",
        "foot_help_links": ["Ratgeber", "Support", "Über Data Clinic", "Datenrettungslabor in Großbritannien"],
        "foot_legal": "Rechtliches",
        "foot_legal_links": ["Rückerstattung", "Lizenzvereinbarung", "Datenschutz", "Cookie-Einstellungen"],
        "foot_legal_note": "Die rechtlichen Dokumente sind auf Englisch; maßgeblich ist der englische Text.",
        "foot_tm": "Windows ist eine Marke der Microsoft Corporation; Mac, APFS und FileVault sind Marken von Apple Inc. Andere Namen sind Eigentum ihrer jeweiligen Inhaber.",
        "ck_label": "Cookie-Auswahl",
        "ck_text": "Dürfen wir Cookies von Google Analytics verwenden, um zu sehen, welche Seiten Menschen weiterhelfen? Ohne Ihr Ja wird nichts gespeichert.",
        "ck_privacy": "Datenschutz (auf Englisch)",
        "ck_no": "Nein, danke",
        "ck_yes": "Ja, einverstanden",
        # used by translated page bodies
        "not_windows": ('Diese Software läuft auf einem PC mit Windows 10 oder 11, nicht auf Smartphones, Tablets oder Macs. '
                        'Öffnen Sie diese Seite zum Herunterladen auf Ihrem Windows-PC, oder <button class="linkbtn" onclick="dcCopy(this)">kopieren Sie den Link</button>.'),
        "copied": "Link kopiert",
        "cur_note": ('Die Preise sind in britischen Pfund (GBP) festgelegt. <b>Beim Bezahlen sehen Sie den Preis in Ihrer eigenen Währung</b>, '
                     'die in Ihrem Land fälligen Steuern werden automatisch berechnet. Die Zahlung wird von Stripe abgewickelt.'),
    },
    "fr": {
        "nav": ["Disques durs", "Cartes mémoire", "Photos et vidéos", "État du disque", "Tarifs", "Guides", "Assistance"],
        "download": "Télécharger",
        "menu": "Menu",
        "close": "Fermer",
        "coming_soon": "bientôt",
        "ukbar": "Vous êtes au Royaume-Uni ? Notre site britannique et notre laboratoire de récupération de données sont sur",
        "home": "Accueil",
        "guides": "Guides",
        "breadcrumb": "Fil d’Ariane",
        "foot_about": "Logiciels de récupération de données de Data Clinic Ltd, société de récupération de données en activité depuis 2002.",
        "foot_software": "Logiciels",
        "foot_links": ["Recovery for Hard Drives", "Recovery for Memory Cards (gratuit)", "Drive Health Check (gratuit)",
                       "Photo &amp; Video Repair", "Quel logiciel choisir ?", "Tarifs", "Téléchargements"],
        "foot_help": "Aide",
        "foot_help_links": ["Guides", "Assistance", "À propos de Data Clinic", "Laboratoire de récupération au Royaume-Uni"],
        "foot_legal": "Mentions légales",
        "foot_legal_links": ["Remboursements", "Contrat de licence", "Confidentialité", "Réglages des cookies"],
        "foot_legal_note": "Les documents juridiques sont en anglais ; seul le texte anglais fait foi.",
        "foot_tm": "Windows est une marque de Microsoft Corporation ; Mac, APFS et FileVault sont des marques d’Apple Inc. Les autres noms appartiennent à leurs propriétaires respectifs.",
        "ck_label": "Choix des cookies",
        "ck_text": "Pouvons-nous utiliser les cookies de Google Analytics pour voir quelles pages aident nos visiteurs ? Rien n’est enregistré sans votre accord.",
        "ck_privacy": "Confidentialité (en anglais)",
        "ck_no": "Non merci",
        "ck_yes": "Oui, d’accord",
        # used by translated page bodies
        "not_windows": ('Ce logiciel fonctionne sur un PC Windows 10 ou 11, pas sur un téléphone, une tablette ou un Mac. '
                        'Ouvrez cette page sur votre PC Windows pour le télécharger, ou <button class="linkbtn" onclick="dcCopy(this)">copiez le lien</button>.'),
        "copied": "Lien copié",
        "cur_note": ('Les prix sont fixés en livres sterling (GBP). <b>Au moment de payer, vous voyez le prix dans votre propre devise</b>, '
                     'et les taxes dues dans votre pays sont calculées automatiquement. Le paiement est géré par Stripe.'),
    },
}


def ui(lang):
    """Interface strings for a language, falling back to English for anything not yet translated."""
    d = dict(UI["en"])
    d.update(UI.get(lang, {}))
    return d
