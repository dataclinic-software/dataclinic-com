"""German (de) — dataclinic.com/de/. Written for native readers in Germany, Austria and Switzerland (Germany spelling
with ß, formal "Sie"), not word for word.

Rules (I18N.md): prices, honest limits and safety warnings exactly as in English; product names stay in English
(Data Clinic Recovery for Hard Drives, …); in-app button names are not quoted because the app's German labels
were not visible to this task — steps describe where to go instead. Legal pages are NOT translated: links go to
the English versions, with the footer note that the English text governs.

Do NOT import pages.py here (it would render the English pages before build.py knows which translations exist).
Each page records the CONTENT-LOG / git date of the English original it was translated from ("src"), so later
runs can see when an English page changed after its translation.
"""
from config import *
from layout import tab_hero, pay_link, dl_hdd, dl_card, dl_health, dl_repair, faq_block, faq_schema, band, dl_link, E
import i18n

T = i18n.UI["de"]
H = HDD
NOT_WINDOWS = (f'<p class="notwin" hidden>{T["not_windows"]}</p>'
               '<script>(function(){var u=navigator.userAgent;if(!/Windows/i.test(u)){document.querySelectorAll(".notwin").forEach(e=>e.hidden=false)}})();'
               f'function dcCopy(b){{try{{navigator.clipboard.writeText(location.href);b.textContent="{T["copied"]}"}}catch(e){{}}}}</script>')
CUR_NOTE = f'<div class="curnote"><span aria-hidden="true">💱</span><div>{T["cur_note"]}</div></div>'
LAB_NOTE = (f'Das eigene Labor von Data Clinic befindet sich in Großbritannien (<a href="{CO_UK}/">dataclinic.co.uk</a>). '
            'In anderen Ländern bringen Sie das Laufwerk zu einem professionellen Datenrettungslabor in Ihrer Nähe und benutzen es bis dahin nicht mehr.')
EN_NOTE = ' <span class="muted small">(auf Englisch)</span>'

# When config.py's English "what's new" changes (a new release), the German text below is out of date:
# the build then shows the current English text instead, and the next language run translates it.
WHATSNEW_SRC = HDD["whatsnew"] if HDD["version"] == "1.1.3" else None
WHATSNEW = ("Behoben: Manche USB-Gehäuse (mit Realtek-Chip), in denen eine SATA-Festplatte steckt, ließen das Laufwerk so aussehen, "
            "als würde es ausfallen, sodass es nicht gescannt werden konnte. Diese Laufwerke werden jetzt normal gescannt; ihr Zustand wird als "
            "„konnte nicht geprüft werden“ angezeigt. Die Lizenzvereinbarung im Programm beschreibt jetzt die einzige Ausnahme von der Regel "
            "„Ein ausfallendes Laufwerk wird nicht gescannt“ (eine NVMe-SSD, deren einziger Fehler aufgezeichnete Datenfehler sind) sowie die anonymen "
            "Nutzungszahlen, Wort für Wort wie auf der Website. Einfach über Version 1.1.2 installieren: "
            "Ihr Lizenzschlüssel bleibt erhalten.") if WHATSNEW_SRC == HDD["whatsnew"] else HDD["whatsnew"]
RELEASED = {"December 2026": "Dezember 2026", "November 2026": "November 2026", "28-10-2026": "28.10.2026", "02-01-2027": "02.01.2027"}


def price_cards(src):
    src = "de_" + src
    return f"""<div class="prices">
<div class="price"><h3>Privat — 28 Tage</h3><div class="amt">£39.99</div><div class="per">Einmalzahlung. Verlängert sich nie.</div>
<ul><li>Eine Datenrettung auf Ihren eigenen Laufwerken</li><li>Alles, was die Software kann</li><li>Meinung geändert? Rückerstattung innerhalb von 14 Tagen</li></ul>
<a class="btn line" href="{pay_link('personal_28d', src)}">Kaufen — £39.99</a></div>
<div class="price best"><h3>Privat — 1 Jahr</h3><div class="amt">£69.99</div><div class="per">Verlängert sich jährlich · wir erinnern Sie vorher per E-Mail · jederzeit kündbar</div>
<ul><li>Ihre eigenen Laufwerke, das ganze Jahr</li><li>Alles, was die Software kann</li><li>Wiederherstellungsgarantie: 30 Tage</li><li>Günstiger als zwei 28-Tage-Lizenzen</li></ul>
<a class="btn" href="{pay_link('personal_1y', src)}">Kaufen — £69.99</a></div>
<div class="price"><h3>Business — 1 Jahr</h3><div class="amt">£149</div><div class="per">Verlängert sich jährlich · wir erinnern Sie vorher per E-Mail · jederzeit kündbar</div>
<ul><li>PC-Werkstätten, IT-Support und andere Unternehmen</li><li>Gewerbliche Nutzung auf Laufwerken von Kunden</li><li>Bis zu 3 PCs in einem Unternehmen</li><li>Ihr Firmenname im Auftragsbericht</li></ul>
<a class="btn line" href="{pay_link('business_1y', src)}">Kaufen — £149</a></div>
</div>"""


def how_video(slug, ev, mb, heading):
    return (f'<div class="pvvid" id="video"><h3>{heading}</h3><p class="muted">Echte Bildschirme des Programms, Schritt für Schritt. Die Beschriftungen im Video sind auf Englisch, Ton ist nicht nötig.</p>\n'
            f'<video controls playsinline preload="none" width="1920" height="1080" poster="/img/{slug}-video-poster.jpg" '
            f'onplay="if(!this.dataset.p){{this.dataset.p=1;dcEv(\'dc_com_video_play\',{{video:\'{ev}\'}})}}">'
            f'<source src="/img/{slug}-how-it-works.mp4" type="video/mp4">Ihr Browser kann dieses Video nicht abspielen. '
            f'<a href="/img/{slug}-how-it-works.mp4">Video herunterladen ({str(mb).replace(".", ",")} MB)</a>.</video></div>')


def app_schema(prod, url, offers, extra=None):
    d = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": prod["name"], "inLanguage": "de",
         "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
         "softwareVersion": prod["version"], "downloadUrl": prod["installer"], "fileSize": prod["size"],
         "url": SITE + "/de" + url, "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}, "offers": offers}
    d.update(extra or {})
    return d


HDD_APP = app_schema(H, "/hard-drive-recovery-software/",
                     [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "url": SITE + "/de/pricing/"}
                      for n, p in [("Kostenloser Scan und Vorschau", "0"), ("Privatlizenz, 28 Tage", "39.99"),
                                   ("Privatlizenz, 1 Jahr", "69.99"), ("Business-Lizenz, 1 Jahr", "149")]],
                     {"image": SITE + "/img/hdd-02-results-screen.jpg"})
CARD_APP = app_schema(CARD, "/memory-card-recovery-software/", {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
                      {"isAccessibleForFree": True})
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Data Clinic Ltd", "url": SITE + "/",
       "logo": SITE + "/img/logo.png", "sameAs": [CO_UK + "/"], "email": SUPPORT_EMAIL, "foundingDate": "2002"}

PAGES = {}

# ================================================================ HOME  (English original: 2026-12-21)
PAGES["/"] = dict(src="2026-12-21",
    title="Datenrettungssoftware für Windows: erst sehen, dann zahlen | Data Clinic",
    desc="Gelöschte, formatierte und verlorene Dateien von Festplatten, SSDs, USB-Sticks und Speicherkarten retten. Scan und Vorschau kostenlos, nur lesend, seit 2002.",
    schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "Data Clinic Recovery Software", "url": SITE + "/de/", "inLanguage": "de"}],
    body=f"""
{tab_hero([("hdd", "Festplatten", "Kostenloser Scan · ab £39.99"), ("card", "Speicherkarten", "Kostenlos"), ("health", "Laufwerkszustand", "Kostenlos"), ("repair", "Fotos &amp; Videos reparieren", "Prüfung und Vorschau kostenlos")], [
f"""<div>
<div class="rexpill"><b>NEU</b> Ask Rex AI: Beschreiben Sie in eigenen Worten, was Sie verloren haben</div>
<p class="eyebrow">Datenrettungssoftware für Windows</p>
<h1>Holen Sie Ihre verlorenen Dateien zurück. <em>Sehen Sie sie, bevor Sie bezahlen.</em></h1>
<p class="lead">Datenrettungssoftware, entwickelt von einem Datenrettungsunternehmen. Sie findet gelöschte und verlorene Dateien auf Festplatten, SSDs, USB-Sticks und Speicherkarten – und erkennt, wann ein Laufwerk mehr braucht als Software.</p>
<div class="ctas">{dl_hdd("Kostenlos für Windows herunterladen")}<a class="btn ghost" href="/hard-drive-recovery-software/">Über Recovery for Hard Drives</a></div>
<p class="fine">Windows 10/11 (64 Bit) · Scan und Vorschau kostenlos · Lizenzen ab £39.99, an der Kasse in Ihrer Währung angezeigt</p>
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Scan-Ergebnisse mit Vorschauen, Ordnern und einer ehrlichen Einschätzung für jede Datei" width="1400" height="724" fetchpriority="high"></div>""",
f"""<div>
<p class="eyebrow">Kostenlose Windows-Software · SD- und microSD-Karten</p>
<h2 class="h1">Fotos oder Videos von einer Speicherkarte verloren? <em>Kostenlos zurückholen.</em></h2>
<p class="lead">Ein kostenloses Programm der Techniker von Data Clinic für SD- und microSD-Karten aus Kameras, Drohnen und Handys. Ohne Registrierung, ohne Haken.</p>
<div class="ctas">{dl_card(f"Kostenloser Download — {CARD['size']}")}<a class="btn ghost" href="/memory-card-recovery-software/">Über Recovery for Memory Cards</a></div>
<p class="fine">Windows 10/11, 64 Bit · Version {CARD['version']} · signiert von Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-memory-cards.jpg" alt="Wählen Sie die Speicherkarte für den Scan: Das Programm zeigt nur Wechselkarten an und verändert sie nie" width="980" height="380" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Kostenloses Windows-Programm · Festplatten, SSDs und USB-Laufwerke</p>
<h2 class="h1">Fällt Ihr Laufwerk bald aus? <em>Finden Sie es in klaren Worten heraus – kostenlos.</em></h2>
<p class="lead">Der Drive Health Check von Data Clinic liest den eigenen Zustandsbericht jedes Laufwerks und sagt Ihnen, ob es gesund ist, ob Sie jetzt eine Sicherung machen sollten oder ob Sie es gar nicht mehr benutzen sollten. Er schreibt nie auf ein Laufwerk, repariert und formatiert keines.</p>
<div class="ctas">{dl_health(f"Kostenloser Download — {HEALTH['size']}")}<a class="btn ghost" href="/drive-health-check/">Über Drive Health Check</a></div>
<p class="fine">Windows 10/11, 64 Bit · Version {HEALTH['version']} · signiert von Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-health-check.jpg" alt="Drive Health Check zeigt jedes Laufwerk eines PCs mit seiner Einschätzung" width="1280" height="520" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Data Clinic Photo &amp; Video Repair · Windows</p>
<h2 class="h1">Fotos oder Videos lassen sich nicht öffnen? <em>Reparieren Sie sie.</em></h2>
<p class="lead">Repariert beschädigte JPEG-Fotos, RAW-Dateien von Kameras und MP4/MOV-Videos – auch Videos, die abbrachen, weil Kamera oder Handy der Strom ausging. Sie sehen das Ergebnis, bevor Sie speichern. Ihre Originale werden nie verändert.</p>
<div class="ctas">{dl_repair(f"Kostenlos herunterladen — {REPAIR['size']}")}<a class="btn ghost" href="/photo-video-repair/">Über Photo &amp; Video Repair</a></div>
<p class="fine">Prüfung und Vorschau kostenlos · Windows 10/11, 64 Bit · Version {REPAIR['version']} · signiert von Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-photo-video-repair.jpg" alt="Photo &amp; Video Repair prüft eine Liste von Fotos und Videos und zeigt, was sich retten lässt" width="1264" height="825" loading="lazy"></div>"""],
"Unsere Produkte")}
<div class="wrap">{NOT_WINDOWS}</div>
<div class="trust"><div class="wrap"><span>Scan und Vorschau kostenlos</span><span>Nur lesend</span><span>Prüft zuerst den Laufwerkszustand</span><span>13 Sprachen, auch Deutsch</span><span>Seit 2002</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Unsere Software</p><h2>Vier Produkte, jedes für seine Aufgabe gebaut</h2></div>
<div class="prods">
<a class="prod" href="/hard-drive-recovery-software/"><div class="pshot"><img src="/img/card-hard-drives.jpg" alt="" width="925" height="511" loading="lazy"></div>
<div class="body"><p class="kind">Datenrettungssoftware</p><h3>Recovery for Hard Drives</h3><p>Festplatten, SSDs und USB-Sticks: gelöschte Dateien, formatierte Laufwerke, RAW-Laufwerke und Mac-Laufwerke unter Windows. Mit eingebautem Ask Rex AI.</p>
<div class="foot"><span class="pill">Kostenloser Scan · Lizenzen ab £39.99</span><span class="go">Zum Produkt →</span></div></div></a>
<a class="prod" href="/memory-card-recovery-software/"><div class="pshot"><img src="/img/card-memory-cards.jpg" alt="" width="980" height="380" loading="lazy"></div>
<div class="body"><p class="kind">Datenrettungssoftware</p><h3>Recovery for Memory Cards</h3><p>SD- und microSD-Karten aus Kameras, Drohnen und Handys: gelöschte und formatierte Fotos und Videos.</p>
<div class="foot"><span class="pill free">Völlig kostenlos</span><span class="go">Zum Produkt →</span></div></div></a>
<a class="prod" href="/drive-health-check/"><div class="pshot"><span class="badge">Neu: Drive Health Monitor</span><img src="/img/card-health-check.jpg" alt="" width="1280" height="520" loading="lazy"></div>
<div class="body"><p class="kind">Laufwerkszustand</p><h3>Drive Health Check</h3><p>Fällt ein Laufwerk bald aus? Prüft alle Festplatten, SSDs und USB-Laufwerke in Ihrem PC und gibt eine klare Einschätzung. Schreibt nie auf ein Laufwerk.</p>
<div class="foot"><span class="pill free">Völlig kostenlos</span><span class="go">Zum Produkt →</span></div></div></a>
<a class="prod" href="/photo-video-repair/"><div class="pshot"><span class="badge">Neu</span><img src="/img/card-photo-video-repair.jpg" alt="" width="1264" height="825" loading="lazy"></div>
<div class="body"><p class="kind">Dateireparatur</p><h3>Photo &amp; Video Repair</h3><p>Fotos oder Videos, die sich nicht öffnen lassen oder beschädigt angezeigt werden? Repariert beschädigte JPEGs und MP4/MOV-Videos – auch Videos, die aufgenommen wurden, als Kamera oder Handy der Strom ausging. Verändert nie Ihre Originale.</p>
<div class="foot"><span class="pill">Diagnose und Vorschau kostenlos · in jeder Lizenz enthalten</span><span class="go">Zum Produkt →</span></div></div></a>
</div>
<p class="center muted small">Unsicher? <a href="/which-software/">Beantworten Sie zwei Fragen</a>, und wir zeigen Ihnen das passende Programm.</p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Was es rettet</p><h2>Wenn das Laufwerk funktioniert, aber die Dateien weg sind</h2>
<p class="intro">Versehentlich gelöscht, formatiert oder ein Laufwerk, das Windows plötzlich nicht mehr lesen kann: Wenn das Laufwerk selbst noch funktioniert, fangen Sie hier an.</p></div>
<div class="cards">
<div class="card"><div class="ico">🗑️</div><h3>Gelöschte Dateien</h3><p>Umschalt+Entf, ein geleerter Papierkorb, ein verschwundener Ordner: Das Programm findet sie mit ihren ursprünglichen Namen und Ordnern, solange die Dateitabellen des Laufwerks sie noch verzeichnen.</p><a href="/guides/recover-deleted-files-recycle-bin/">Ratgeber →</a></div>
<div class="card"><div class="ico">💽</div><h3>Formatierte Laufwerke</h3><p>Ein Tiefenscan liest das gesamte Laufwerk und erkennt Dutzende Dateitypen an ihrem Inhalt: Fotos, Videos, Musik, Dokumente, E-Mails und Archive.</p><a href="/guides/recover-formatted-hard-drive/">Ratgeber →</a></div>
<div class="card"><div class="ico">⚠️</div><h3>„Sie müssen den Datenträger formatieren“</h3><p>Laufwerke, die als RAW angezeigt werden oder ein beschädigtes Dateisystem haben, lassen sich meist ohne Formatieren lesen – und die Dateien sicher herunterkopieren.</p><a href="/guides/you-need-to-format-the-disk/">Ratgeber →</a></div>
<div class="card"><div class="ico">🍎</div><h3>Mac-Laufwerke unter Windows</h3><p>Liest Mac-Laufwerke mit APFS, HFS+ und HFS, die Windows nicht öffnen kann, und kopiert die Dateien herunter – ganz ohne Mac.</p><a href="/guides/read-mac-drive-on-windows/">Ratgeber →</a></div>
<div class="card"><div class="ico">🔌</div><h3>Externe Festplatten und USB-Sticks</h3><p>Externe Festplatten, SSDs und USB-Sticks sowie interne Laufwerke außer dem, von dem Windows läuft.</p><a href="/guides/recover-deleted-files-external-hard-drive/">Ratgeber →</a></div>
<div class="card"><div class="ico">📷</div><h3>Speicherkarten</h3><p>Gelöschte oder formatierte Fotos und Videos auf SD- und microSD-Karten – mit unserem kostenlosen Programm für Speicherkarten.</p><a href="/guides/recover-deleted-photos-sd-card/">Ratgeber →</a></div>
</div></div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI · in Recovery for Hard Drives</p>
<h2>Sagen Sie einfach, was Sie verloren haben</h2>
<p>Öffnen Sie <b>Ask Rex AI</b> und beschreiben Sie es so, wie Sie es einem Menschen erzählen würden: <i>„mein gelöschter Ordner namens Dave“</i>, <i>„alle meine Fotos vom letzten Sommer“</i>, <i>„Windows sagt, ich muss das Laufwerk formatieren, und ich habe Angst“</i>.</p>
<ul class="ticks">
<li>Rex erklärt, was wahrscheinlich los ist, und schlägt einen Plan vor: welcher Scan laufen soll und welche Dateien Sie auswählen.</li>
<li>Nichts startet, bevor Sie zustimmen. Rex klickt nie selbst auf etwas.</li>
<li>Die Software prüft jeden Plan anhand ihrer eigenen Sicherheitsregeln – ein ausfallendes Laufwerk bekommt überhaupt keinen Plan.</li>
<li>Ausgeschaltet, bis Sie es einschalten. Ihre Dateien, deren Inhalt und die Liste der Dateinamen werden nie gesendet.</li>
</ul>
<p class="note">Für Planung und Scan kostenlos, mit einem Tageslimit. Basiert auf Claude, dem KI-Modell von Anthropic; nicht verfügbar, wo der Dienst von Anthropic nicht angeboten wird.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Ask Rex schlägt einen Plan vor, um einen gelöschten Ordner zu retten" width="488" height="882" loading="lazy"></div>
</div></section>

<section><div class="wrap split rev">
<div class="shot"><img src="/img/hdd-03-drive-health-smart.jpg" alt="Prüfung des Laufwerkszustands vor jedem Scan" width="1120" height="430" loading="lazy"></div>
<div>
<p class="eyebrow blue">Entwickelt von einem Datenrettungsunternehmen</p>
<h2>Software, die weiß, wann sie aufhören muss</h2>
<p>Die meisten Datenrettungsprogramme scannen ein sterbendes Laufwerk bereitwillig weiter, bis nichts mehr zu retten ist. Unsere Software haben die Techniker von Data Clinic geschrieben, die seit 2002 Daten von defekten Laufwerken retten – deshalb verhält sie sich so, wie sie es tun würden.</p>
<ul class="ticks">
<li><b>Zuerst der Zustand.</b> Sie liest den eigenen Zustandsbericht des Laufwerks, bevor irgendetwas gescannt wird, und weigert sich, ein Laufwerk zu scannen, das einen Defekt meldet (es gibt <a href="/hard-drive-recovery-software/#failing-drive">eine Ausnahme bei NVMe-SSDs</a>).</li>
<li><b>Nur lesend.</b> Sie schreibt nie auf das Laufwerk, das sie scannt, repariert und formatiert es nicht und lässt Sie keine Dateien darauf zurückspeichern.</li>
<li><b>Ehrliche Einschätzungen.</b> Jede Datei zeigt, ob sie sich wirklich wiederherstellen lässt, bevor Sie bezahlen – Dateien, die verloren sind, werden als verloren markiert.</li>
</ul>
</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Preise</p><h2>Kostenlos scannen und ansehen. Nur für die Wiederherstellung bezahlen.</h2>
<p class="intro">Jede Lizenz für Recovery for Hard Drives enthält alles, was die Software kann. Das Programm für Speicherkarten ist kostenlos.</p></div>
{price_cards('home')}
{CUR_NOTE}
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Ratgeber</p><h2>Beginnen Sie mit dem passenden Ratgeber</h2></div>
<ul class="glist">
<li><a href="/guides/recover-deleted-files-recycle-bin/">Dateien wiederherstellen, die aus dem Papierkorb oder mit Umschalt+Entf gelöscht wurden</a></li>
<li><a href="/guides/recover-formatted-hard-drive/">Dateien von einer formatierten Festplatte wiederherstellen</a></li>
<li><a href="/guides/drive-shows-raw/">Laufwerk wird als RAW angezeigt? Dateien ohne Formatieren retten</a></li>
<li><a href="/guides/is-my-hard-drive-failing/">Ist meine Festplatte defekt? Die Anzeichen und wann Sie aufhören sollten</a></li>
<li><a href="/guides/ssd-deleted-files-trim/">Lassen sich gelöschte Dateien von einer SSD wiederherstellen?</a></li>
<li><a href="/guides/">Alle Ratgeber →</a></li>
</ul>
</div></section>
{band("Finden Sie kostenlos heraus, was sich retten lässt", "Herunterladen, scannen und Vorschau ansehen, ohne etwas zu bezahlen. Windows 10 oder 11, 64 Bit.", dl_hdd("Kostenlos herunterladen"))}
""")

# ================================================================ PRICING  (English original: 2026-12-21)
PRICING_FAQ = [
    ("Gilt meine Lizenz auch für Photo & Video Repair?", "Ja. Data Clinic Photo & Video Repair verwendet denselben Lizenzschlüssel, und alle drei Lizenzen für Recovery for Hard Drives schließen es ein. <a href=\"/photo-video-repair/\">Über Photo & Video Repair →</a>"),
    ("In welcher Währung bezahle ich?", "Die Preise sind in britischen Pfund festgelegt. An der Kasse sehen Sie den Preis in Ihrer eigenen Währung, und eine für Ihr Land anfallende Umsatzsteuer wird automatisch berechnet."),
    ("Wie erhalte ich meinen Lizenzschlüssel?", "Per E-Mail, direkt nach der Zahlung. Öffnen Sie die Software, gehen Sie zum Lizenzfenster (im Hilfe-Menü oder im Schritt zum Speichern der Dateien), fügen Sie den Schlüssel ein und übernehmen Sie ihn."),
    ("Welche Lizenz brauche ich?", "Für Ihre eigenen Laufwerke eine Privatlizenz: 28 Tage für eine einzelne Datenrettung oder ein Jahr, wenn Sie sie griffbereit haben möchten. Wenn Sie Daten für Kunden retten – etwa als PC-Werkstatt oder im IT-Support –, brauchen Sie die Business-Lizenz. Sie erlaubt die gewerbliche Nutzung auf bis zu drei PCs in einem Unternehmen."),
    ("Kann ich eine Rückerstattung bekommen?", "Ja. Eine Lizenz kann innerhalb von 14 Tagen nach dem Kauf ohne Angabe von Gründen erstattet werden. Wenn Dateien, die die Software als wiederherstellbar angezeigt hat, unbrauchbar sind und der Support das nicht beheben kann, erhalten Sie den vollen Betrag zurück: innerhalb von 14 Tagen bei einer 28-Tage-Lizenz oder innerhalb von 30 Tagen bei einer Jahreslizenz. Siehe die <a href=\"/legal/refund-policy/\" hreflang=\"en\">Rückerstattungsrichtlinie</a>" + EN_NOTE + "."),
    ("Verlängern sich Jahreslizenzen automatisch?", "Ja. Wir schicken Ihnen vor einer Verlängerung eine E-Mail, und Sie können jederzeit kündigen. Eine ungewollte Verlängerung erstatten wir vollständig, wenn Sie sich innerhalb von 14 Tagen melden. Eine 28-Tage-Lizenz verlängert sich nie."),
    ("Wer verkauft die Lizenz?", "Die Lizenzen werden über Onelink (oder „Link“) verkauft, den Merchant-of-Record-Dienst von Stripe, der Zahlung, Steuern, Belege und Rückerstattungen abwickelt – auf Ihrem Beleg steht „Sold through Onelink“. Die Lizenz selbst erteilt Data Clinic Ltd."),
]
PAGES["/pricing/"] = dict(src="2026-12-21",
    title="Preise — Data Clinic Datenrettungssoftware",
    desc="Recovery for Hard Drives: Scan und Vorschau kostenlos; Lizenzen ab £39.99, an der Kasse in Ihrer Währung. Recovery for Memory Cards ist kostenlos.",
    schema=[faq_schema(PRICING_FAQ)], crumbs=[("/", T["home"]), ("/pricing/", "Preise")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Preise</h1>
<p class="intro">Scannen und Vorschau sind immer kostenlos. Sie bezahlen nur, um wiederhergestellte Dateien mit Recovery for Hard Drives zu speichern – und das Programm für Speicherkarten ist kostenlos.</p></div></section>
<section class="tight"><div class="wrap">
<h2 class="center">Recovery for Hard Drives</h2>
{price_cards('pricing')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Jede Lizenz enthält alles, was die Software kann: Schnellscan, Tiefenscan, Image-Erstellung, Ask Rex und den Auftragsbericht. Unterschiedlich sind nur, wer sie nutzen darf, wie lange und die Extras für Unternehmen. Jede Lizenz schaltet außerdem <a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a> frei.</p>
</div></section>
<section class="alt tight"><div class="wrap split">
<div><h2>Recovery for Memory Cards</h2><p>SD- und microSD-Karten. <b>Kostenlos</b>: keine Testversion, keine Registrierung, keine Zusatzverkäufe im Programm.</p>{dl_card("Kostenloser Download", "btn line")}</div>
<div><h3>Wenn das Laufwerk doch ein Labor braucht</h3><p class="muted">Manchen Laufwerken kann keine Software mehr helfen. Stellt sich heraus, dass Ihres einen physischen Defekt hat, können Sie den vollen Betrag zurückerhalten. Lizenzinhaber, die das Laufwerk an das Labor von Data Clinic in Großbritannien schicken, erhalten zusätzlich einen Laborvorteil: Der Preis einer Privatlizenz wird vom Laborpreis abgezogen (innerhalb von 90 Tagen nach dem Kauf), und Business-Lizenzen erhalten 10 % Rabatt auf Laboraufträge. Einzelheiten in der <a href="/legal/refund-policy/" hreflang="en">Rückerstattungsrichtlinie</a>{EN_NOTE}.</p></div>
</div></section>
{faq_block(PRICING_FAQ, "Häufige Fragen")}
""")

# ================================================================ CHOOSER  (English original: 2026-12-21)
_LN = LAB_NOTE.replace("'", "&#39;")
PAGES["/which-software/"] = dict(src="2026-12-21",
    title="Welche Datenrettungssoftware brauche ich? | Data Clinic",
    desc="Zwei Fragen zum passenden Datenrettungsprogramm von Data Clinic für Festplatte, Speicherkarte oder USB-Stick – und wann Software nicht hilft.",
    crumbs=[("/", T["home"]), ("/which-software/", "Welche Software brauche ich?")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Welche Software brauche ich?</h1>
<p class="intro">Zwei kurze Fragen, damit Sie das richtige Programm herunterladen – oder wissen, wann Software nicht die Lösung ist.</p></div></section>
<section class="tight"><div class="wrap narrow">
<div class="chooser" id="ch">
<fieldset><legend>1. Wo waren die Dateien gespeichert?</legend>
<label><input type="radio" name="dev" value="card"> Auf einer SD- oder microSD-Speicherkarte (Kamera, Drohne, Handy)</label>
<label><input type="radio" name="dev" value="usb"> Auf einem USB-Stick</label>
<label><input type="radio" name="dev" value="hdd"> Auf einer externen Festplatte oder SSD</label>
<label><input type="radio" name="dev" value="int"> Auf einem Laufwerk in meinem Computer</label>
<label><input type="radio" name="dev" value="mac"> Auf einem Mac oder einem für den Mac formatierten Laufwerk</label>
</fieldset>
<fieldset><legend>2. Wie verhält sich das Laufwerk?</legend>
<label><input type="radio" name="sym" value="ok"> Es funktioniert – die Dateien wurden gelöscht oder das Laufwerk wurde formatiert</label>
<label><input type="radio" name="sym" value="raw"> Windows will es formatieren, oder es wird als RAW angezeigt</label>
<label><input type="radio" name="sym" value="phys"> Es klickt, wird nicht erkannt, zeigt 0 MB an oder trennt sich immer wieder</label>
</fieldset>
<div class="answer" id="ans" aria-live="polite"><p class="muted">Wählen Sie bei jeder Frage eine Antwort.</p></div>
</div>
<p class="center small" style="margin-top:14px"><b>Sie haben die Dateien schon, aber sie lassen sich nicht öffnen?</b> Fotos, die halb grau sind oder sich nicht öffnen lassen, und Videos, die nach einem Stromausfall nicht mehr abspielen, brauchen <a href="/photo-video-repair/">Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>Auf einen Blick</h2>
<table class="tbl"><thead><tr><th></th><th>Recovery for Hard Drives</th><th>Recovery for Memory Cards</th></tr></thead><tbody>
<tr><td>Festplatten und SSDs</td><td>✓</td><td>—</td></tr>
<tr><td>USB-Sticks</td><td>✓</td><td>—</td></tr>
<tr><td>SD- und microSD-Karten</td><td>✓ (in einem USB-Kartenleser)</td><td>✓</td></tr>
<tr><td>Mac-Laufwerke (APFS, HFS+) unter Windows</td><td>✓</td><td>—</td></tr>
<tr><td>Dateitypen nach Inhalt (Tiefenscan)</td><td>Dutzende, dazu Ihre eigenen</td><td>17 Foto-, Video-, Audio- und Dokumentformate</td></tr>
<tr><td>Zustandsprüfung, Image-Erstellung, Ask Rex AI</td><td>✓</td><td>—</td></tr>
<tr><td>Preis</td><td>Scan kostenlos; Lizenz zum Wiederherstellen</td><td>Kostenlos</td></tr>
</tbody></table>
</div></section>
<script>
(function(){{
var A={{
 card:'<h3>Recovery for Memory Cards – kostenlos</h3><p>Gemacht für SD- und microSD-Karten. Schließen Sie die Karte über einen Kartenleser an.</p><a class="btn" href="/memory-card-recovery-software/">Zum Programm für Speicherkarten</a>',
 hdd:'<h3>Recovery for Hard Drives</h3><p>Scannen und Vorschau sind kostenlos; eine Lizenz brauchen Sie nur zum Speichern der Dateien.</p><a class="btn" href="/hard-drive-recovery-software/">Zu Recovery for Hard Drives</a>',
 int:'<h3>Recovery for Hard Drives – an einem anderen PC</h3><p>Zum Schutz scannt die Software nie das Laufwerk, von dem Windows läuft. Benutzen Sie den Computer nicht weiter, bauen Sie das Laufwerk aus und schließen Sie es mit einem USB-Adapter an einen anderen Windows-PC an. Andere interne Laufwerke lassen sich direkt scannen. Ist das Laufwerk eine SSD, lesen Sie <a href="/guides/ssd-deleted-files-trim/">zuerst das hier</a>.</p><a class="btn" href="/hard-drive-recovery-software/">Zu Recovery for Hard Drives</a>',
 mac:'<h3>Recovery for Hard Drives – an einem Windows-PC</h3><p>Die Software läuft unter Windows und liest Mac-Laufwerke mit APFS, HFS+ und HFS. Schließen Sie das Mac-Laufwerk an einen Windows-PC an. Eine Mac-Version gibt es noch nicht.</p><a class="btn" href="/guides/read-mac-drive-on-windows/">Ratgeber zu Mac-Laufwerken lesen</a>',
 raw:'<p><b>Nicht formatieren.</b> Klicken Sie in der Formatierungsmeldung auf „Abbrechen“ – Formatieren erschwert die Datenrettung. Lesen Sie, <a href="/guides/you-need-to-format-the-disk/">was Sie stattdessen tun können</a>.</p>',
 phys:'<h3>Das ist ein Fall für ein Labor, nicht für Software</h3><p>Klicken, keine Erkennung, 0 MB oder ständige Verbindungsabbrüche sind physische Defekte. Jede Datenrettungssoftware kann sie verschlimmern. Benutzen Sie das Laufwerk nicht mehr und bringen Sie es zu einem professionellen Datenrettungslabor. {_LN}</p><p><a href="/guides/is-my-hard-drive-failing/">Anzeichen für ein defektes Laufwerk →</a></p>'
}};
function upd(){{var d=(document.querySelector('[name=dev]:checked')||{{}}).value,s=(document.querySelector('[name=sym]:checked')||{{}}).value,o=document.getElementById('ans');
 if(!d||!s){{return}}
 if(s==='phys'){{o.innerHTML=A.phys;return}}
 var k=d==='card'?'card':(d==='usb'||d==='hdd')?'hdd':d;
 o.innerHTML=(s==='raw'?A.raw:'')+A[k];}}
document.querySelectorAll('#ch input').forEach(function(i){{i.addEventListener('change',upd)}});
}})();
</script>
""")

# ================================================================ DOWNLOAD  (English original: 2026-12-21)
def _rel(x):
    return RELEASED.get(x, x)


PAGES["/download/"] = dict(src="2026-12-21",
    title="Data Clinic Recovery Software für Windows herunterladen",
    desc="Data Clinic Recovery for Hard Drives und das kostenlose Recovery for Memory Cards: signierte Installer für Windows 10 und 11, Prüfsummen, Installationshilfe.",
    crumbs=[("/", T["home"]), ("/download/", "Downloads")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Downloads</h1>
<p class="intro">Alle vier Installer sind von Data Clinic Ltd digital signiert. Windows 10 oder 11, 64 Bit.</p>{NOT_WINDOWS}</div></section>
<section class="tight"><div class="wrap">
<div class="dlrow">
<div class="dlbox"><h2>Recovery for Hard Drives</h2>
<p>Festplatten, SSDs und USB-Sticks. Scan und Vorschau kostenlos; eine Lizenz zum Speichern der wiederhergestellten Dateien.</p>
<p class="meta">Version {H['version']} · {_rel(H['released'])} · {H['size'].replace('.', ',')} · benötigt Administratorrechte</p>
{dl_hdd("Download " + H['version'])}
<p class="meta">SHA-256: <code>{H['sha256']}</code></p>
<p class="small"><a href="/hard-drive-recovery-software/">Produktdetails</a> · Neu in dieser Version: {WHATSNEW}</p></div>
<div class="dlbox"><h2>Recovery for Memory Cards</h2>
<p>SD- und microSD-Karten. Komplett kostenlos.</p>
<p class="meta">Version {CARD['version']} · {_rel(CARD['released'])} · {CARD['size']}</p>
{dl_card("Download " + CARD['version'])}
<p class="meta">SHA-256: <code>{CARD['sha256']}</code></p>
<p class="small"><a href="/memory-card-recovery-software/">Produktdetails</a></p></div>
<div class="dlbox"><h2>Drive Health Check</h2>
<p>Prüft den Zustand jedes Laufwerks und erklärt ihn in klaren Worten. Komplett kostenlos. Schreibt nie auf ein Laufwerk.</p>
<p class="meta">Version {HEALTH['version']} · {_rel(HEALTH['released'])} · {HEALTH['size'].replace('.', ',')} · fragt nach Administratorrechten</p>
{dl_health("Download " + HEALTH['version'])}
<p class="meta">SHA-256: <code>{HEALTH['sha256']}</code></p>
<p class="small"><a href="/drive-health-check/">Produktdetails</a></p></div>
<div class="dlbox"><h2>Photo &amp; Video Repair</h2>
<p>Repariert Fotos und Videos, die sich nicht öffnen lassen. Diagnose und Vorschau kostenlos; zum Speichern brauchen Sie einen Lizenzschlüssel von Data Clinic.</p>
<p class="meta">Version {REPAIR['version']} · {_rel(REPAIR['released'])} · {REPAIR['size'].replace('.', ',')} · keine Administratorrechte nötig</p>
{dl_repair("Download " + REPAIR['version'])}
<p class="meta">SHA-256: <code>{REPAIR['sha256']}</code></p>
<p class="small"><a href="/photo-video-repair/">Produktdetails</a></p></div>
</div>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>Installation</h2>
<ol class="numbered">
<li><b>Installieren Sie das Programm auf einem anderen Laufwerk als dem, das Sie retten wollen.</b> Laden Sie Datenrettungssoftware nie auf das Laufwerk mit den verlorenen Dateien herunter und installieren Sie sie dort nicht – der Installer könnte die Dateien überschreiben.</li>
<li><b>Starten Sie den Installer.</b> Windows fragt nach Ihrer Erlaubnis, weil die Software direkt von Laufwerken liest. Prüfen Sie, dass als verifizierter Herausgeber <b>Data Clinic Ltd</b> angezeigt wird.</li>
<li><b>Wenn Microsoft SmartScreen erscheint</b> („Der Computer wurde durch Windows geschützt“), klicken Sie auf <b>Weitere Informationen</b>, prüfen Sie, dass der Herausgeber Data Clinic Ltd ist, und klicken Sie dann auf <b>Trotzdem ausführen</b>. SmartScreen ist bei neu veröffentlichter Software vorsichtig, egal von wem sie stammt; jede neue Version wird bei Microsoft eingereicht.</li>
<li><b>Updates.</b> Wenn Recovery for Hard Drives mit Internetverbindung startet, meldet es, ob eine neuere Version verfügbar ist. Installieren Sie die neue Version einfach über die alte; Ihr Lizenzschlüssel bleibt erhalten.</li>
</ol>
<p class="small muted">Um einen Download zu prüfen, führen Sie in der Eingabeaufforderung <code>certutil -hashfile &lt;Datei&gt; SHA256</code> aus und vergleichen Sie das Ergebnis mit den Prüfsummen oben.</p>
</div></section>
""")

# ================================================================ SUPPORT  (English original: 2026-12-21)
SUPPORT_FAQ = [
    ("Ich habe eine Lizenz gekauft. Wo ist mein Schlüssel?", f"Er wird direkt nach der Zahlung per E-Mail verschickt, meist innerhalb weniger Minuten. Sehen Sie auch im Spam-Ordner nach. Ist er nach 30 Minuten nicht da, schreiben Sie mit Ihrer Bestellnummer an <a href=\"mailto:{SUPPORT_EMAIL}\">{SUPPORT_EMAIL}</a>."),
    ("Wie gebe ich meinen Lizenzschlüssel ein?", "Öffnen Sie Recovery for Hard Drives und gehen Sie zum Lizenzfenster (im Hilfe-Menü oder beim Schritt zum Speichern der Dateien). Fügen Sie dort den Schlüssel ein und übernehmen Sie ihn. Der Schlüssel wird pro Windows-Benutzer gespeichert; ein anderes Konto auf demselben PC muss ihn also erneut eingeben."),
    ("Meine Jahreslizenz wurde verlängert. Brauche ich einen neuen Schlüssel?", "Nein. Das Programm übernimmt den verlängerten Schlüssel automatisch, sobald es das nächste Mal mit Internetverbindung startet."),
    ("Wie kündige ich eine Jahreslizenz?", f"Nutzen Sie den Link in der E-Mail, die wir vor jeder Verlängerung schicken, oder schreiben Sie an {SUPPORT_EMAIL}. Eine ungewollte Verlängerung erstatten wir vollständig, wenn Sie sich innerhalb von 14 Tagen melden."),
    ("Wie bekomme ich eine Rückerstattung?", "Schreiben Sie mit Ihrer Bestellnummer an <a href=\"mailto:customerservices@dataclinic.co.uk\">customerservices@dataclinic.co.uk</a>. Onelink/Stripe erstattet den Betrag auf Ihre ursprüngliche Zahlungsart, und der Schlüssel wird deaktiviert. Siehe die <a href=\"/legal/refund-policy/\" hreflang=\"en\">Rückerstattungsrichtlinie</a>" + EN_NOTE + "."),
    ("Windows meldet „Der Computer wurde durch Windows geschützt“.", "Das ist Microsoft SmartScreen, das bei neuer Software vorsichtig ist. Klicken Sie auf „Weitere Informationen“, prüfen Sie, dass der Herausgeber Data Clinic Ltd ist, und klicken Sie dann auf „Trotzdem ausführen“."),
    ("Mein Laufwerk erscheint nicht in der Liste.", "Das Laufwerk, von dem Windows läuft, erscheint absichtlich nie. Andere Laufwerke können fehlen, wenn Windows sie gar nicht erkennt – prüfen Sie das in der Datenträgerverwaltung. Ein Laufwerk, das Windows nicht erkennt oder das 0 MB anzeigt, hat meist einen physischen Defekt: Benutzen Sie es nicht mehr. Siehe <a href=\"/guides/is-my-hard-drive-failing/\">Anzeichen für ein defektes Laufwerk</a>."),
    ("Die Software meldet, dass mein Laufwerk defekt ist.", "Benutzen Sie das Laufwerk nicht mehr – jeder weitere Lesezugriff kann die Lage verschlimmern, und Software kann keinen physischen Defekt beheben. Sie können die volle Rückerstattung verlangen. " + LAB_NOTE),
    ("Wie sende ich einen Problembericht?", "Nutzen Sie in Recovery for Hard Drives das Hilfe-Menü. Der Bericht enthält Ihre Beschreibung und das technische Protokoll des Programms; Sie können ihn als Datei speichern und vor dem Senden durchlesen."),
]
PAGES["/support/"] = dict(src="2026-12-21",
    title="Support — Data Clinic Recovery Software",
    desc="Hilfe zu Lizenzschlüssel, Installation, SmartScreen, Rückerstattung und Verlängerung der Data Clinic Software – und so erreichen Sie den Support.",
    schema=[faq_schema(SUPPORT_FAQ)], crumbs=[("/", T["home"]), ("/support/", "Support")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Support</h1>
<p class="intro">Antworten auf häufige Fragen – und ein echtes Team dahinter.</p></div></section>
<section class="tight"><div class="wrap">
<div class="cards">
<div class="card"><div class="ico">✉️</div><h3>Support per E-Mail</h3><p>Schreiben Sie an <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Wenn Sie eine Lizenz gekauft haben, geben Sie bitte Ihre Bestellnummer an. Bürozeiten: Montag bis Freitag, 8 bis 16 Uhr britischer Zeit (GMT/BST).</p></div>
<div class="card"><div class="ico">📥</div><h3>Downloads</h3><p>Aktuelle Versionen, Prüfsummen und Hilfe zur Installation.</p><a href="/download/">Downloads →</a></div>
<div class="card"><div class="ico">📚</div><h3>Ratgeber</h3><p>Schritt-für-Schritt-Hilfe bei gelöschten Dateien, formatierten und RAW-Laufwerken, Mac-Laufwerken und Speicherkarten.</p><a href="/guides/">Ratgeber →</a></div>
</div>
</div></section>
{faq_block(SUPPORT_FAQ, "Häufige Fragen")}
""")

# ================================================================ HDD PRODUCT  (English original: 2026-12-21)
HDD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
             "name": "Data Clinic Recovery for Hard Drives: So funktioniert es",
             "description": "Wie Data Clinic Recovery for Hard Drives zuerst den Zustand des Laufwerks prüft, nach gelöschten und verlorenen Dateien sucht, für jede Datei anzeigt, wie wahrscheinlich sie sich wiederherstellen lässt, sie kostenlos in der Vorschau zeigt und auf einem anderen Laufwerk speichert – und wie der Assistent Ask Rex das für Sie übernehmen kann.",
             "thumbnailUrl": SITE + "/img/recovery-for-hard-drives-video-poster.jpg", "contentUrl": SITE + "/img/recovery-for-hard-drives-how-it-works.mp4",
             "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M38S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
HDD_FAQ = [
    ("Ist der Scan wirklich kostenlos?", "Ja. Laufwerk auswählen, scannen, ein Abbild erstellen, Dateien in der Vorschau ansehen, der Auftragsbericht und der CSV-Export sind kostenlos. Eine Lizenz brauchen Sie erst im letzten Schritt, um die wiederhergestellten Dateien zu speichern."),
    ("Kann diese Software mein Laufwerk beschädigen oder die Lage verschlimmern?", "Nein. Sie öffnet das Laufwerk ausschließlich lesend und schreibt nie darauf, repariert es nicht und formatiert es nicht. Die eine Einschränkung: Wenn ein Laufwerk einen physischen Defekt hat, beansprucht jeder Lesevorgang – mit jeder Software – die defekte Hardware. Deshalb prüft das Programm vor jedem Scan den Zustandsbericht des Laufwerks selbst, hält an und sagt es Ihnen, sobald es Anzeichen eines Defekts erkennt."),
    ("Was ist der Unterschied zwischen Schnellscan und Tiefenscan?", "Ein Schnellscan liest die Dateitabellen des Laufwerks – schnell, mit Namen und Ordnern. Ein Tiefenscan macht zuerst dasselbe, liest dann jeden Sektor und findet Dateien anhand ihres Inhalts, auch nach einer Formatierung. Er findet also immer mindestens das, was ein Schnellscan findet. Dateien, die nur über ihren Inhalt gefunden werden, erhalten nummerierte Namen wie Rescued_0001.jpg und landen in einem Ordner [Found by content]. Auf einem großen Laufwerk dauert ein Tiefenscan Stunden; Sie können ihn jederzeit anhalten und behalten, was bis dahin gefunden wurde."),
    ("Wann sollte ich zuerst ein Abbild des Laufwerks erstellen?", "Immer dann, wenn ein Laufwerk irgendein Anzeichen von Problemen zeigt: Lesefehler, langsame Bereiche oder eine Warnung im Zustandsbericht. Das Programm liest jeden Sektor ein einziges Mal und speichert eine exakte Kopie als Datei auf einem anderen Laufwerk; die Scans arbeiten danach mit der Kopie, sodass das Laufwerk nicht immer wieder gelesen wird. Das Abbild ist kostenlos. Von einem Laufwerk, dessen Zustandsbericht meldet, dass es ausfällt, wird kein Abbild erstellt – das ist ein Fall für ein Labor. Es gibt eine Ausnahme: Wenn der einzige gemeldete Fehler einer NVMe-SSD protokollierte Datenfehler sind, werden Sie gewarnt und können sie trotzdem auf eigenes Risiko scannen oder ein Abbild davon erstellen. Für Festplatten gilt das nie."),
    ("Funktioniert es mit SSDs?", "Es scannt sie, mit einer ehrlichen Einschränkung: Die meisten SSDs löschen gelöschte Daten innerhalb von Minuten selbst endgültig (TRIM), und eine Schnellformatierung löscht auf einer SSD das gesamte Laufwerk. Gelöschte und formatierte Dateien sind deshalb meist für immer verloren. Das Programm prüft jede gelöschte Datei und markiert alle, die das Laufwerk bereits gelöscht hat. Dateien, die durch eine beschädigte Dateitabelle verloren gegangen sind, lassen sich weiterhin finden."),
    ("Liest es Mac-Laufwerke?", "Ja – APFS, HFS+ und HFS, unter Windows, einschließlich Dateien, die auf dem Mac gelöscht wurden, sofern noch eine ältere Kopie der Dateitabelle vorhanden ist (APFS und HFS+). Mit FileVault verschlüsselte Volumes werden erkannt, können aber nicht gelesen werden; APFS-Fusion-Drives brauchen ein Labor. Die Software selbst läuft nur unter Windows."),
    ("Kann es Dateien von dem Laufwerk retten, von dem Windows startet?", "Nein. Zum Schutz dieses Laufwerks erscheint es nie in der Laufwerksliste. Um Dateien davon zu retten, bauen Sie das Laufwerk aus und schließen es an einen anderen Windows-PC an. Dort erscheint es wie jedes andere Laufwerk."),
    (f"Was kann Version {H['version']} nicht?", "Sie kann keine mit BitLocker verschlüsselten Laufwerke lesen, keine dynamischen Windows-Datenträger (übergreifende Volumes oder Stripesetvolumes), keine RAID-Verbunde, die aus ihren einzelnen Laufwerken neu zusammengesetzt werden müssen, und keine ReFS-, Linux- oder FAT16-Dateisysteme. Wiederhergestellte Dateien tragen das Datum des Tages, an dem Sie sie wiederherstellen, nicht ihr ursprüngliches Datum. Der Tiefenscan findet keine RAW-Dateien von Fujifilm, Olympus oder Panasonic. Das Programm braucht bei jedem Start Administratorrechte, und der Lizenzschlüssel wird pro Windows-Benutzer gespeichert."),
    ("Warum lässt sich ein wiederhergestelltes Video manchmal nicht abspielen?", "Videos sind groß, deshalb speichern Laufwerke sie oft in Fragmenten. Ein Tiefenscan findet den Anfang eines Videos, kann verstreute Teile aber nicht immer wieder zusammensetzen – ein wiederhergestelltes Video kann daher unvollständig sein. Das liegt daran, wie Laufwerke Daten speichern; mehr Scannen ändert daran nichts."),
    ("Was sendet Ask Rex über das Internet?", "Ask Rex ist ausgeschaltet, bis Sie es einschalten. Wenn Sie es nutzen, gehen Ihre Eingaben und grundlegende Angaben zum Auftrag (etwa Größe und Zustand des Laufwerks und wie viele Dateien gefunden wurden) über den Server von Data Clinic an Anthropic, den Anbieter des KI-Modells Claude, mit dem Rex arbeitet. Ihre Dateien, deren Inhalt und die Liste der Dateinamen werden nie gesendet; ein Datei- oder Ordnername wird nur gesendet, wenn Sie ihn selbst eintippen. Bitte geben Sie dort keine Passwörter oder persönlichen Daten ein."),
    ("Was sendet die Software über das Internet?", "Anonyme Nutzungszahlen (ab Version 1.1.2), sofern Sie sie nicht in den Einstellungen abschalten (in der EU und im EWR sind sie ausgeschaltet, bis Sie zustimmen): welche Schritte Sie genutzt haben, der Laufwerkstyp und das Ergebnis der Zustandsprüfung, grobe Bereiche, wie viele Dateien gefunden und wiederhergestellt wurden, und Fehlercodes. Niemals Datei- oder Ordnernamen, Dateiinhalte, Laufwerksmodelle oder Seriennummern, Lizenzschlüssel oder irgendetwas, das Sie eingeben. Ansonsten nur, was Sie selbst senden – einen Problembericht über das Hilfe-Menü oder eine Kontaktanfrage aus dem Bildschirm, der einen Laufwerksdefekt meldet –, dazu zwei kleine automatische Prüfungen, wenn das Programm mit Internetverbindung startet: ob eine neuere Version verfügbar ist (nichts über Sie oder Ihre Laufwerke) und, falls ein Lizenzschlüssel eingegeben wurde, Schlüssel und Version, um zu prüfen, ob die Lizenz verlängert oder erstattet wurde. Und, wenn Sie es einschalten, Ask Rex wie oben beschrieben. Den Inhalt Ihrer Dateien sendet sie nie. Siehe die <a href=\"/legal/privacy/\" hreflang=\"en\">Datenschutzerklärung</a>" + EN_NOTE + "."),
    ("Brauche ich eine Internetverbindung?", "Nein. Der Lizenzschlüssel wird auf Ihrem PC geprüft. Online sein müssen Sie nur zum Kaufen – und bei einer Jahreslizenz holt sich das Programm Ihren verlängerten Schlüssel von selbst, wenn es das nächste Mal mit Internetverbindung startet."),
    ("In welchen Sprachen gibt es die Software?", "In 13: Englisch, Spanisch, Deutsch, Französisch, Italienisch, Portugiesisch (Brasilien), Niederländisch, Polnisch, Türkisch, Russisch, Hindi, Japanisch und Chinesisch (vereinfacht). Die Software richtet sich nach der Anzeigesprache von Windows; ändern können Sie die Sprache im Hilfe-Menü. Auftragsberichte sind auf Englisch."),
    ("Mein Laufwerk klickt oder wird nicht erkannt. Hilft mir das Programm?", "Nein – das sind physische Defekte, und jede Software, die Sie auf dem Laufwerk ausführen, kann den Schaden vergrößern. Benutzen Sie das Laufwerk nicht mehr und bringen Sie es zu einem professionellen Datenrettungslabor. " + LAB_NOTE),
]
PAGES["/hard-drive-recovery-software/"] = dict(src="2026-12-21", uk_twin=H["cot_uk"],
    title="Datenrettung Festplatte & SSD: Software für Windows | Data Clinic",
    desc="Gelöschte, formatierte und verlorene Dateien von Festplatten, SSDs und USB-Sticks retten. Scan und Vorschau kostenlos, Ask Rex AI, nur lesend. Ab £39.99.",
    schema=[HDD_APP, HDD_VIDEO, faq_schema(HDD_FAQ)], crumbs=[("/", T["home"]), ("/hard-drive-recovery-software/", "Recovery for Hard Drives")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Windows-Software · Festplatten, SSDs und USB-Sticks</p>
<h1>Data Clinic Recovery for Hard Drives</h1>
<p class="lead">Retten Sie gelöschte und verlorene Dateien von Festplatten, SSDs und USB-Sticks – mit kostenlosem Scan und kostenloser Vorschau. Sie zahlen nie nur dafür, herauszufinden, ob Ihre Dateien noch da sind.</p>
<div class="ctas">{dl_hdd("Kostenlos herunterladen")}<a class="btn ghost" href="/pricing/">Preise ansehen</a></div>
<p class="fine">Windows 10/11, 64 Bit · braucht Administratorrechte · Version {H['version']} · 13 Sprachen, auch Deutsch</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Scan-Ergebnisse mit Vorschau, Filtern und Ordnern" width="1400" height="724" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Scan und Vorschau kostenlos</span><span>Ausschließlich lesend</span><span>Zustandsprüfung vor jedem Scan</span><span>Ask Rex AI</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Was es kann</p><h2>Drei Wege, Ihre Dateien zurückzuholen</h2>
<p class="intro">Das Programm rettet Dateien von externen USB-Laufwerken und USB-Sticks sowie von internen Laufwerken – außer dem, von dem Windows startet.</p></div>
<div class="cards">
<div class="card"><div class="ico">⚡</div><h3>Schnellscan</h3><p>Liest die Dateitabellen des Laufwerks (NTFS, exFAT, FAT32 sowie APFS, HFS+ und HFS vom Mac) und holt jede Art von Datei zurück, die dort noch verzeichnet ist – Dokumente, E-Mails, Fotos, Videos, Projektdateien – mit ursprünglichen Namen und Ordnern, auch Dateien, die bereits aus dem Papierkorb gelöscht wurden.</p></div>
<div class="card"><div class="ico">🔍</div><h3>Tiefenscan</h3><p>Liest zuerst die Dateitabellen, dann das gesamte Laufwerk und erkennt Dateien an ihrem Inhalt – für formatierte Laufwerke und beschädigte Dateitabellen. Er findet immer mindestens das, was ein Schnellscan findet.</p></div>
<div class="card"><div class="ico">🧬</div><h3>Abbild eines angeschlagenen Laufwerks</h3><p>Kopiert ein Laufwerk, das erste Probleme zeigt, einmalig in eine Abbilddatei, damit jeder Scan mit der Kopie arbeitet. Unlesbare Sektoren werden erfasst, unterbrochene Abbilder werden fortgesetzt. Das Abbild ist kostenlos.</p></div>
</div>
<p class="center muted small" style="margin-top:26px">Der Tiefenscan erkennt JPEG, PNG, GIF, TIFF, BMP, WebP, Photoshop, HEIC, RAW von Canon, Nikon, Sony und Adobe DNG, MP4, MOV, AVI, MKV/WebM, WMV, MP3, WAV, FLAC, M4A, WMA, Ogg/Opus, PDF, Word, Excel, PowerPoint, OpenDocument, Outlook PST/OST und MSG, ZIP, RAR, 7-Zip und ISO – und Sie können Signaturen für eigene Dateitypen hinzufügen.</p>
</div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI</p>
<h2>Sagen Sie in Ihren eigenen Worten, was verloren ist</h2>
<p>Neben den normalen Bildschirmen öffnet sich ein Chatfenster. Beschreiben Sie, was Sie zurückhaben möchten, und Rex schlägt einen Plan vor: welcher Scan laufen soll und welche Dateien ausgewählt werden. Ein Teil des Namens genügt – <i>„Laurie Projekt“</i> findet <i>„Laurie's Project File.txt“</i>.</p>
<ul class="ticks">
<li><b>Nichts beginnt, bevor Sie Ja sagen</b> – und bevor Sie zustimmen, zeigt die Dateiliste genau, welche Dateien Rex auswählen würde.</li>
<li><b>Bis zu Ihren gespeicherten Dateien begleitet.</b> Rex sagt Ihnen auf jedem Bildschirm, welche Schaltfläche Sie drücken müssen, und markiert sie mit einem grünen Rahmen. Er drückt selbst nie etwas.</li>
<li><b>Für die Sicherheit sorgt die Software.</b> Ein Laufwerk, das ausfällt, bekommt keinen Plan; von einem Laufwerk mit Warnzeichen wird zuerst ein Abbild erstellt; auf das Laufwerk wird nie geschrieben.</li>
<li><b>Privat von Grund auf.</b> Ausgeschaltet, bis Sie es einschalten. Dateien, Dateiinhalte und die Liste der Dateinamen werden nie gesendet.</li>
</ul>
<p class="note">Kostenlos zum Planen und Scannen, mit einem Tageslimit – zum Wiederherstellen von Dateien brauchen Sie eine Lizenz. Rex arbeitet mit Claude, dem KI-Modell von Anthropic, und ist dort nicht verfügbar, wo der Dienst von Anthropic nicht angeboten wird. Vorschläge einer KI können falsch sein – deshalb prüft die Software jeden Plan und wartet auf Ihr Ja.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Rex schlägt einen Plan für einen gelöschten Ordner vor" width="488" height="882" loading="lazy"></div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">So funktioniert es</p><h2>Vier Schritte. Nur der letzte kostet etwas.</h2></div>
<div class="steps">
<div class="step"><h3>Laufwerk wählen</h3><p>Installieren, Laufwerk anschließen und auswählen. Sein Zustandsbericht wird sofort geprüft; meldet das Laufwerk einen Ausfall, endet es hier (es gibt <a href="#failing-drive">eine Ausnahme für NVMe-SSDs</a>).</p><span class="tag">Kostenlos</span></div>
<div class="step"><h3>Dateien suchen</h3><p>Die Software empfiehlt Ihnen einen Weg – meist einen Schnellscan oder zuerst ein Abbild, wenn das Laufwerk Warnzeichen zeigt. Tiefenscan und Abbild finden Sie unter den weiteren Möglichkeiten.</p><span class="tag">Kostenlos</span></div>
<div class="step"><h3>Dateien auswählen</h3><p>Stöbern Sie mit Miniaturvorschau, Ordnern und Filtern. Dateien, die sich nicht wiederherstellen lassen, sind standardmäßig ausgeblendet.</p><span class="tag">Kostenlos</span></div>
<div class="step"><h3>Dateien speichern</h3><p>Wählen Sie ein anderes Laufwerk als Speicherort. Hier – und nur hier – geben Sie Ihren Lizenzschlüssel ein.</p><span class="tag pay">Lizenz nötig</span></div>
</div>
{how_video("recovery-for-hard-drives", "hdd-how-it-works", 9.2, "In 90 Sekunden erklärt")}
<div class="split" style="margin-top:56px">
<div class="shot"><img src="/img/hdd-01-drive-picker.jpg" alt="Die Laufwerksauswahl zeigt nur Laufwerke, die sich gefahrlos lesen lassen" width="925" height="511" loading="lazy"></div>
<div><h3>Das falsche Laufwerk ist tabu</h3><p class="muted">Die Laufwerksauswahl zeigt nur Laufwerke, die sich gefahrlos lesen lassen. Das Laufwerk, von dem Windows startet, erscheint nie – es kann also nie gescannt oder verändert werden –, und wiederhergestellte Dateien lassen sich nur auf einem anderen Laufwerk speichern. Das Programm erzwingt das, es ist nicht nur ein Rat.</p>
<h3>Kostenlose Extras</h3><p class="muted">Dateidetails und eine schreibgeschützte Hex-Ansicht, ein druckbarer Auftragsbericht (PDF) mit den Zustandsdaten des Laufwerks und der Dateiliste, CSV-Export, die vollständige SMART-Tabelle und gespeicherte Scan-Ergebnisse, die Sie später ohne neuen Scan wieder öffnen können.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Preise</p><h2>Ein Funktionsumfang. Sie wählen, wie lange Sie ihn brauchen.</h2>
<p class="intro">Jede Lizenz enthält alles oben Genannte und schaltet auch <a href="/photo-video-repair/">Photo &amp; Video Repair</a> frei. Ihren Lizenzschlüssel erhalten Sie direkt nach der Zahlung per E-Mail.</p></div>
{price_cards('hdd_page')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Sichere Bezahlung über Stripe. Die Lizenzen werden über Onelink (oder „Link“) verkauft, den Merchant-of-Record-Dienst von Stripe, der Zahlung, Steuern und Belege abwickelt. <a href="/pricing/">Preisdetails und Rückerstattung →</a></p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Ehrlich bei den Grenzen</p><h2>Was keine Software kann</h2></div>
<div class="limits">
<div class="limit"><h3>Überschriebene Daten sind weg</h3><p>Wenn ein Laufwerk den Platz einer gelöschten Datei wiederverwendet hat, kann keine Software sie zurückholen. Diese Software sagt Ihnen das Datei für Datei, statt falsche Hoffnungen zu verkaufen.</p></div>
<div class="limit"><h3>SSDs löschen gelöschte Dateien endgültig</h3><p>Auf einer SSD werden gelöschte Dateien meist innerhalb von Minuten vom Laufwerk selbst endgültig gelöscht (TRIM), und eine Schnellformatierung löscht das gesamte Laufwerk. Die Software markiert solche Dateien als vom Laufwerk gelöscht.</p></div>
<div class="limit"><h3>Verschlüsselung braucht ihre Schlüssel</h3><p>Mit Windows-EFS verschlüsselte Dateien sind ohne den Schlüssel des ursprünglichen Benutzerkontos unlesbar. BitLocker-Laufwerke können nicht gelesen werden. Mit FileVault verschlüsselte Mac-Volumes werden erkannt, können aber nicht gelesen werden.</p></div>
<div class="limit" id="failing-drive"><h3>Ein ausfallendes Laufwerk gehört ins Labor</h3><p>Es klickt, wird nicht erkannt oder sein Zustandsbericht meldet, dass es ausfällt – das ist ein Fall für ein professionelles Labor, nicht für Software. Die Software sagt das und hält an. Es gibt eine Ausnahme: Wenn der einzige gemeldete Fehler einer NVMe-SSD protokollierte Datenfehler sind, werden Sie gewarnt und können sie trotzdem auf eigenes Risiko scannen oder ein Abbild davon erstellen. Für Festplatten gilt das nie. <a href="/guides/is-my-hard-drive-failing/">Anzeichen für ein ausfallendes Laufwerk →</a></p></div>
</div>
</div></section>

<section><div class="wrap center">
<p class="eyebrow blue">Neu</p><h2>Version {H['version']} · {_rel(H['released'])}</h2>
<p class="intro">{WHATSNEW}</p>
<p><a href="/download/">Download-Seite, Prüfsummen und Hilfe zur Installation →</a></p>
</div></section>
{faq_block(HDD_FAQ, "Häufige Fragen")}
{band("Sehen, was sich retten lässt – bevor Sie zahlen", f"Kostenloser Download für Windows 10 und 11. Version {H['version']}.", dl_hdd("Kostenlos herunterladen"))}
""")

# ================================================================ CARD PRODUCT  (English original: 2026-12-21)
CARD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
              "name": "Data Clinic Memory Card Recovery: So funktioniert es",
              "description": "Wie das kostenlose Data Clinic Memory Card Recovery eine SD- oder microSD-Karte scannt, gelöschte Fotos mit Miniaturansichten zeigt, sie in der Vorschau öffnet, in einem Ordner auf Ihrem PC speichert und Sie warnt, wenn die Karte einen physischen Defekt hat.",
              "thumbnailUrl": SITE + "/img/memory-card-recovery-video-poster.jpg", "contentUrl": SITE + "/img/memory-card-recovery-how-it-works.mp4",
              "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M6S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
CARD_FAQ = [
    ("Ist es wirklich kostenlos?", "Ja – keine Testversion, keine Zusatzangebote in der App, keine Registrierung."),
    ("Mit welchen Karten funktioniert es?", "Mit SD- und microSD-Speicherkarten, die mit FAT32 oder exFAT formatiert sind – so sind praktisch alle Karten aus Kameras, Drohnen und Smartphones formatiert. Schließen Sie die Karte über ein Kartenlesegerät an."),
    ("Funktioniert es mit einem USB-Stick, einer Festplatte oder einer SSD?", "Nein – es ist nur für Speicherkarten gemacht und zeigt die Laufwerke Ihres PCs gar nicht erst an. Für USB-Sticks, Festplatten und SSDs nutzen Sie <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a> (dort lässt sich auch eine Karte in einem USB-Kartenlesegerät scannen)."),
    ("Welche Dateitypen kann es wiederherstellen?", "Ein Schnellscan stellt jede Art gelöschter Datei wieder her, die in der Dateitabelle der Karte noch verzeichnet ist, mit ursprünglichem Namen und Ordner. Ein Tiefenscan – für formatierte Karten und beschädigte Dateitabellen – erkennt 17 Formate: JPEG, PNG, GIF, TIFF, HEIC, CR2, CR3, NEF, ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF und Word (.docx). Ergebnisse des Tiefenscans kommen ohne ihre ursprünglichen Namen zurück."),
    ("Einige meiner Fotos sind als beschädigt markiert. Warum?", "Jedes Foto, das ein Tiefenscan findet, wird von Anfang bis Ende geprüft. Beschädigte Fotos werden als beschädigt markiert und so angezeigt, wie sie tatsächlich gespeichert werden – nie als saubere Miniaturansicht. Wenn viele Fotos auf einer Karte beschädigt sind, ist womöglich die Karte selbst defekt; die App sagt Ihnen dann, dass Sie sie nicht mehr benutzen sollen."),
    ("Gibt es eine Mac-Version?", "Noch nicht – es läuft unter Windows 10 und 11 (64 Bit)."),
    ("Warum zeigt Windows beim Start eine Warnung?", "Das ist Microsoft SmartScreen, das bei neu veröffentlichter Software vorsichtig ist, ganz gleich, von wem sie stammt. Das Installationsprogramm ist von Data Clinic Ltd digital signiert: Klicken Sie auf „Weitere Informationen“, prüfen Sie, dass als Herausgeber Data Clinic Ltd angegeben ist, und klicken Sie dann auf „Trotzdem ausführen“."),
    ("Meine Karte zeigt 0 MB an oder wird nicht erkannt.", "Das ist meist ein physischer Defekt, den keine Software beheben kann – und weitere Programme auszuprobieren kann es verschlimmern. Benutzen Sie die Karte nicht mehr. " + LAB_NOTE),
]
PAGES["/memory-card-recovery-software/"] = dict(src="2026-12-21", uk_twin=CARD["cot_uk"],
    title="SD-Karte wiederherstellen kostenlos: Windows-Software | Data Clinic",
    desc="Kostenlose Software, um gelöschte und formatierte Fotos und Videos von SD- und microSD-Karten zu retten. Nur lesend, ohne Registrierung. Windows 10/11.",
    schema=[CARD_APP, CARD_VIDEO, faq_schema(CARD_FAQ)], crumbs=[("/", T["home"]), ("/memory-card-recovery-software/", "Recovery for Memory Cards")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Kostenlose Windows-Software · SD- und microSD-Karten</p>
<h1>Data Clinic Recovery for Memory Cards</h1>
<p class="lead">Fotos oder Videos auf einer Speicherkarte verloren? Ein kostenloses Programm von den Ingenieuren von Data Clinic für SD- und microSD-Karten aus Kameras, Drohnen und Smartphones. Ohne Registrierung, ohne Haken.</p>
<div class="ctas">{dl_card(f"Kostenlos herunterladen – {CARD['size']}")}<a class="btn ghost" href="/guides/recover-deleted-photos-sd-card/">So nutzen Sie es</a></div>
<p class="fine">Windows 10/11, 64 Bit · Version {CARD['version']} · signiert von Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/mc-device-picker.jpg" alt="Wählen Sie die Speicherkarte zum Scannen: Das Programm zeigt nur Wechselkarten an und verändert sie nie" width="980" height="380" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>100 % kostenlos</span><span>Ohne Registrierung</span><span>Ausschließlich lesend</span><span>Jedes Foto auf Schäden geprüft</span></div></div>

<section><div class="wrap">
<div class="center"><h2>Drei einfache Schritte</h2></div>
<div class="steps three">
<div class="step"><h3>Karte anschließen</h3><p>Nutzen Sie ein Kartenlesegerät an Ihrem Windows-PC. Es erscheinen nur Wechselkarten – die Laufwerke Ihres PCs werden nie angerührt.</p></div>
<div class="step"><h3>Scannen</h3><p>Ein <b>Schnellscan</b> findet kürzlich gelöschte Dateien mit ihren Namen; ein <b>Tiefenscan</b> findet Fotos und Videos auf einer formatierten Karte oder einer Karte mit beschädigter Dateitabelle.</p></div>
<div class="step"><h3>Speichern</h3><p>Sehen Sie sich das Gefundene in der Vorschau an und speichern Sie es auf einem anderen Laufwerk – nie zurück auf die Karte.</p></div>
</div>
{how_video("memory-card-recovery", "card-how-it-works", 6.1, "In einer Minute erklärt")}
</div></section>

<section class="alt"><div class="wrap split">
<div>
<h2>Ehrlich bei dem, was es findet</h2>
<ul class="ticks">
<li><b>Jedes Foto von Anfang bis Ende geprüft.</b> Beschädigte Fotos werden als beschädigt markiert und so angezeigt, wie sie tatsächlich gespeichert werden – nie als saubere Miniaturansicht.</li>
<li><b>Warnt Sie vor einer defekten Karte.</b> Wenn viele Fotos auf einer Karte beschädigt sind, sagt Ihnen die App, dass die Karte selbst defekt sein könnte und Sie sie nicht mehr benutzen sollen.</li>
<li><b>Nur lesend.</b> Es schreibt nie auf die gescannte Karte, repariert sie nicht und formatiert sie nicht.</li>
</ul>
<h3>Der Tiefenscan erkennt 17 Formate</h3>
<p class="muted">Fotos: JPEG, PNG, GIF, TIFF, HEIC · RAW: Canon CR2 und CR3, Nikon NEF, Sony ARW, Adobe DNG · Video: MP4, MOV, AVI · Audio: MP3, WAV · Dokumente: PDF, Word (.docx).</p>
</div>
<div>
<div class="limits one">
<div class="limit"><h3>Überschriebene Fotos sind weg</h3><p>Benutzen Sie die Karte sofort nicht mehr – jedes neue Foto kann eines überschreiben, das Sie retten möchten.</p></div>
<div class="limit"><h3>Der Tiefenscan findet keine Namen</h3><p>Dateien, die ein Tiefenscan findet, kommen ohne ihre ursprünglichen Namen und Ordner zurück, und fragmentierte Videos können unvollständig sein.</p></div>
<div class="limit"><h3>Ein physischer Defekt gehört ins Labor</h3><p>Eine Karte, die 0 MB anzeigt, nicht erkannt wird oder ständig Fehler meldet, hat einen Hardwaredefekt – das kann keine Software beheben.</p></div>
</div>
</div>
</div></section>

<section><div class="wrap center">
<h2>Dateien auf einer Festplatte, SSD oder einem USB-Stick?</h2>
<p class="intro">Auf USB-Sticks liegen viele Dateitypen, nach denen das Programm für Speicherkarten nicht sucht – Tabellen, Präsentationen, Archive. Nutzen Sie stattdessen <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>: Scan und Vorschau sind kostenlos.</p>
<p class="intro">Das Video auf der Karte lässt sich nicht abspielen, nachdem Kamera, Dashcam oder Drohne der Strom ausgegangen ist? <a href="/guides/repair-corrupted-mp4-video/">So reparieren Sie ein beschädigtes MP4- oder MOV-Video →</a></p>
<p class="intro">Wiederhergestellte Fotos sind halb grau oder lassen sich nicht öffnen? <a href="/guides/jpeg-photo-wont-open/">So reparieren Sie ein JPEG-Foto →</a> · <a href="/guides/raw-photo-wont-open/">RAW-Datei lässt sich nicht öffnen →</a> · <a href="/guides/recovered-photos-wont-open/">Wiederhergestellte Fotos lassen sich nicht öffnen →</a></p>
<p class="muted small">Neu in {CARD['version']} ({_rel(CARD['released'])}): Beim Stoppen eines Tiefenscans konnten die bis dahin gefundenen Dateien verloren gehen; sie bleiben jetzt erhalten und werden aufgelistet. Vorschaubilder aus einem früheren Scan konnten weiter laden und den nächsten Scan verlangsamen; das ist behoben. Beim Melden eines Problems (im Hilfe-Menü) gibt es jetzt Gründe zum Ankreuzen und eine Erklärung, wann die Ursache meist bei den Daten auf der Karte liegt und nicht am Programm.</p>
<p class="muted small">Version 1.1.0 (28.10.2026): nur noch Speicherkarten (USB-Sticks übernimmt Recovery for Hard Drives); der Tiefenscan prüft jedes Foto von Anfang bis Ende und markiert beschädigte ehrlich; neuer Ergebnisbildschirm mit Filtern und Tipps.</p>
</div></section>
{faq_block(CARD_FAQ, "Häufige Fragen")}
{band("Holen Sie Ihre Fotos zurück – kostenlos", "Windows 10 und 11, 64 Bit. Ohne Registrierung.", dl_card("Kostenlos herunterladen"))}
""")

# ================================================================ LICENCE page (after payment) (English original: 2026-12-21)
# Swapped into the English /licence/ body (pages.LICENCE_BODY); build.py fails if an English string disappears.
LICENCE_TITLE = "Vielen Dank für Ihre Bestellung — Data Clinic Recovery for Hard Drives"
LICENCE_DESC = "Ihr Lizenzschlüssel für Data Clinic Recovery for Hard Drives."
LICENCE_REPL = [
    ("<h1>Thank you for your order</h1>", "<h1>Vielen Dank für Ihre Bestellung</h1>"),
    ('<p class="intro">Your key is on its way…</p>', '<p class="intro">Ihr Schlüssel ist unterwegs…</p>'),
    ('<p class="intro">Your licence key:</p>', '<p class="intro">Ihr Lizenzschlüssel:</p>'),
    ('id="ty-copy">Copy licence key</button>', 'id="ty-copy">Lizenzschlüssel kopieren</button>'),
    ('<p id="ty-how">Open Data Clinic Recovery for Hard Drives, choose <b>Help → Licence…</b> (or enter it on the <b>Save files</b> step), paste the key and press <b>Apply key</b>. We\'ve also emailed it to you.</p>',
     '<p id="ty-how">Öffnen Sie Data Clinic Recovery for Hard Drives, gehen Sie zum Lizenzfenster (im <b>Hilfe</b>-Menü oder beim Schritt zum <b>Speichern der Dateien</b>), fügen Sie den Schlüssel ein und übernehmen Sie ihn. Wir haben ihn Ihnen außerdem per E-Mail geschickt.</p>'),
    ('<p class="intro">Your key is in your email.</p>', '<p class="intro">Ihr Schlüssel ist in Ihrem E-Mail-Postfach.</p>'),
    ("Your key will arrive by email within a few minutes. If it hasn't come in 30 minutes, contact",
     "Ihr Schlüssel kommt in wenigen Minuten per E-Mail. Ist er nach 30 Minuten noch nicht da, schreiben Sie an"),
    ('Download Data Clinic Recovery for Hard Drives</a>', 'Data Clinic Recovery for Hard Drives herunterladen</a>'),
    ("Bought a licence for Mac? Mac keys start DCHM- and work in the Mac programs only; your licence email has the Mac download link.",
     "Eine Lizenz für Mac gekauft? Mac-Schlüssel beginnen mit DCHM- und funktionieren nur in den Mac-Programmen; der Download-Link für Mac steht in Ihrer Lizenz-E-Mail."),
    ("TYPES={personal_28d:'Personal licence (28 days)',personal_1y:'Personal licence (1 year)',business_1y:'Business licence (1 year)'}",
     "TYPES={personal_28d:'Privatlizenz (28 Tage)',personal_1y:'Privatlizenz (1 Jahr)',business_1y:'Business-Lizenz (1 Jahr)'}"),
    ("var mo=['January','February','March','April','May','June','July','August','September','October','November','December'];return (+m[3])+' '+mo[+m[2]-1]+' '+m[1]",
     "var mo=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];return (+m[3])+'. '+mo[+m[2]-1]+' '+m[1]"),
    # " (" → " für Mac (": "Privatlizenz für Mac (1 Jahr)", "Business-Lizenz für Mac (1 Jahr)" (a 'lizenz' replace would miss "Business-Lizenz").
    ("TYPES[t].replace('licence','licence for Mac'):'Licence for Mac'", "TYPES[t].replace(' (',' für Mac ('):'Lizenz für Mac'"),
    ("'Open the Data Clinic program on your Mac and paste the key where it asks for your licence key. Mac keys work in the Mac programs only. We’ve also emailed it to you, with the Mac download link.'",
     "'Öffnen Sie das Data-Clinic-Programm auf Ihrem Mac und fügen Sie den Schlüssel dort ein, wo nach Ihrem Lizenzschlüssel gefragt wird. Mac-Schlüssel funktionieren nur in den Mac-Programmen. Wir haben ihn Ihnen außerdem per E-Mail geschickt, zusammen mit dem Download-Link für Mac.'"),
    ("'Renews automatically on '+fmt(j.renews)):'Renews automatically each year.'", "'Verlängert sich automatisch am '+fmt(j.renews)):'Verlängert sich automatisch jedes Jahr.'"),
    ("'Valid until '+fmt(j.expires)+' (does not renew)'", "'Gültig bis '+fmt(j.expires)+' (verlängert sich nicht)'"),
    ("b.textContent='Copied ✓'", "b.textContent='Kopiert ✓'"),
]

# ================================================================ GUIDES (English original: 2026-12-21)
# Translated from the English guides as they stood on 2026-12-21 ("src"). Same slugs as guides.py.
G_LAB = (f'Das eigene Labor von Data Clinic befindet sich in Großbritannien (<a href="{CO_UK}/">dataclinic.co.uk</a>); '
         'in anderen Ländern wählen Sie ein professionelles Datenrettungslabor in Ihrer Nähe.')

G_STOP = ('<div class="callout warn"><b>Hören Sie auf, wenn das Laufwerk physisch defekt ist.</b> Wenn es klickt, schleift oder piept, '
          'wenn Windows es nicht erkennt oder mit 0 MB anzeigt oder wenn es sich immer wieder trennt, hat es einen Hardwarefehler. '
          'Jede Software kann die Lage dann verschlimmern — <a href="/guides/is-my-hard-drive-failing/">lesen Sie zuerst dies</a>.</div>')

G_STEPS = """<ol class="numbered">
<li><b>Herunterladen und installieren:</b> Installieren Sie <a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> auf einem <i>anderen</i> Laufwerk als dem, das Sie retten möchten.</li>
<li><b>Laufwerk wählen.</b> Schließen Sie das Laufwerk an und wählen Sie es in der Liste aus. Das Programm liest sofort den Zustandsbericht des Laufwerks; meldet das Laufwerk einen Defekt, hält es dort an (es gibt <a href="/hard-drive-recovery-software/#failing-drive">eine Ausnahme bei NVMe-SSDs</a>).</li>
<li><b>Dateien suchen.</b> {scan}</li>
<li><b>Dateien auswählen.</b> Sehen Sie die Ergebnisse mit Vorschau, Ordnern und Filtern durch und haken Sie an, was Sie brauchen. Bei jeder Datei steht, ob sie sich wirklich wiederherstellen lässt. Scannen und Vorschau sind kostenlos.</li>
<li><b>Dateien speichern</b> – auf einem anderen Laufwerk. Nur für diesen Schritt brauchen Sie eine Lizenz.</li>
</ol>"""

GUIDES = [
# ------------------------------------------------------------------ Papierkorb
dict(slug="recover-deleted-files-recycle-bin", product="hdd", src="2026-12-21", published="2026-12-21",
 title="Papierkorb geleert? Dateien wiederherstellen (auch Umschalt+Entf)",
 h1="Dateien aus dem geleerten Papierkorb oder nach Umschalt+Entf wiederherstellen",
 desc="Papierkorb geleert oder Umschalt+Entf gedrückt? Was Sie zuerst prüfen, warum das Laufwerk ruhen muss und wie Sie Dateien unter Windows retten – mit ehrlichen Grenzen.",
 answer="Wenn Sie den Papierkorb leeren oder Umschalt+Entf drücken, wird die Datei auf einer Festplatte nicht sofort gelöscht: Windows markiert den Platz nur als frei, und die Datei bleibt erhalten, bis etwas Neues darüber geschrieben wird. Benutzen Sie das Laufwerk nicht mehr, prüfen Sie die unten genannten Sicherungen und scannen Sie das Laufwerk dann mit einer Datenrettungssoftware von einem anderen Computer oder Laufwerk aus. Bei einer SSD sieht die ehrliche Antwort anders aus – siehe die Grenzen.",
 body=f"""
<h2>Zuerst: Prüfen Sie die Stellen, an denen Windows Kopien aufbewahrt</h2>
<ul>
<li><b>Der Papierkorb selbst</b>, falls Sie ihn noch nicht geleert haben: Klicken Sie mit der rechten Maustaste auf die Datei und wählen Sie <i>Wiederherstellen</i>.</li>
<li><b>OneDrive, Google Drive oder Dropbox</b>: Jeder Dienst hat auf seiner Website einen eigenen Papierkorb bzw. eine Ansicht gelöschter Dateien und bewahrt Dateien meist 30 Tage oder länger auf.</li>
<li><b>Dateiversionsverlauf oder ein Sicherungslaufwerk</b>: Klicken Sie mit der rechten Maustaste auf den Ordner, in dem die Datei lag, und wählen Sie <i>Eigenschaften → Vorgängerversionen</i>.</li>
</ul>

<h2>Dann: Schreiben Sie nichts mehr auf das Laufwerk</h2>
<p>Jede Datei, die Sie speichern, herunterladen oder installieren, kann genau dort landen, wo Ihre gelöschte Datei noch liegt. Installieren Sie die Datenrettungssoftware nicht auf diesem Laufwerk und speichern Sie wiederhergestellte Dateien nicht darauf zurück.</p>
<div class="callout"><b>Lag die Datei auf Laufwerk C:?</b> Recovery for Hard Drives scannt nie das Laufwerk, von dem Windows gerade läuft – das ständige Lesen und Schreiben darauf würde Ihre Dateien gefährden. Fahren Sie den Computer herunter, bauen Sie das Laufwerk aus und schließen Sie es über einen USB-Adapter an einen anderen Windows-PC an, wo es sicher gescannt werden kann. Ist das nicht praktikabel, bitten Sie jemanden, der sich damit auskennt, oder einen Fachbetrieb.</div>

<h2>Dateien mit Recovery for Hard Drives wiederherstellen</h2>
{G_STEPS.format(scan="Starten Sie einen <b>Schnellscan</b>. Er liest die Dateitabellen des Laufwerks und listet gelöschte Dateien mit ihren ursprünglichen Namen und Ordnern auf – auch Dateien, die auf NTFS-, exFAT- und FAT32-Laufwerken aus dem Papierkorb entfernt wurden. Fehlt das Gesuchte, versuchen Sie einen <b>Tiefenscan</b> (unter den weiteren Scan-Möglichkeiten), der Dateien auch anhand ihres Inhalts findet.")}
<p>Sie wissen nicht, wo Sie suchen sollen? Schalten Sie <b>Ask Rex AI</b> ein und beschreiben Sie, was fehlt – <i>„den Ordner Buchhaltung 2025, den ich gestern gelöscht habe“</i>. Rex schlägt einen Plan vor, und nichts startet, bevor Sie zustimmen.</p>
<p>Sie haben schon ein anderes Programm wie Recuva ausprobiert und nichts gefunden? <a href="/guides/recuva-not-finding-files/">Warum ein Scan leer bleibt und wann ein zweites Programm helfen kann →</a></p>

<h2>Ehrliche Grenzen</h2>
<ul>
<li><b>Überschriebene Dateien sind verloren.</b> Wurden neue Daten über eine gelöschte Datei geschrieben, kann keine Software sie zurückholen. Das Programm kennzeichnet solche Dateien, statt etwas vorzutäuschen.</li>
<li><b>SSDs löschen gelöschte Dateien meist innerhalb von Minuten endgültig.</b> Die meisten Laptops haben heute SSDs, die gelöschte Daten selbst bereinigen (TRIM). Das Programm prüft das und kennzeichnet diese Dateien als „vom Laufwerk gelöscht“. <a href="/guides/ssd-deleted-files-trim/">Warum SSDs anders sind →</a></li>
<li><b>Wiederhergestellte Dateien tragen das heutige Datum</b>, nicht ihr ursprüngliches.</li>
</ul>
""",
 faq=[("Löscht Umschalt+Entf eine Datei endgültig?", "Es umgeht den Papierkorb, aber auf einer Festplatte bleiben die Daten, wo sie waren, bis sie überschrieben werden – deshalb lassen sie sich oft wiederherstellen. Auf einer SSD löscht das Laufwerk sie meist innerhalb von Minuten selbst."),
      ("Wie viel Zeit habe ich, um eine gelöschte Datei wiederherzustellen?", "Auf einer Festplatte so lange, bis etwas sie überschreibt – das können auf einem viel genutzten Systemlaufwerk Minuten sein oder Monate auf einer externen Festplatte, die Sie nicht benutzen. Benutzen Sie das Laufwerk nicht mehr, sobald Sie den Verlust bemerken."),
      ("Kann ich gelöschte Dateien ohne Software wiederherstellen?", "Nur aus einer Kopie: dem Papierkorb, dem Ordner für gelöschte Dateien eines Cloud-Dienstes, dem Dateiversionsverlauf oder einer anderen Sicherung. Sind diese leer, brauchen Sie eine Datenrettungssoftware."),
      ("Ist der Scan kostenlos?", "Ja. Scannen und Vorschau sind kostenlos; eine Lizenz brauchen Sie nur, um die wiederhergestellten Dateien zu speichern.")]),
# ------------------------------------------------------------------ RAW
dict(slug="drive-shows-raw", product="hdd", src="2026-12-21", published="2026-12-21",
 title="Festplatte RAW? Daten retten, ohne zu formatieren",
 h1="Laufwerk als RAW angezeigt? So retten Sie Ihre Dateien ohne Formatieren",
 desc="Festplatte in der Datenträgerverwaltung als RAW, Windows will formatieren? Warum das passiert, was Sie lassen sollten und wie Sie die Dateien sicher kopieren.",
 answer="Ein Laufwerk erscheint als RAW, wenn Windows sein Dateisystem nicht erkennt – meist weil das Dateisystem beschädigt ist, das Laufwerk während eines Schreibvorgangs getrennt wurde oder es in einem Format vorliegt, das Windows nicht liest (etwa ein Mac-Laufwerk). Die Dateien sind in der Regel noch da. Formatieren Sie es nicht und führen Sie kein CHKDSK aus; scannen Sie es mit einer Datenrettungssoftware und kopieren Sie die Dateien auf ein anderes Laufwerk.",
 body=f"""
<h2>Warum Laufwerke zu RAW werden</h2>
<ul>
<li><b>Beschädigtes Dateisystem</b> – oft nachdem das Laufwerk ohne „Hardware sicher entfernen“ abgezogen wurde oder nach einem Stromausfall.</li>
<li><b>Ein am Mac formatiertes Laufwerk</b> (APFS oder HFS+) an einem Windows-PC. Windows zeigt es als RAW oder unlesbar an – das Laufwerk ist in Ordnung. <a href="/guides/read-mac-drive-on-windows/">Mac-Laufwerk unter Windows lesen →</a></li>
<li><b>Ein defektes Laufwerk</b>, das seine eigene Dateitabelle nicht mehr lesen kann. Ist es langsam, klickt es oder trennt es sich, liegt es daran.</li>
</ul>
{G_STOP}

<h2>Was Sie nicht tun sollten</h2>
<ul>
<li><b>Klicken Sie nicht auf „Datenträger formatieren“</b>, wenn Windows es anbietet.</li>
<li><b>Führen Sie kein CHKDSK aus.</b> Windows schlägt es eventuell vor, und manchmal „repariert“ es ein beschädigtes Dateisystem, indem es die Teile verwirft, die es nicht versteht – auch Ihre Dateien.</li>
<li><b>Initialisieren oder partitionieren Sie das Laufwerk nicht neu</b> in der Datenträgerverwaltung.</li>
</ul>

<h2>Dateien wiederherstellen</h2>
{G_STEPS.format(scan="Beginnen Sie mit dem empfohlenen Scan. Ein <b>Schnellscan</b> kann Dateitabellen lesen, mit denen Windows nichts mehr anfangen kann – auch APFS, HFS+ und HFS vom Mac – und listet die Dateien mit Namen und Ordnern auf. Ist die Dateitabelle zu stark beschädigt, liest ein <b>Tiefenscan</b> das ganze Laufwerk und findet Dateien anhand ihres Inhalts.")}
<p>Sobald Ihre Dateien sicher kopiert sind, können Sie das Laufwerk formatieren und wieder benutzen – sofern sein Zustandsbericht gut ist.</p>

<h2>Ehrliche Grenzen</h2>
<ul><li>Ist das Laufwerk RAW, weil es defekt ist, ist Software das falsche Werkzeug – das Laufwerk gehört in ein Labor. {G_LAB}</li>
<li>Auch mit BitLocker verschlüsselte Laufwerke können als RAW erscheinen; Recovery for Hard Drives kann BitLocker nicht lesen.</li></ul>
""",
 faq=[("Kann ich ein RAW-Laufwerk ohne Datenverlust reparieren?", "Kopieren Sie zuerst die Dateien mit einer Datenrettungssoftware herunter und formatieren Sie das Laufwerk danach. Wer es direkt „reparieren“ will, riskiert die Dateien."),
      ("Repariert CHKDSK ein RAW-Laufwerk?", "Meist meldet es, dass es auf RAW-Laufwerken nicht ausgeführt werden kann. Läuft es doch auf einem beschädigten Laufwerk, kann es löschen, was es nicht zuordnen kann – benutzen Sie es also nicht, bevor Ihre Dateien in Sicherheit sind."),
      ("Meine externe Festplatte ist unter Windows RAW, funktioniert aber am Mac.", "Dann ist sie für den Mac formatiert. Windows kann APFS und HFS+ nicht lesen, Recovery for Hard Drives aber schon – und es kann die Dateien auf ein Windows-Laufwerk kopieren.")]),
# ------------------------------------------------------------------ externe Festplatte
dict(slug="recover-deleted-files-external-hard-drive", product="hdd", src="2026-12-21", published="2026-12-21",
 title="Externe Festplatte: gelöschte Dateien wiederherstellen",
 h1="Gelöschte Dateien von einer externen Festplatte wiederherstellen",
 desc="Dateien von externer Festplatte oder USB-Laufwerk gelöscht? Wo sie noch sein können, warum das Laufwerk ruhen muss und wie Sie sie unter Windows retten.",
 answer="Von einer externen Festplatte gelöschte Dateien sind meist noch darauf, bis sie überschrieben werden – und externe Laufwerke lassen sich oft gut retten, weil sie seltener benutzt werden als das Hauptlaufwerk. Kopieren Sie nichts mehr darauf, prüfen Sie den Papierkorb und scannen Sie das Laufwerk dann mit einer Datenrettungssoftware.",
 body=f"""
<h2>Prüfen Sie zuerst den Papierkorb – je nach Laufwerk</h2>
<p>Windows behandelt externe <b>Festplatten</b> wie interne: Normal gelöschte Dateien landen im Papierkorb, also schauen Sie dort zuerst nach. Dateien, die von einem <b>USB-Stick</b> gelöscht werden, umgehen den Papierkorb und sind sofort weg. In beiden Fällen umgeht Umschalt+Entf den Papierkorb.</p>

<h2>Benutzen Sie das Laufwerk nicht mehr</h2>
<p>Speichern, kopieren oder laden Sie nichts darauf. Lassen Sie es abgesteckt, bis Sie scannen können, und speichern Sie wiederhergestellte Dateien auf einem anderen Laufwerk.</p>
{G_STOP}

<h2>Dateien wiederherstellen</h2>
{G_STEPS.format(scan="Starten Sie einen <b>Schnellscan</b>: Er listet gelöschte Dateien auf, die in der Dateitabelle des Laufwerks noch verzeichnet sind, mit Namen und Ordnern. Fehlt etwas, durchsucht ein <b>Tiefenscan</b> zusätzlich das ganze Laufwerk nach Dateiinhalten. Zeigt das Laufwerk Warnzeichen, schlägt das Programm vor, <b>zuerst ein Abbild zu erstellen</b> – es also einmal in eine Datei zu kopieren –, damit ein schwaches Laufwerk nicht immer wieder gelesen wird.")}

<h2>Externe SSDs sind anders</h2>
<p>Tragbare SSDs löschen gelöschte Dateien oft innerhalb von Minuten selbst endgültig (TRIM). Das Programm prüft jede gelöschte Datei und kennzeichnet die, die das Laufwerk bereits gelöscht hat. <a href="/guides/ssd-deleted-files-trim/">Mehr zu SSDs →</a></p>

<h2>Ehrliche Grenzen</h2>
<ul><li>Überschriebene Dateien kann niemand wiederherstellen.</li>
<li>Ein Laufwerk, das klickt, nicht erkannt wird oder sich trennt, gehört in ein Labor. {G_LAB}</li></ul>
""",
 faq=[("Landen von einer externen Festplatte gelöschte Dateien im Papierkorb?", "Bei einer externen Festplatte meist ja. Bei einem USB-Stick nicht – dort sind sie sofort gelöscht."),
      ("Kann ich Dateien von einer heruntergefallenen externen Festplatte retten?", "Wenn sie jetzt klickt, nicht erkannt wird oder ungewöhnliche Geräusche macht, benutzen Sie keine Software – bei einem Sturz werden oft die Schreib-Lese-Köpfe beschädigt. Das ist ein Fall fürs Labor."),
      ("Funktioniert das mit Seagate, WD, Toshiba und anderen Marken?", "Ja – bei gelöschten Dateien spielt die Marke keine Rolle. Entscheidend ist, dass das Laufwerk noch funktioniert.")]),
# ------------------------------------------------------------------ Mac-Laufwerk unter Windows
dict(slug="read-mac-drive-on-windows", product="hdd", src="2026-12-21", published="2026-12-21",
 title="Mac-Festplatte unter Windows 10/11 lesen (APFS und HFS+)",
 h1="Mac-Laufwerk unter Windows lesen und Dateien kopieren",
 desc="Windows will Ihre Mac-Festplatte formatieren? Nicht tun. APFS- und HFS+-Laufwerke unter Windows 10/11 lesen und Dateien kopieren. Scan und Vorschau kostenlos.",
 answer="Windows kann keine am Mac formatierten Laufwerke (APFS, HFS+ oder HFS) lesen, zeigt sie deshalb als unlesbar an oder fordert Sie zum Formatieren auf – tun Sie das nicht. Das Laufwerk ist in Ordnung. Recovery for Hard Drives liest Mac-Laufwerke unter Windows und kopiert die Dateien auf ein Windows-Laufwerk, auch Dateien, die am Mac gelöscht wurden, sofern eine ältere Kopie der Dateitabelle erhalten ist.",
 body=f"""
<h2>Warum Windows es nicht öffnen kann</h2>
<p>Macs verwenden eigene Dateisysteme: <b>APFS</b> auf neueren Macs und <b>HFS+</b> („Mac OS Extended“) auf älteren und auf vielen Time-Machine-Laufwerken. Windows unterstützt keines von beiden von Haus aus, zeigt das Laufwerk daher als RAW an oder meldet, dass Sie es formatieren müssen. <b>Klicken Sie auf Abbrechen.</b></p>

<h2>Dateien unter Windows kopieren</h2>
{G_STEPS.format(scan="Starten Sie einen <b>Schnellscan</b>. Er liest APFS, HFS+ und HFS direkt und listet alle Dateien, die noch auf dem Laufwerk sind, mit Namen und Ordnern auf. Gelöschte Mac-Dateien kommen mit ihrem Namen zurück, sofern eine ältere Kopie der Dateitabelle erhalten ist (APFS und HFS+).")}
<p>Wiederhergestellte Dateien werden auf einem Windows-Laufwerk (NTFS oder exFAT) gespeichert und sind sofort nutzbar.</p>

<h2>Grenzen</h2>
<ul>
<li>Mit <b>FileVault verschlüsselte</b> Volumes werden erkannt, können aber nicht gelesen werden.</li>
<li>Einige Dateien, die Apple komprimiert speichert, kommen eventuell nicht zurück; APFS-<b>Fusion Drives</b> brauchen ein Labor.</li>
<li>Das Programm läuft nur unter Windows – eine Mac-Version gibt es noch nicht.</li>
</ul>
<p>Wenn Sie künftig nur Dateien zwischen Mac und PC austauschen möchten, formatieren Sie ein Laufwerk als <b>exFAT</b> – beide Systeme können es lesen und beschreiben.</p>
""",
 faq=[("Kann Windows eine Mac-Festplatte lesen?", "Nicht ohne zusätzliche Software. Windows unterstützt weder APFS noch HFS+."),
      ("Kann ich gelöschte Dateien von einem Mac-Laufwerk unter Windows wiederherstellen?", "Oft ja: Gelöschte Mac-Dateien kommen mit ihrem Namen zurück, sofern eine ältere Kopie der Dateitabelle erhalten ist (APFS und HFS+). Ist das Mac-Laufwerk eine interne SSD, löscht das Laufwerk gelöschte Dateien meist selbst endgültig."),
      ("Verändert das Programm etwas auf dem Mac-Laufwerk?", "Nein. Es liest das Laufwerk strikt nur lesend und speichert die Dateien auf einem anderen Laufwerk.")]),
# ------------------------------------------------------------------ Fotos von SD-Karte
dict(slug="recover-deleted-photos-sd-card", product="card", src="2026-12-21", published="2026-12-21",
 title="SD-Karte: gelöschte Fotos wiederherstellen (kostenloses Tool)",
 h1="Gelöschte oder formatierte Fotos von einer SD-Karte wiederherstellen",
 desc="Fotos gelöscht oder SD-/microSD-Karte formatiert? Karte nicht mehr benutzen, dann Fotos und Videos unter Windows kostenlos retten. Was geht und was nicht.",
 answer="Nehmen Sie die Karte sofort aus der Kamera oder dem Handy – jedes neue Foto kann eines überschreiben, das Sie retten möchten. Schließen Sie sie dann mit einem Kartenleser an einen Windows-PC an und scannen Sie sie mit dem kostenlosen Data Clinic Recovery for Memory Cards: Schnellscan für gelöschte Fotos, Tiefenscan für eine formatierte Karte.",
 body=f"""
<h2>Tun Sie zuerst Folgendes</h2>
<ul>
<li><b>Benutzen Sie die Karte nicht mehr.</b> Machen Sie keine weiteren Fotos und formatieren Sie sie nicht in der Kamera.</li>
<li><b>Verwenden Sie einen Kartenleser</b> an einem PC mit Windows 10 oder 11. Ein per Kabel verbundenes Handy oder eine Kamera lässt sich oft nicht direkt scannen.</li>
</ul>

<h2>Fotos wiederherstellen – kostenlos</h2>
<ol class="numbered">
<li><b>Laden Sie</b> das kostenlose <a href="/memory-card-recovery-software/">Data Clinic Recovery for Memory Cards</a> <b>herunter</b> und installieren Sie es auf Ihrem PC (nicht auf der Karte).</li>
<li><b>Karte anschließen.</b> Es erscheinen nur Wechselspeicherkarten – die eigenen Laufwerke Ihres PCs werden nie angetastet.</li>
<li><b>Schnellscan</b> für kürzlich gelöschte Dateien. Er findet jede Art von Datei, die in der Dateitabelle der Karte noch verzeichnet ist, mit ursprünglichen Namen und Ordnern.</li>
<li><b>Tiefenscan</b>, wenn die Karte formatiert wurde oder der Schnellscan nicht alles findet. Er erkennt 17 Formate: JPEG, PNG, GIF, TIFF, HEIC, Canon CR2/CR3, Nikon NEF, Sony ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF und Word.</li>
<li><b>Speichern</b> Sie die Fotos auf Ihrem PC – nie zurück auf die Karte.</li>
</ol>
<p>Jedes Foto, das der Tiefenscan findet, wird vollständig geprüft. Beschädigte Fotos werden als beschädigt gekennzeichnet und so angezeigt, wie sie tatsächlich gespeichert werden – Sie wissen also, was Sie bekommen.</p>

<h2>Ehrliche Grenzen</h2>
<ul>
<li>Überschriebene Fotos lassen sich nicht wiederherstellen.</li>
<li>Ergebnisse des Tiefenscans kommen ohne ihre ursprünglichen Dateinamen zurück.</li>
<li>Videos, die in Fragmenten gespeichert sind, können unvollständig zurückkommen. Ein wiederhergestelltes Video, das sich nicht abspielen lässt, ist vielleicht noch zu reparieren – <a href="/guides/repair-corrupted-mp4-video/">beschädigte MP4- oder MOV-Datei reparieren →</a></li>
<li>Ein wiederhergestelltes Foto, das sich halb grau oder gar nicht öffnet, lässt sich vielleicht ebenfalls reparieren – <a href="/guides/jpeg-photo-wont-open/">JPEG reparieren, das sich nicht öffnen lässt →</a></li>
<li>Eine wiederhergestellte RAW-Datei der Kamera (CR2, NEF, ARW, DNG) lässt sich nicht öffnen? <a href="/guides/raw-photo-wont-open/">Das Bild darin retten →</a></li>
<li>Viele wiederhergestellte Fotos oder Videos lassen sich nicht öffnen? <a href="/guides/recovered-photos-wont-open/">Warum wiederhergestellte Dateien beschädigt sind und was sich reparieren lässt →</a></li>
<li>Eine Karte, die <b>0 MB</b> anzeigt, nicht erkannt wird oder ständig Fehler meldet, ist physisch defekt – das kann keine Software beheben. Sind viele wiederhergestellte Fotos beschädigt, ist womöglich die Karte selbst defekt; benutzen Sie sie nicht mehr.</li>
</ul>
<p>RAW-Formate von Kameras, die oben nicht aufgeführt sind, oder eine Karte in einem USB-Kartenleser mit anderen Dateitypen? <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> kann ebenfalls eine Karte im Kartenleser scannen und erkennt viel mehr Formate.</p>
""",
 faq=[("Kann ich Fotos nach dem Formatieren einer SD-Karte wiederherstellen?", "Oft ja, wenn Sie seitdem keine neuen Fotos gemacht haben. Starten Sie einen Tiefenscan."),
      ("Ist das Programm für Speicherkarten wirklich kostenlos?", "Ja – keine Testphase, keine Registrierung und keine kostenpflichtigen Zusatzangebote im Programm."),
      ("Kann ich Fotos aus dem internen Speicher meines Handys wiederherstellen?", "Nicht mit diesem Programm – es funktioniert mit herausnehmbaren SD- und microSD-Karten. Der interne Speicher von Handys ist verschlüsselt und erfordert andere Methoden."),
      ("Funktioniert es auf einem Mac?", "Noch nicht – es läuft unter Windows 10 und 11.")]),
]
GUIDES_INDEX = dict(title="Datenrettung Ratgeber: gelöschte, formatierte und RAW-Laufwerke | Data Clinic",
                    desc="Schritt-für-Schritt-Ratgeber eines Datenrettungsunternehmens: gelöschte Dateien, formatierte und RAW-Laufwerke, Mac-Laufwerke unter Windows, SSDs, Speicherkarten und defekte Laufwerke.",
                    h1="Ratgeber Datenrettung",
                    intro="Geschrieben von Menschen, die beruflich Daten retten – auch dann, wenn Software nicht die Lösung ist.",
                    more=f'Weitere Ratgeber, vorerst auf Englisch: <a href="{SITE}/guides/" hreflang="en">alle Ratgeber</a>.')
GUIDE_UI = {
    "repair": ("Reparieren Sie Ihre Fotos und Videos", "Kostenlose Prüfung und Vorschau unter Windows 10 und 11. Ihre Originale werden nie verändert.", "Photo &amp; Video Repair herunterladen",
               '<aside class="side"><div class="sidebox"><h3>Photo &amp; Video Repair</h3><p>Repariert JPEG-, Kamera-RAW- und MP4/MOV-Dateien. Prüfung und Vorschau kostenlos. Originale werden nie verändert.</p>',
               "Kostenlos herunterladen und testen", '<p class="small"><a href="/photo-video-repair/">So funktioniert es →</a></p></div></aside>'),
    "hdd": ("Sehen Sie kostenlos, was sich retten lässt", "Kostenlos scannen und Vorschau ansehen unter Windows 10 oder 11. Sie zahlen nur, um Dateien zu speichern.", "Recovery for Hard Drives herunterladen",
            '<aside class="side"><div class="sidebox"><h3>Recovery for Hard Drives</h3><p>Scan und Vorschau kostenlos. Liest nur, schreibt nie. Prüft zuerst den Zustand des Laufwerks.</p>',
            "Kostenlos herunterladen", '<p class="small"><a href="/hard-drive-recovery-software/">So funktioniert es →</a></p></div></aside>'),
    "card": ("Retten Sie Ihre Fotos – kostenlos", "Data Clinic Recovery for Memory Cards. Windows 10 oder 11.", "Kostenlos herunterladen",
             '<aside class="side"><div class="sidebox"><h3>Recovery for Memory Cards</h3><p>Kostenlos für SD- und microSD-Karten. Keine Registrierung.</p>',
             "Kostenlos herunterladen", '<p class="small"><a href="/memory-card-recovery-software/">So funktioniert es →</a></p></div></aside>'),
    "_eyebrow": "Ratgeber", "_short": "Kurz gesagt:", "_faq": "Häufige Fragen",
}
