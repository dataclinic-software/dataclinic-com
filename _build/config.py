"""Single source of truth for dataclinic.com. Update here on every software release, then run build.py."""

SITE = "https://www.dataclinic.com"
CO_UK = "https://www.dataclinic.co.uk"

# Pre-launch: every page carries noindex until Chris approves launch. Flip to True at launch.
LAUNCHED = True

HDD = {
    "name": "Data Clinic Recovery for Hard Drives",
    "version": "1.1.3",
    "released": "December 2026",
    "installer": CO_UK + "/drive-rescue/DataClinic-HardDriveRecovery-Setup-1.1.3.exe",
    "sha256": "cff341b2a6456cd3000e868b77b2a029ab8bb72f28295af97812bf88b9ac46ec",
    "size": "60.2 MB",
    "whatsnew": "Fixed: some USB cases (Realtek chips) holding a SATA hard drive made the drive look like it was failing, "
                "so it couldn’t be scanned. These drives are now scanned normally; their health is shown as “couldn’t be "
                "checked”. The licence agreement in the program now describes the one exception to “a failing drive is not "
                "scanned” (an NVMe SSD whose only fault is recorded data errors) and the anonymous usage counts, word for "
                "word as on the website. Install it over 1.1.2; your licence key carries over.",
    "cot_uk": CO_UK + "/data-recovery-software-for-hard-drives/",
}

CARD = {
    "name": "Data Clinic Recovery for Memory Cards",
    "version": "1.1.0",
    "released": "28-10-2026",
    "installer": CO_UK + "/drive-rescue/DataClinic-MemoryCardRecovery-Setup-1.1.0.exe",
    "sha256": "60216bacd1d1fb396fe56de66a5ce56e760a32f223a3c23ff35142fc694a48f3",
    "size": "59 MB",
    "cot_uk": CO_UK + "/data-recovery-software-free-download-from-data-clinic-ltd/",
}

HEALTH = {
    "name": "Data Clinic Drive Health Check",
    "version": "1.1.0",
    "released": "November 2026",
    "installer": CO_UK + "/drive-rescue/DataClinic-DriveHealthCheck-Setup-1.1.0.exe",
    "sha256": "a13bb1f1218070336ebd65eb105237571d7d6d19000efa95740031282d691209",
    "size": "59.7 MB",
    "cot_uk": CO_UK + "/free-drive-health-check/",
}

REPAIR = {
    "name": "Data Clinic Photo & Video Repair",
    "version": "1.0.0",
    "released": "November 2026",
    "installer": CO_UK + "/drive-rescue/DataClinic-PhotoVideoRepair-Setup-1.0.0.exe",
    "sha256": "354d8ee932ca7a1bf9540d4320df9d326ccb74934c8a05d1982d530f6a4c0b34",
    "size": "59.6 MB",
    "cot_uk": CO_UK + "/photo-video-repair-software/",
}

PAY = {
    "personal_28d": "https://buy.stripe.com/bJe5kCboi4ebdoObaEao800",
    "personal_1y": "https://buy.stripe.com/dRm6oG4ZU9yvgB0fqUao801",
    "business_1y": "https://buy.stripe.com/14AdR83VQ9yv84u0w0ao802",
}
# Mac licences (Software project note 06-12-2026): separate products with metadata platform=mac -> DCHM- keys.
# Use ONLY on the Mac page, and only once the signed Mac builds exist.
PAY_MAC = {
    "personal_28d": "https://buy.stripe.com/fZu28qgIC5iffwW4Mgao803",
    "personal_1y": "https://buy.stripe.com/3cIeVc3VQaCz84u0w0ao804",
    "business_1y": "https://buy.stripe.com/eVq00i782263fwWfqUao805",
}
MAC = {
    "name": "Data Clinic Recovery for Hard Drives for Mac",
    "installer": "",   # fill with the signed, notarised build when it ships
    "version": "",
    "sha256": "",
    "cot_uk": CO_UK + "/data-recovery-software-for-hard-drives-mac/",
}
MAC_LAUNCHED = False  # page stays noindex and out of nav/sitemap until True

# client_reference_id labels the Stripe checkout session by origin (agreed with the Software project 21-11-2026)
PAY_REF = "web_com_"

SUPPORT_EMAIL = "support@dataclinic.com"
GA4_ID = "G-6QEBHWDTVL"  # GA4 property 565403697 "dataclinic.com (software site)", account DC (April 2022)
LICENCE_KEY_API = CO_UK + "/software-licence/key/"

COMPANY = ("Data Clinic Ltd · Company no. 04417174 · VAT GB 793061422 · "
           "Registered office: The Pavilions, Bridge Hall Lane, Bury BL9 7NX, United Kingdom")

LANGS = [("en", "English"), ("es", "Español"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"),
         ("pt-br", "Português (Brasil)"), ("nl", "Nederlands"), ("pl", "Polski"), ("tr", "Türkçe"),
         ("ru", "Русский"), ("hi", "हिन्दी"), ("ja", "日本語"), ("zh-cn", "简体中文")]
