"""French (fr) — dataclinic.com/fr/. Written for native readers in France, Belgium, Switzerland and Canada (France
French, "vous"), not word for word.

Rules (I18N.md): prices, honest limits and safety warnings exactly as in English; product names stay in English
(Data Clinic Recovery for Hard Drives, …); in-app button names are not quoted because the app's French labels
were not visible to this task — steps describe where to go instead. Legal pages are NOT translated: links go to
the English versions, with the footer note that the English text governs.

Do NOT import pages.py here (it would render the English pages before build.py knows which translations exist).
Each page records the CONTENT-LOG / git date of the English original it was translated from ("src"), so later
runs can see when an English page changed after its translation.
"""
from config import *
from layout import tab_hero, pay_link, dl_hdd, dl_card, dl_health, dl_repair, faq_block, faq_schema, band, dl_link, E
import i18n

T = i18n.UI["fr"]
H = HDD
NOT_WINDOWS = (f'<p class="notwin" hidden>{T["not_windows"]}</p>'
               '<script>(function(){var u=navigator.userAgent;if(!/Windows/i.test(u)){document.querySelectorAll(".notwin").forEach(e=>e.hidden=false)}})();'
               f'function dcCopy(b){{try{{navigator.clipboard.writeText(location.href);b.textContent="{T["copied"]}"}}catch(e){{}}}}</script>')
CUR_NOTE = f'<div class="curnote"><span aria-hidden="true">💱</span><div>{T["cur_note"]}</div></div>'
LAB_NOTE = (f'Le laboratoire de Data Clinic se trouve au Royaume-Uni (<a href="{CO_UK}/">dataclinic.co.uk</a>). '
            'Dans les autres pays, confiez le disque à un laboratoire professionnel de récupération de données près de chez vous et, d’ici là, ne l’utilisez plus.')
EN_NOTE = ' <span class="muted small">(en anglais)</span>'

# When config.py's English "what's new" changes (a new release), the French text below is out of date:
# the build then shows the current English text instead, and the next language run translates it.
WHATSNEW_SRC = HDD["whatsnew"] if HDD["version"] == "1.1.3" else None
WHATSNEW = ("Corrigé : certains boîtiers USB (à puce Realtek) contenant un disque dur SATA faisaient croire que le disque était en train de lâcher, "
            "si bien qu’il ne pouvait pas être analysé. Ces disques sont désormais analysés normalement, et leur état s’affiche comme « n’a pas pu être vérifié ». "
            "Le contrat de licence intégré au logiciel décrit maintenant la seule exception à la règle « un disque défaillant n’est pas analysé » (un SSD NVMe "
            "dont le seul défaut est d’avoir enregistré des erreurs de données) ainsi que les statistiques d’utilisation anonymes, mot pour mot comme sur le site. "
            "Installez-la simplement par-dessus la version 1.1.2 : "
            "votre clé de licence est conservée.") if WHATSNEW_SRC == HDD["whatsnew"] else HDD["whatsnew"]
RELEASED = {"December 2026": "décembre 2026", "November 2026": "novembre 2026", "28-10-2026": "28/10/2026", "02-01-2027": "02/01/2027"}


def price_cards(src):
    src = "fr_" + src
    return f"""<div class="prices">
<div class="price"><h3>Particulier — 28 jours</h3><div class="amt">£39.99</div><div class="per">Paiement unique. Jamais renouvelée.</div>
<ul><li>Une récupération sur vos propres disques</li><li>Toutes les fonctions du logiciel</li><li>Vous changez d’avis ? Remboursement sous 14 jours</li></ul>
<a class="btn line" href="{pay_link('personal_28d', src)}">Acheter — £39.99</a></div>
<div class="price best"><h3>Particulier — 1 an</h3><div class="amt">£69.99</div><div class="per">Renouvellement annuel · rappel par e-mail avant · résiliable à tout moment</div>
<ul><li>Vos propres disques, toute l’année</li><li>Toutes les fonctions du logiciel</li><li>Garantie de récupération : 30 jours</li><li>Moins cher que deux licences de 28 jours</li></ul>
<a class="btn" href="{pay_link('personal_1y', src)}">Acheter — £69.99</a></div>
<div class="price"><h3>Entreprise — 1 an</h3><div class="amt">£149</div><div class="per">Renouvellement annuel · rappel par e-mail avant · résiliable à tout moment</div>
<ul><li>Réparateurs informatiques, support informatique et autres entreprises</li><li>Usage commercial sur les disques de vos clients</li><li>Jusqu’à 3 PC dans une même entreprise</li><li>Le nom de votre entreprise sur le rapport d’intervention</li></ul>
<a class="btn line" href="{pay_link('business_1y', src)}">Acheter — £149</a></div>
</div>"""


def how_video(slug, ev, mb, heading):
    return (f'<div class="pvvid" id="video"><h3>{heading}</h3><p class="muted">Les vrais écrans du logiciel, étape par étape. Les légendes de la vidéo sont en anglais ; le son n’est pas nécessaire.</p>\n'
            f'<video controls playsinline preload="none" width="1920" height="1080" poster="/img/{slug}-video-poster.jpg" '
            f'onplay="if(!this.dataset.p){{this.dataset.p=1;dcEv(\'dc_com_video_play\',{{video:\'{ev}\'}})}}">'
            f'<source src="/img/{slug}-how-it-works.mp4" type="video/mp4">Votre navigateur ne peut pas lire cette vidéo. '
            f'<a href="/img/{slug}-how-it-works.mp4">Télécharger la vidéo ({str(mb).replace(".", ",")} Mo)</a>.</video></div>')


def app_schema(prod, url, offers, extra=None):
    d = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": prod["name"], "inLanguage": "fr",
         "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
         "softwareVersion": prod["version"], "downloadUrl": prod["installer"], "fileSize": prod["size"],
         "url": SITE + "/fr" + url, "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}, "offers": offers}
    d.update(extra or {})
    return d


HDD_APP = app_schema(H, "/hard-drive-recovery-software/",
                     [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "url": SITE + "/fr/pricing/"}
                      for n, p in [("Analyse et aperçu gratuits", "0"), ("Licence particulier, 28 jours", "39.99"),
                                   ("Licence particulier, 1 an", "69.99"), ("Licence entreprise, 1 an", "149")]],
                     {"image": SITE + "/img/hdd-02-results-screen.jpg"})
CARD_APP = app_schema(CARD, "/memory-card-recovery-software/", {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
                      {"isAccessibleForFree": True})
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Data Clinic Ltd", "url": SITE + "/",
       "logo": SITE + "/img/logo.png", "sameAs": [CO_UK + "/"], "email": SUPPORT_EMAIL, "foundingDate": "2002"}

PAGES = {}

# ================================================================ HOME  (English original: 2026-12-24)
PAGES["/"] = dict(src="2026-12-24",
    title="Logiciel de récupération de données pour Windows : voyez avant de payer | Data Clinic",
    desc="Récupérez les fichiers supprimés, formatés ou perdus sur disques durs, SSD, clés USB et cartes mémoire. Analyse et aperçu gratuits, en lecture seule, depuis 2002.",
    schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "Data Clinic Recovery Software", "url": SITE + "/fr/", "inLanguage": "fr"}],
    body=f"""
{tab_hero([("hdd", "Disques durs", "Analyse gratuite · dès £39.99"), ("card", "Cartes mémoire", "Gratuit"), ("health", "État du disque", "Gratuit"), ("repair", "Réparer photos et vidéos", "Diagnostic et aperçu gratuits")], [
f"""<div>
<div class="rexpill"><b>NOUVEAU</b> Ask Rex AI : décrivez avec vos mots ce que vous avez perdu</div>
<p class="eyebrow">Logiciel de récupération de données pour Windows</p>
<h1>Récupérez vos fichiers perdus. <em>Voyez-les avant de payer.</em></h1>
<p class="lead">Un logiciel de récupération de données conçu par une société de récupération de données. Il retrouve les fichiers supprimés et perdus sur les disques durs, SSD, clés USB et cartes mémoire — et il sait reconnaître quand un disque a besoin de plus qu’un logiciel.</p>
<div class="ctas">{dl_hdd("Télécharger gratuitement pour Windows")}<a class="btn ghost" href="/hard-drive-recovery-software/">Découvrir Recovery for Hard Drives</a></div>
<p class="fine">Windows 10/11 (64 bits) · analyse et aperçu gratuits · licences dès £39.99, affichées dans votre devise au paiement</p>
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Résultats d’analyse avec aperçus, dossiers et un verdict honnête pour chaque fichier" width="1400" height="724" fetchpriority="high"></div>""",
f"""<div>
<p class="eyebrow">Logiciel Windows gratuit · cartes SD et microSD</p>
<h2 class="h1">Photos ou vidéos perdues sur une carte mémoire ? <em>Récupérez-les gratuitement.</em></h2>
<p class="lead">Un logiciel gratuit, créé par les ingénieurs de Data Clinic, pour les cartes SD et microSD des appareils photo, drones et téléphones. Sans inscription, sans piège.</p>
<div class="ctas">{dl_card(f"Téléchargement gratuit — {CARD['size']}")}<a class="btn ghost" href="/memory-card-recovery-software/">Découvrir Recovery for Memory Cards</a></div>
<p class="fine">Windows 10/11, 64 bits · version {CARD['version']} · signé par Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-memory-cards.jpg" alt="Choisissez la carte mémoire à analyser : le logiciel n’affiche que les cartes amovibles et ne les modifie jamais" width="980" height="380" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Logiciel Windows gratuit · disques durs, SSD et disques USB</p>
<h2 class="h1">Votre disque est-il en train de lâcher ? <em>Sachez-le clairement, gratuitement.</em></h2>
<p class="lead">Drive Health Check de Data Clinic lit le rapport d’état de chaque disque et vous dit, en termes simples, s’il est en bonne santé, s’il faut sauvegarder maintenant ou s’il ne faut plus du tout l’utiliser. Il n’écrit jamais sur un disque, ne le répare pas et ne le formate pas.</p>
<div class="ctas">{dl_health(f"Téléchargement gratuit — {HEALTH['size']}")}<a class="btn ghost" href="/drive-health-check/">Découvrir Drive Health Check</a></div>
<p class="fine">Windows 10/11, 64 bits · version {HEALTH['version']} · signé par Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-health-check.jpg" alt="Drive Health Check affiche chaque disque d’un PC avec son verdict" width="1280" height="520" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Data Clinic Photo &amp; Video Repair · Windows</p>
<h2 class="h1">Des photos ou des vidéos qui ne s’ouvrent pas ? <em>Réparez-les.</em></h2>
<p class="lead">Répare les photos JPEG, les fichiers RAW d’appareil photo et les vidéos MP4/MOV endommagés — y compris les vidéos interrompues parce que l’appareil ou le téléphone s’est éteint pendant l’enregistrement. Vous voyez le résultat avant d’enregistrer. Vos originaux ne sont jamais modifiés.</p>
<div class="ctas">{dl_repair(f"Télécharger gratuitement — {REPAIR['size']}")}<a class="btn ghost" href="/photo-video-repair/">Découvrir Photo &amp; Video Repair</a></div>
<p class="fine">Diagnostic et aperçu gratuits · Windows 10/11, 64 bits · version {REPAIR['version']} · signé par Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-photo-video-repair.jpg" alt="Photo &amp; Video Repair vérifie une liste de photos et de vidéos et montre ce qui peut être sauvé" width="1264" height="825" loading="lazy"></div>"""],
"Nos produits")}
<div class="wrap">{NOT_WINDOWS}</div>
<div class="trust"><div class="wrap"><span>Analyse et aperçu gratuits</span><span>Lecture seule</span><span>Vérifie d’abord l’état du disque</span><span>13 langues, dont le français</span><span>Depuis 2002</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Nos logiciels</p><h2>Quatre produits, chacun conçu pour sa tâche</h2></div>
<div class="prods">
<a class="prod" href="/hard-drive-recovery-software/"><div class="pshot"><img src="/img/card-hard-drives.jpg" alt="" width="925" height="511" loading="lazy"></div>
<div class="body"><p class="kind">Récupération de données</p><h3>Recovery for Hard Drives</h3><p>Disques durs, SSD et clés USB : fichiers supprimés, disques formatés, disques RAW et disques Mac sous Windows. Avec Ask Rex AI intégré.</p>
<div class="foot"><span class="pill">Analyse gratuite · licences dès £39.99</span><span class="go">Voir le produit →</span></div></div></a>
<a class="prod" href="/memory-card-recovery-software/"><div class="pshot"><img src="/img/card-memory-cards.jpg" alt="" width="980" height="380" loading="lazy"></div>
<div class="body"><p class="kind">Récupération de données</p><h3>Recovery for Memory Cards</h3><p>Cartes SD et microSD d’appareils photo, de drones et de téléphones : photos et vidéos supprimées ou formatées.</p>
<div class="foot"><span class="pill free">Entièrement gratuit</span><span class="go">Voir le produit →</span></div></div></a>
<a class="prod" href="/drive-health-check/"><div class="pshot"><span class="badge">Nouveau : Drive Health Monitor</span><img src="/img/card-health-check.jpg" alt="" width="1280" height="520" loading="lazy"></div>
<div class="body"><p class="kind">État des disques</p><h3>Drive Health Check</h3><p>Un disque est-il en train de lâcher ? Vérifie tous les disques durs, SSD et disques USB de votre PC et donne un verdict clair. N’écrit jamais sur un disque.</p>
<div class="foot"><span class="pill free">Entièrement gratuit</span><span class="go">Voir le produit →</span></div></div></a>
<a class="prod" href="/photo-video-repair/"><div class="pshot"><span class="badge">Nouveau</span><img src="/img/card-photo-video-repair.jpg" alt="" width="1264" height="825" loading="lazy"></div>
<div class="body"><p class="kind">Réparation de fichiers</p><h3>Photo &amp; Video Repair</h3><p>Des photos ou des vidéos qui ne s’ouvrent pas ou s’affichent abîmées ? Répare les JPEG et les vidéos MP4/MOV endommagés — y compris les vidéos enregistrées au moment où l’appareil ou le téléphone s’est éteint. Ne modifie jamais vos originaux.</p>
<div class="foot"><span class="pill">Diagnostic et aperçu gratuits · inclus dans toutes les licences</span><span class="go">Voir le produit →</span></div></div></a>
</div>
<p class="center muted small">Vous hésitez ? <a href="/which-software/">Répondez à deux questions</a> et nous vous indiquerons le bon logiciel.</p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Ce qu’il récupère</p><h2>Quand le disque fonctionne, mais que les fichiers ont disparu</h2>
<p class="intro">Supprimés par erreur, formatés, ou un disque que Windows n’arrive soudain plus à lire : si le disque lui-même fonctionne encore, commencez ici.</p></div>
<div class="cards">
<div class="card"><div class="ico">🗑️</div><h3>Fichiers supprimés</h3><p>Maj+Suppr, une corbeille vidée, un dossier disparu : le logiciel les retrouve avec leurs noms et dossiers d’origine, tant que les tables de fichiers du disque les mentionnent encore.</p><a href="/guides/recover-deleted-files-recycle-bin/">Guide →</a></div>
<div class="card"><div class="ico">💽</div><h3>Disques formatés</h3><p>Une analyse approfondie lit tout le disque et reconnaît des dizaines de types de fichiers d’après leur contenu : photos, vidéos, musique, documents, e-mails et archives.</p><a href="/guides/recover-formatted-hard-drive/">Guide →</a></div>
<div class="card"><div class="ico">⚠️</div><h3>« Vous devez formater le disque »</h3><p>Les disques affichés en RAW ou dont le système de fichiers est endommagé peuvent généralement être lus sans formatage — et leurs fichiers copiés en lieu sûr.</p><a href="/guides/you-need-to-format-the-disk/">Guide →</a></div>
<div class="card"><div class="ico">🍎</div><h3>Disques Mac sous Windows</h3><p>Lit les disques Mac en APFS, HFS+ et HFS que Windows ne sait pas ouvrir, et copie les fichiers — sans Mac.</p><a href="/guides/read-mac-drive-on-windows/">Guide →</a></div>
<div class="card"><div class="ico">🔌</div><h3>Disques externes et clés USB</h3><p>Disques durs externes, SSD et clés USB, ainsi que les disques internes autres que celui sur lequel Windows est installé.</p><a href="/guides/recover-deleted-files-external-hard-drive/">Guide →</a></div>
<div class="card"><div class="ico">📷</div><h3>Cartes mémoire</h3><p>Photos et vidéos supprimées ou formatées sur cartes SD et microSD — avec notre logiciel gratuit pour cartes mémoire.</p><a href="/guides/recover-deleted-photos-sd-card/">Guide →</a></div>
</div></div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI · dans Recovery for Hard Drives</p>
<h2>Dites simplement ce que vous avez perdu</h2>
<p>Ouvrez <b>Ask Rex AI</b> et décrivez la situation comme vous le feriez à quelqu’un : <i>« mon dossier supprimé qui s’appelait Dave »</i>, <i>« toutes mes photos de l’été dernier »</i>, <i>« Windows me dit qu’il faut formater le disque et j’ai peur »</i>.</p>
<ul class="ticks">
<li>Rex explique ce qui se passe probablement et propose un plan : quelle analyse lancer et quels fichiers sélectionner.</li>
<li>Rien ne démarre sans votre accord. Rex ne clique jamais sur rien à votre place.</li>
<li>Le logiciel vérifie chaque plan selon ses propres règles de sécurité — un disque défaillant ne reçoit aucun plan.</li>
<li>Désactivé jusqu’à ce que vous l’activiez. Vos fichiers, leur contenu et la liste des noms de fichiers ne sont jamais envoyés.</li>
</ul>
<p class="note">Gratuit pour la planification et l’analyse, avec une limite quotidienne. Fonctionne avec Claude, le modèle d’IA d’Anthropic ; indisponible là où le service d’Anthropic n’est pas proposé.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Ask Rex propose un plan pour récupérer un dossier supprimé" width="488" height="882" loading="lazy"></div>
</div></section>

<section><div class="wrap split rev">
<div class="shot"><img src="/img/hdd-03-drive-health-smart.jpg" alt="Vérification de l’état du disque avant chaque analyse" width="1120" height="430" loading="lazy"></div>
<div>
<p class="eyebrow blue">Conçu par une société de récupération de données</p>
<h2>Un logiciel qui sait quand s’arrêter</h2>
<p>La plupart des logiciels de récupération continuent d’analyser un disque mourant jusqu’à ce qu’il n’y ait plus rien à sauver. Le nôtre a été écrit par les ingénieurs de Data Clinic, qui récupèrent des données sur des disques en panne depuis 2002 — il se comporte donc comme ils le feraient.</p>
<ul class="ticks">
<li><b>L’état d’abord.</b> Il lit le rapport d’état du disque avant toute analyse et refuse d’analyser un disque qui signale une défaillance (avec <a href="/hard-drive-recovery-software/#failing-drive">une exception pour les SSD NVMe</a>).</li>
<li><b>Lecture seule.</b> Il n’écrit jamais sur le disque analysé, ne le répare pas, ne le formate pas et ne vous laisse pas y enregistrer les fichiers récupérés.</li>
<li><b>Des verdicts honnêtes.</b> Chaque fichier indique s’il est vraiment récupérable avant que vous payiez — les fichiers perdus sont signalés comme perdus.</li>
</ul>
</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Tarifs</p><h2>Analysez et prévisualisez gratuitement. Ne payez que pour récupérer.</h2>
<p class="intro">Chaque licence Recovery for Hard Drives comprend toutes les fonctions du logiciel. Le logiciel pour cartes mémoire est gratuit.</p></div>
{price_cards('home')}
{CUR_NOTE}
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Guides</p><h2>Commencez par le bon guide</h2></div>
<ul class="glist">
<li><a href="/guides/recover-deleted-files-recycle-bin/">Récupérer des fichiers supprimés de la corbeille ou avec Maj+Suppr</a></li>
<li><a href="/guides/recover-formatted-hard-drive/">Récupérer les fichiers d’un disque dur formaté</a></li>
<li><a href="/guides/drive-shows-raw/">Disque affiché en RAW ? Récupérer les fichiers sans formater</a></li>
<li><a href="/guides/is-my-hard-drive-failing/">Mon disque dur est-il en train de lâcher ? Les signes, et quand s’arrêter</a></li>
<li><a href="/guides/ssd-deleted-files-trim/">Peut-on récupérer des fichiers supprimés sur un SSD ?</a></li>
<li><a href="/guides/">Tous les guides →</a></li>
</ul>
</div></section>
{band("Découvrez gratuitement ce qui peut être récupéré", "Téléchargez, analysez et prévisualisez sans rien payer. Windows 10 ou 11, 64 bits.", dl_hdd("Télécharger gratuitement"))}
""")

# ================================================================ PRICING  (English original: 2026-12-22)
PRICING_FAQ = [
    ("Ma licence couvre-t-elle aussi Photo & Video Repair ?", "Oui. Data Clinic Photo & Video Repair utilise la même clé de licence, et les trois licences Recovery for Hard Drives l’incluent. <a href=\"/photo-video-repair/\">Découvrir Photo & Video Repair →</a>"),
    ("Dans quelle devise vais-je payer ?", "Les prix sont fixés en livres sterling. Au moment de payer, vous voyez le prix dans votre propre devise, et la taxe éventuellement due dans votre pays est calculée automatiquement."),
    ("Comment vais-je recevoir ma clé de licence ?", "Par e-mail, juste après le paiement. Ouvrez le logiciel, allez dans la fenêtre de licence (dans le menu Aide ou à l’étape d’enregistrement des fichiers), collez la clé et validez."),
    ("De quelle licence ai-je besoin ?", "Pour vos propres disques, une licence particulier : 28 jours pour une seule récupération, ou un an si vous voulez l’avoir sous la main. Si vous récupérez des données pour des clients — réparateur informatique, support informatique —, il vous faut la licence entreprise. Elle autorise l’usage commercial sur jusqu’à trois PC dans une même entreprise."),
    ("Puis-je être remboursé ?", "Oui. Une licence peut être remboursée dans les 14 jours suivant l’achat, sans justification. Si des fichiers que le logiciel a indiqués comme récupérables sont inutilisables et que l’assistance ne peut pas régler le problème, vous êtes remboursé intégralement : dans les 14 jours pour une licence de 28 jours, ou dans les 30 jours pour une licence d’un an. Voir la <a href=\"/legal/refund-policy/\" hreflang=\"en\">politique de remboursement</a>" + EN_NOTE + "."),
    ("Les licences annuelles se renouvellent-elles automatiquement ?", "Oui. Nous vous envoyons un e-mail avant chaque renouvellement, et vous pouvez résilier à tout moment. Si un renouvellement n’était pas voulu, nous le remboursons intégralement si vous nous contactez dans les 14 jours. Une licence de 28 jours n’est jamais renouvelée."),
    ("Qui vend la licence ?", "Les licences sont vendues via Onelink (ou « Link »), le service de revendeur officiel (merchant of record) de Stripe, qui gère le paiement, les taxes, les reçus et les remboursements — votre reçu indique « Sold through Onelink ». La licence elle-même est accordée par Data Clinic Ltd."),
]
PAGES["/pricing/"] = dict(src="2026-12-22",
    title="Tarifs — logiciels de récupération de données Data Clinic",
    desc="Recovery for Hard Drives : analyse et aperçu gratuits ; licences dès £39.99, affichées dans votre devise au paiement. Recovery for Memory Cards est gratuit.",
    schema=[faq_schema(PRICING_FAQ)], crumbs=[("/", T["home"]), ("/pricing/", "Tarifs")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Tarifs</h1>
<p class="intro">L’analyse et l’aperçu sont toujours gratuits. Vous ne payez que pour enregistrer les fichiers récupérés avec Recovery for Hard Drives — et le logiciel pour cartes mémoire est gratuit.</p></div></section>
<section class="tight"><div class="wrap">
<h2 class="center">Recovery for Hard Drives</h2>
{price_cards('pricing')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Chaque licence comprend toutes les fonctions du logiciel : analyse rapide, analyse approfondie, création d’image disque, Ask Rex et le rapport d’intervention. Seuls changent qui peut l’utiliser, pendant combien de temps, et les extras pour les entreprises. Chaque licence débloque aussi <a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap split">
<div><h2>Recovery for Memory Cards</h2><p>Cartes SD et microSD. <b>Gratuit</b> : pas de version d’essai, pas d’inscription, pas de ventes additionnelles dans le logiciel.</p>{dl_card("Téléchargement gratuit", "btn line")}</div>
<div><h3>Si le disque a finalement besoin d’un laboratoire</h3><p class="muted">Certains disques ne peuvent plus être aidés par aucun logiciel. S’il s’avère que le vôtre a une panne physique, vous pouvez être remboursé intégralement. Les détenteurs d’une licence qui envoient le disque au laboratoire de Data Clinic au Royaume-Uni bénéficient en plus d’un avantage laboratoire : le prix d’une licence particulier est déduit du prix du laboratoire (dans les 90 jours suivant l’achat), et les licences entreprise ont 10 % de remise sur les interventions en laboratoire. Détails dans la <a href="/legal/refund-policy/" hreflang="en">politique de remboursement</a>{EN_NOTE}.</p></div>
</div></section>
{faq_block(PRICING_FAQ, "Questions fréquentes")}
""")

# ================================================================ CHOOSER  (English original: 2026-12-22)
_LN = LAB_NOTE.replace("'", "&#39;")
PAGES["/which-software/"] = dict(src="2026-12-22",
    title="Quel logiciel de récupération de données choisir ? | Data Clinic",
    desc="Deux questions pour trouver le bon logiciel de récupération Data Clinic pour un disque dur, une carte mémoire ou une clé USB — et savoir quand un logiciel ne suffit pas.",
    crumbs=[("/", T["home"]), ("/which-software/", "Quel logiciel choisir ?")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Quel logiciel choisir ?</h1>
<p class="intro">Deux questions rapides pour télécharger le bon logiciel — ou savoir quand un logiciel n’est pas la solution.</p></div></section>
<section class="tight"><div class="wrap narrow">
<div class="chooser" id="ch">
<fieldset><legend>1. Où se trouvaient les fichiers ?</legend>
<label><input type="radio" name="dev" value="card"> Sur une carte mémoire SD ou microSD (appareil photo, drone, téléphone)</label>
<label><input type="radio" name="dev" value="usb"> Sur une clé USB</label>
<label><input type="radio" name="dev" value="hdd"> Sur un disque dur ou un SSD externe</label>
<label><input type="radio" name="dev" value="int"> Sur un disque à l’intérieur de mon ordinateur</label>
<label><input type="radio" name="dev" value="mac"> Sur un Mac, ou sur un disque formaté pour Mac</label>
</fieldset>
<fieldset><legend>2. Comment se comporte le disque ?</legend>
<label><input type="radio" name="sym" value="ok"> Il fonctionne — les fichiers ont été supprimés ou le disque a été formaté</label>
<label><input type="radio" name="sym" value="raw"> Windows veut le formater, ou il s’affiche en RAW</label>
<label><input type="radio" name="sym" value="phys"> Il fait des clics, n’est pas détecté, affiche 0 Mo ou se déconnecte sans cesse</label>
</fieldset>
<div class="answer" id="ans" aria-live="polite"><p class="muted">Choisissez une réponse à chaque question.</p></div>
</div>
<p class="center small" style="margin-top:14px"><b>Vous avez déjà les fichiers, mais ils ne s’ouvrent pas ?</b> Les photos à moitié grises ou qui ne s’ouvrent pas, et les vidéos illisibles après une coupure d’alimentation, relèvent de <a href="/photo-video-repair/">Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>En un coup d’œil</h2>
<table class="tbl"><thead><tr><th></th><th>Recovery for Hard Drives</th><th>Recovery for Memory Cards</th></tr></thead><tbody>
<tr><td>Disques durs et SSD</td><td>✓</td><td>—</td></tr>
<tr><td>Clés USB</td><td>✓</td><td>—</td></tr>
<tr><td>Cartes SD et microSD</td><td>✓ (dans un lecteur de cartes USB)</td><td>✓</td></tr>
<tr><td>Disques Mac (APFS, HFS+) sous Windows</td><td>✓</td><td>—</td></tr>
<tr><td>Types de fichiers reconnus par leur contenu (analyse approfondie)</td><td>Des dizaines, plus les vôtres</td><td>17 formats photo, vidéo, audio et document</td></tr>
<tr><td>Vérification de l’état, image disque, Ask Rex AI</td><td>✓</td><td>—</td></tr>
<tr><td>Prix</td><td>Analyse gratuite ; licence pour récupérer</td><td>Gratuit</td></tr>
</tbody></table>
</div></section>
<script>
(function(){{
var A={{
 card:'<h3>Recovery for Memory Cards — gratuit</h3><p>Conçu pour les cartes SD et microSD. Branchez la carte avec un lecteur de cartes.</p><a class="btn" href="/memory-card-recovery-software/">Voir le logiciel pour cartes mémoire</a>',
 hdd:'<h3>Recovery for Hard Drives</h3><p>L’analyse et l’aperçu sont gratuits ; une licence n’est nécessaire que pour enregistrer les fichiers.</p><a class="btn" href="/hard-drive-recovery-software/">Voir Recovery for Hard Drives</a>',
 int:'<h3>Recovery for Hard Drives — sur un autre PC</h3><p>Par sécurité, le logiciel n’analyse jamais le disque sur lequel Windows fonctionne. Arrêtez d’utiliser l’ordinateur, retirez le disque et branchez-le sur un autre PC Windows avec un adaptateur USB. Les autres disques internes peuvent être analysés directement. Si c’est un SSD, <a href="/guides/ssd-deleted-files-trim/">lisez d’abord ceci</a>.</p><a class="btn" href="/hard-drive-recovery-software/">Voir Recovery for Hard Drives</a>',
 mac:'<h3>Recovery for Hard Drives — sur un PC Windows</h3><p>Le logiciel fonctionne sous Windows et lit les disques Mac en APFS, HFS+ et HFS. Branchez le disque Mac sur un PC Windows. Il n’existe pas encore de version Mac.</p><a class="btn" href="/guides/read-mac-drive-on-windows/">Lire le guide sur les disques Mac</a>',
 raw:'<p><b>Ne formatez pas.</b> Cliquez sur « Annuler » dans le message de formatage — formater rend la récupération plus difficile. Voyez <a href="/guides/you-need-to-format-the-disk/">quoi faire à la place</a>.</p>',
 phys:'<h3>C’est un travail de laboratoire, pas de logiciel</h3><p>Des clics, un disque non détecté, 0 Mo ou des déconnexions à répétition sont des pannes physiques. N’importe quel logiciel de récupération peut les aggraver. N’utilisez plus le disque et confiez-le à un laboratoire professionnel de récupération de données. {_LN}</p><p><a href="/guides/is-my-hard-drive-failing/">Les signes d’un disque défaillant →</a></p>'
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

# ================================================================ DOWNLOAD  (English original: 2026-12-22)
def _rel(x):
    return RELEASED.get(x, x)


PAGES["/download/"] = dict(src="2026-12-22",
    title="Télécharger les logiciels de récupération Data Clinic pour Windows",
    desc="Data Clinic Recovery for Hard Drives et Recovery for Memory Cards (gratuit) : installateurs signés pour Windows 10 et 11, sommes de contrôle, aide à l’installation.",
    crumbs=[("/", T["home"]), ("/download/", "Téléchargements")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Téléchargements</h1>
<p class="intro">Les quatre installateurs sont signés numériquement par Data Clinic Ltd. Windows 10 ou 11, 64 bits.</p>{NOT_WINDOWS}</div></section>
<section class="tight"><div class="wrap">
<div class="dlrow">
<div class="dlbox"><h2>Recovery for Hard Drives</h2>
<p>Disques durs, SSD et clés USB. Analyse et aperçu gratuits ; une licence pour enregistrer les fichiers récupérés.</p>
<p class="meta">Version {H['version']} · {_rel(H['released'])} · {H['size'].replace('.', ',').replace('MB', 'Mo')} · nécessite les droits d’administrateur</p>
{dl_hdd("Télécharger la " + H['version'])}
<p class="meta">SHA-256 : <code>{H['sha256']}</code></p>
<p class="small"><a href="/hard-drive-recovery-software/">Détails du produit</a> · Nouveautés de cette version : {WHATSNEW}</p></div>
<div class="dlbox"><h2>Recovery for Memory Cards</h2>
<p>Cartes SD et microSD. Entièrement gratuit.</p>
<p class="meta">Version {CARD['version']} · {_rel(CARD['released'])} · {CARD['size'].replace('.', ',').replace('MB', 'Mo')}</p>
{dl_card("Télécharger la " + CARD['version'])}
<p class="meta">SHA-256 : <code>{CARD['sha256']}</code></p>
<p class="small"><a href="/memory-card-recovery-software/">Détails du produit</a></p></div>
<div class="dlbox"><h2>Drive Health Check</h2>
<p>Vérifie l’état de chaque disque et l’explique clairement. Entièrement gratuit. N’écrit jamais sur un disque.</p>
<p class="meta">Version {HEALTH['version']} · {_rel(HEALTH['released'])} · {HEALTH['size'].replace('.', ',').replace('MB', 'Mo')} · demande les droits d’administrateur</p>
{dl_health("Télécharger la " + HEALTH['version'])}
<p class="meta">SHA-256 : <code>{HEALTH['sha256']}</code></p>
<p class="small"><a href="/drive-health-check/">Détails du produit</a></p></div>
<div class="dlbox"><h2>Photo &amp; Video Repair</h2>
<p>Répare les photos et vidéos qui ne s’ouvrent pas. Diagnostic et aperçu gratuits ; l’enregistrement nécessite une clé de licence Data Clinic.</p>
<p class="meta">Version {REPAIR['version']} · {_rel(REPAIR['released'])} · {REPAIR['size'].replace('.', ',').replace('MB', 'Mo')} · pas besoin des droits d’administrateur</p>
{dl_repair("Télécharger la " + REPAIR['version'])}
<p class="meta">SHA-256 : <code>{REPAIR['sha256']}</code></p>
<p class="small"><a href="/photo-video-repair/">Détails du produit</a></p></div>
</div>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>Installation</h2>
<ol class="numbered">
<li><b>Installez le logiciel sur un autre disque que celui que vous voulez récupérer.</b> Ne téléchargez et n’installez jamais un logiciel de récupération sur le disque qui contient les fichiers perdus — l’installation pourrait les écraser.</li>
<li><b>Lancez l’installateur.</b> Windows vous demande l’autorisation, parce que le logiciel lit directement les disques. Vérifiez que l’éditeur vérifié affiché est bien <b>Data Clinic Ltd</b>.</li>
<li><b>Si Microsoft SmartScreen apparaît</b> (« Windows a protégé votre ordinateur »), cliquez sur <b>Informations complémentaires</b>, vérifiez que l’éditeur est Data Clinic Ltd, puis cliquez sur <b>Exécuter quand même</b>. SmartScreen se méfie de tout logiciel récemment publié, quel que soit son éditeur ; chaque nouvelle version est soumise à Microsoft.</li>
<li><b>Mises à jour.</b> Quand Recovery for Hard Drives démarre avec une connexion Internet, il vous signale si une version plus récente existe. Installez simplement la nouvelle version par-dessus l’ancienne ; votre clé de licence est conservée.</li>
</ol>
<p class="small muted">Pour vérifier un téléchargement, lancez <code>certutil -hashfile &lt;fichier&gt; SHA256</code> dans l’invite de commandes et comparez le résultat avec les sommes de contrôle ci-dessus.</p>
</div></section>
""")

# ================================================================ SUPPORT  (English original: 2026-12-22)
SUPPORT_FAQ = [
    ("J’ai acheté une licence. Où est ma clé ?", f"Elle est envoyée par e-mail juste après le paiement, généralement en quelques minutes. Regardez aussi dans vos courriers indésirables. Si elle n’est pas arrivée au bout de 30 minutes, écrivez à <a href=\"mailto:{SUPPORT_EMAIL}\">{SUPPORT_EMAIL}</a> en indiquant votre numéro de commande."),
    ("Comment saisir ma clé de licence ?", "Ouvrez Recovery for Hard Drives et allez dans la fenêtre de licence (dans le menu Aide ou à l’étape d’enregistrement des fichiers). Collez-y la clé et validez. La clé est enregistrée pour chaque utilisateur Windows : un autre compte sur le même PC devra donc la saisir à nouveau."),
    ("Ma licence annuelle a été renouvelée. Me faut-il une nouvelle clé ?", "Non. Le logiciel récupère automatiquement la clé renouvelée la prochaine fois qu’il démarre avec une connexion Internet."),
    ("Comment résilier une licence annuelle ?", f"Utilisez le lien de l’e-mail que nous envoyons avant chaque renouvellement, ou écrivez à {SUPPORT_EMAIL}. Si un renouvellement n’était pas voulu, nous le remboursons intégralement si vous nous contactez dans les 14 jours."),
    ("Comment obtenir un remboursement ?", "Écrivez à <a href=\"mailto:customerservices@dataclinic.co.uk\">customerservices@dataclinic.co.uk</a> en indiquant votre numéro de commande. Onelink/Stripe rembourse sur votre moyen de paiement d’origine, et la clé est désactivée. Voir la <a href=\"/legal/refund-policy/\" hreflang=\"en\">politique de remboursement</a>" + EN_NOTE + "."),
    ("Windows affiche « Windows a protégé votre ordinateur ».", "C’est Microsoft SmartScreen, qui se méfie des nouveaux logiciels. Cliquez sur « Informations complémentaires », vérifiez que l’éditeur est Data Clinic Ltd, puis cliquez sur « Exécuter quand même »."),
    ("Mon disque n’apparaît pas dans la liste.", "Le disque sur lequel Windows fonctionne n’apparaît jamais, volontairement. D’autres disques peuvent manquer si Windows ne les détecte pas du tout — vérifiez dans la Gestion des disques. Un disque que Windows ne détecte pas, ou qui affiche 0 Mo, a généralement une panne physique : ne l’utilisez plus. Voir <a href=\"/guides/is-my-hard-drive-failing/\">les signes d’un disque défaillant</a>."),
    ("Le logiciel dit que mon disque est défaillant.", "N’utilisez plus le disque — chaque nouvelle lecture peut aggraver la situation, et aucun logiciel ne répare une panne physique. Vous pouvez demander un remboursement intégral. " + LAB_NOTE),
    ("Comment envoyer un rapport de problème ?", "Dans Recovery for Hard Drives, passez par le menu Aide. Le rapport contient votre description et le journal technique du logiciel ; vous pouvez l’enregistrer dans un fichier et le relire avant de l’envoyer."),
]
PAGES["/support/"] = dict(src="2026-12-22",
    title="Assistance — logiciels de récupération Data Clinic",
    desc="Aide sur la clé de licence, l’installation, SmartScreen, les remboursements et les renouvellements des logiciels Data Clinic — et comment contacter l’assistance.",
    schema=[faq_schema(SUPPORT_FAQ)], crumbs=[("/", T["home"]), ("/support/", "Assistance")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Assistance</h1>
<p class="intro">Des réponses aux questions fréquentes — et une vraie équipe derrière.</p></div></section>
<section class="tight"><div class="wrap">
<div class="cards">
<div class="card"><div class="ico">✉️</div><h3>Assistance par e-mail</h3><p>Écrivez à <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Si vous avez acheté une licence, indiquez votre numéro de commande. Horaires : du lundi au vendredi, de 8 h à 16 h, heure britannique (GMT/BST).</p></div>
<div class="card"><div class="ico">📥</div><h3>Téléchargements</h3><p>Dernières versions, sommes de contrôle et aide à l’installation.</p><a href="/download/">Téléchargements →</a></div>
<div class="card"><div class="ico">📚</div><h3>Guides</h3><p>Une aide pas à pas pour les fichiers supprimés, les disques formatés ou RAW, les disques Mac et les cartes mémoire.</p><a href="/guides/">Guides →</a></div>
</div>
</div></section>
{faq_block(SUPPORT_FAQ, "Questions fréquentes")}
""")

# ================================================================ HDD PRODUCT  (English original: 2026-12-22)
HDD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
             "name": "Data Clinic Recovery for Hard Drives : comment ça marche",
             "description": "Comment Data Clinic Recovery for Hard Drives vérifie d’abord l’état du disque, recherche les fichiers supprimés et perdus, indique pour chaque fichier ses chances de récupération, le montre gratuitement en aperçu et l’enregistre sur un autre disque — et comment l’assistant Ask Rex peut s’en charger pour vous.",
             "thumbnailUrl": SITE + "/img/recovery-for-hard-drives-video-poster.jpg", "contentUrl": SITE + "/img/recovery-for-hard-drives-how-it-works.mp4",
             "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M38S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
HDD_FAQ = [
    ("L’analyse est-elle vraiment gratuite ?", "Oui. Choisir le disque, l’analyser, en créer une image, prévisualiser les fichiers, le rapport d’intervention et l’export CSV sont gratuits. Une licence n’est nécessaire qu’à la dernière étape, pour enregistrer les fichiers récupérés."),
    ("Ce logiciel peut-il endommager mon disque ou aggraver la situation ?", "Non. Il ouvre le disque uniquement en lecture et n’y écrit jamais, ne le répare pas et ne le formate pas. La seule réserve : si un disque a une panne physique, chaque lecture — avec n’importe quel logiciel — sollicite le matériel défaillant. C’est pourquoi le logiciel vérifie le rapport d’état du disque avant chaque analyse, et s’arrête pour vous prévenir dès qu’il voit des signes de défaillance."),
    ("Quelle différence entre analyse rapide et analyse approfondie ?", "Une analyse rapide lit les tables de fichiers du disque — elle est rapide et conserve les noms et les dossiers. Une analyse approfondie fait d’abord la même chose, puis lit chaque secteur et retrouve les fichiers d’après leur contenu, même après un formatage. Elle trouve donc toujours au moins ce que trouve une analyse rapide. Les fichiers retrouvés uniquement par leur contenu reçoivent des noms numérotés comme Rescued_0001.jpg et sont placés dans un dossier [Found by content]. Sur un gros disque, une analyse approfondie prend des heures ; vous pouvez l’arrêter à tout moment et garder ce qui a déjà été trouvé."),
    ("Quand faut-il d’abord créer une image du disque ?", "Dès qu’un disque montre le moindre signe de problème : erreurs de lecture, zones lentes ou avertissement dans son rapport d’état. Le logiciel lit chaque secteur une seule fois et enregistre une copie exacte dans un fichier, sur un autre disque ; les analyses travaillent ensuite sur cette copie, et le disque n’est plus relu sans cesse. L’image est gratuite. Aucune image n’est créée pour un disque dont le rapport d’état indique qu’il est défaillant — c’est un travail de laboratoire. Une exception : si le seul défaut signalé par un SSD NVMe est d’avoir enregistré des erreurs de données, vous êtes averti et pouvez quand même l’analyser ou en créer une image, à vos risques. Cela ne s’applique jamais aux disques durs."),
    ("Est-ce que ça fonctionne avec les SSD ?", "Il les analyse, avec une limite honnête : la plupart des SSD effacent définitivement les données supprimées en quelques minutes (TRIM), et un formatage rapide efface tout un SSD. Les fichiers supprimés ou formatés sont donc généralement perdus pour de bon. Le logiciel vérifie chaque fichier supprimé et signale ceux que le disque a déjà effacés. Les fichiers perdus à cause d’une table de fichiers endommagée restent récupérables."),
    ("Lit-il les disques Mac ?", "Oui — APFS, HFS+ et HFS, sous Windows, y compris les fichiers supprimés sur le Mac tant qu’une ancienne copie de la table de fichiers existe encore (APFS et HFS+). Les volumes chiffrés avec FileVault sont détectés mais ne peuvent pas être lus ; les Fusion Drive APFS nécessitent un laboratoire. Le logiciel lui-même fonctionne uniquement sous Windows."),
    ("Peut-il récupérer des fichiers sur le disque qui démarre Windows ?", "Non. Pour protéger ce disque, il n’apparaît jamais dans la liste des disques. Pour en récupérer des fichiers, retirez le disque et branchez-le sur un autre PC Windows : il y apparaîtra comme n’importe quel autre disque."),
    (f"Que ne sait pas faire la version {H['version']} ?", "Elle ne lit pas les disques chiffrés avec BitLocker, les disques dynamiques Windows (volumes fractionnés ou agrégés par bandes), les grappes RAID qui doivent être reconstituées à partir de leurs disques, ni les systèmes de fichiers ReFS, Linux ou FAT16. Les fichiers récupérés portent la date du jour de la récupération, pas leur date d’origine. L’analyse approfondie ne trouve pas les fichiers RAW de Fujifilm, Olympus ou Panasonic. Le logiciel a besoin des droits d’administrateur à chaque lancement, et la clé de licence est enregistrée pour chaque utilisateur Windows."),
    ("Pourquoi une vidéo récupérée ne se lit-elle parfois pas ?", "Les vidéos sont volumineuses, et les disques les stockent souvent en plusieurs morceaux. Une analyse approfondie trouve le début d’une vidéo, mais ne peut pas toujours rassembler les morceaux dispersés — une vidéo récupérée peut donc être incomplète. Cela tient à la façon dont les disques stockent les données ; analyser davantage n’y change rien."),
    ("Qu’est-ce qu’Ask Rex envoie sur Internet ?", "Ask Rex est désactivé jusqu’à ce que vous l’activiez. Quand vous l’utilisez, vos messages et des informations de base sur l’intervention (par exemple la taille et l’état du disque, et le nombre de fichiers trouvés) passent par le serveur de Data Clinic vers Anthropic, l’éditeur du modèle d’IA Claude avec lequel Rex fonctionne. Vos fichiers, leur contenu et la liste des noms de fichiers ne sont jamais envoyés ; un nom de fichier ou de dossier n’est envoyé que si vous le tapez vous-même. N’y saisissez pas de mots de passe ni de données personnelles."),
    ("Qu’est-ce que le logiciel envoie sur Internet ?", "Des statistiques d’utilisation anonymes (depuis la version 1.1.2), sauf si vous les désactivez dans les réglages (dans l’UE et l’EEE, elles restent désactivées tant que vous n’avez pas donné votre accord) : les étapes utilisées, le type de disque et le résultat de la vérification d’état, des fourchettes approximatives du nombre de fichiers trouvés et récupérés, et les codes d’erreur. Jamais de noms de fichiers ou de dossiers, de contenu de fichiers, de modèles ou de numéros de série de disques, de clés de licence ni rien de ce que vous tapez. Sinon, uniquement ce que vous envoyez vous-même — un rapport de problème via le menu Aide, ou une demande de contact depuis l’écran qui signale un disque défaillant — plus deux petites vérifications automatiques quand le logiciel démarre avec une connexion Internet : l’existence d’une version plus récente (rien sur vous ni sur vos disques) et, si une clé de licence a été saisie, la clé et la version, pour vérifier si la licence a été renouvelée ou remboursée. Et, si vous l’activez, Ask Rex comme décrit ci-dessus. Il n’envoie jamais le contenu de vos fichiers. Voir la <a href=\"/legal/privacy/\" hreflang=\"en\">politique de confidentialité</a>" + EN_NOTE + "."),
    ("Ai-je besoin d’une connexion Internet ?", "Non. La clé de licence est vérifiée sur votre PC. Il faut être en ligne uniquement pour acheter — et, avec une licence annuelle, le logiciel récupère tout seul votre clé renouvelée la prochaine fois qu’il démarre avec une connexion Internet."),
    ("Dans quelles langues le logiciel est-il disponible ?", "En 13 : anglais, espagnol, allemand, français, italien, portugais (Brésil), néerlandais, polonais, turc, russe, hindi, japonais et chinois (simplifié). Le logiciel suit la langue d’affichage de Windows ; vous pouvez la changer dans le menu Aide. Les rapports d’intervention sont en anglais."),
    ("Mon disque fait des clics ou n’est pas détecté. Le logiciel peut-il m’aider ?", "Non — ce sont des pannes physiques, et tout logiciel lancé sur le disque peut aggraver les dégâts. N’utilisez plus le disque et confiez-le à un laboratoire professionnel de récupération de données. " + LAB_NOTE),
]
PAGES["/hard-drive-recovery-software/"] = dict(src="2026-12-22", uk_twin=H["cot_uk"],
    title="Logiciel de récupération de données disque dur et SSD pour Windows | Data Clinic",
    desc="Récupérez les fichiers supprimés, formatés ou perdus sur disques durs, SSD et clés USB. Analyse et aperçu gratuits, Ask Rex AI, lecture seule. Dès £39.99.",
    schema=[HDD_APP, HDD_VIDEO, faq_schema(HDD_FAQ)], crumbs=[("/", T["home"]), ("/hard-drive-recovery-software/", "Recovery for Hard Drives")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Logiciel Windows · disques durs, SSD et clés USB</p>
<h1>Data Clinic Recovery for Hard Drives</h1>
<p class="lead">Récupérez les fichiers supprimés et perdus sur disques durs, SSD et clés USB — avec analyse et aperçu gratuits. Vous ne payez jamais simplement pour savoir si vos fichiers sont encore là.</p>
<div class="ctas">{dl_hdd("Télécharger gratuitement")}<a class="btn ghost" href="/pricing/">Voir les tarifs</a></div>
<p class="fine">Windows 10/11, 64 bits · nécessite les droits d’administrateur · version {H['version']} · 13 langues, dont le français</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Résultats d’analyse avec aperçu, filtres et dossiers" width="1400" height="724" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Analyse et aperçu gratuits</span><span>Uniquement en lecture</span><span>État vérifié avant chaque analyse</span><span>Ask Rex AI</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Ce qu’il fait</p><h2>Trois façons de récupérer vos fichiers</h2>
<p class="intro">Il récupère les fichiers des disques USB externes et des clés USB, ainsi que des disques internes — sauf celui qui démarre Windows.</p></div>
<div class="cards">
<div class="card"><div class="ico">⚡</div><h3>Analyse rapide</h3><p>Lit les tables de fichiers du disque (NTFS, exFAT, FAT32, ainsi qu’APFS, HFS+ et HFS du Mac) et récupère tout type de fichier qui y figure encore — documents, e-mails, photos, vidéos, fichiers de projet — avec ses nom et dossier d’origine, y compris les fichiers déjà supprimés de la corbeille.</p></div>
<div class="card"><div class="ico">🔍</div><h3>Analyse approfondie</h3><p>Lit d’abord les tables de fichiers, puis tout le disque, et reconnaît les fichiers d’après leur contenu — pour les disques formatés et les tables de fichiers endommagées. Elle trouve toujours au moins ce que trouve une analyse rapide.</p></div>
<div class="card"><div class="ico">🧬</div><h3>Image d’un disque fragile</h3><p>Copie une seule fois dans un fichier image un disque qui commence à montrer des problèmes, pour que chaque analyse travaille sur la copie. Les secteurs illisibles sont consignés, et une image interrompue reprend où elle s’était arrêtée. L’image est gratuite.</p></div>
</div>
<p class="center muted small" style="margin-top:26px">L’analyse approfondie reconnaît JPEG, PNG, GIF, TIFF, BMP, WebP, Photoshop, HEIC, les RAW Canon, Nikon et Sony, Adobe DNG, MP4, MOV, AVI, MKV/WebM, WMV, MP3, WAV, FLAC, M4A, WMA, Ogg/Opus, PDF, Word, Excel, PowerPoint, OpenDocument, Outlook PST/OST et MSG, ZIP, RAR, 7-Zip et ISO — et vous pouvez ajouter des signatures pour vos propres types de fichiers.</p>
</div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI</p>
<h2>Dites avec vos mots ce que vous avez perdu</h2>
<p>Une fenêtre de discussion s’ouvre à côté des écrans habituels. Décrivez ce que vous voulez retrouver, et Rex propose un plan : quelle analyse lancer et quels fichiers sélectionner. Une partie du nom suffit — <i>« projet laurie »</i> trouve <i>« Laurie's Project File.txt »</i>.</p>
<ul class="ticks">
<li><b>Rien ne démarre avant votre oui</b> — et avant que vous acceptiez, la liste des fichiers montre exactement ceux que Rex sélectionnerait.</li>
<li><b>Accompagné jusqu’à vos fichiers enregistrés.</b> À chaque écran, Rex vous dit sur quel bouton appuyer et l’entoure d’un cadre vert. Il n’appuie jamais lui-même sur rien.</li>
<li><b>La sécurité est assurée par le logiciel.</b> Un disque défaillant ne reçoit aucun plan ; un disque qui présente des signes d’alerte est d’abord copié en image ; on n’écrit jamais sur le disque.</li>
<li><b>Confidentiel par conception.</b> Désactivé jusqu’à ce que vous l’activiez. Les fichiers, leur contenu et la liste des noms de fichiers ne sont jamais envoyés.</li>
</ul>
<p class="note">Gratuit pour planifier et analyser, avec une limite quotidienne — récupérer des fichiers nécessite une licence. Rex fonctionne avec Claude, le modèle d’IA d’Anthropic, et n’est pas disponible là où le service d’Anthropic n’est pas proposé. Les suggestions d’une IA peuvent être fausses — c’est pourquoi le logiciel vérifie chaque plan et attend votre oui.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Rex propose un plan pour un dossier supprimé" width="488" height="882" loading="lazy"></div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Comment ça marche</p><h2>Quatre étapes. Seule la dernière est payante.</h2></div>
<div class="steps">
<div class="step"><h3>Choisir le disque</h3><p>Installez, branchez le disque et sélectionnez-le. Son rapport d’état est vérifié aussitôt ; si le disque signale une défaillance, tout s’arrête là (avec <a href="#failing-drive">une exception pour les SSD NVMe</a>).</p><span class="tag">Gratuit</span></div>
<div class="step"><h3>Rechercher les fichiers</h3><p>Le logiciel vous recommande une méthode — en général une analyse rapide, ou d’abord une image si le disque présente des signes d’alerte. L’analyse approfondie et l’image se trouvent dans les autres options.</p><span class="tag">Gratuit</span></div>
<div class="step"><h3>Choisir les fichiers</h3><p>Parcourez les résultats avec miniatures, dossiers et filtres. Les fichiers qui ne peuvent pas être récupérés sont masqués par défaut.</p><span class="tag">Gratuit</span></div>
<div class="step"><h3>Enregistrer les fichiers</h3><p>Choisissez un autre disque comme destination. C’est là — et seulement là — que vous saisissez votre clé de licence.</p><span class="tag pay">Licence nécessaire</span></div>
</div>
{how_video("recovery-for-hard-drives", "hdd-how-it-works", 9.2, "Expliqué en 90 secondes")}
<div class="split" style="margin-top:56px">
<div class="shot"><img src="/img/hdd-01-drive-picker.jpg" alt="Le sélecteur de disque n’affiche que les disques qui peuvent être lus sans risque" width="925" height="511" loading="lazy"></div>
<div><h3>Impossible de se tromper de disque</h3><p class="muted">Le sélecteur n’affiche que les disques qui peuvent être lus sans risque. Le disque qui démarre Windows n’apparaît jamais — il ne peut donc jamais être analysé ni modifié —, et les fichiers récupérés ne peuvent être enregistrés que sur un autre disque. C’est imposé par le logiciel, pas un simple conseil.</p>
<h3>Des extras gratuits</h3><p class="muted">Détails des fichiers et affichage hexadécimal en lecture seule, un rapport d’intervention imprimable (PDF) avec les données d’état du disque et la liste des fichiers, l’export CSV, la table SMART complète, et des résultats d’analyse enregistrés que vous pouvez rouvrir plus tard sans relancer d’analyse.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Tarifs</p><h2>Les mêmes fonctions pour tous. Vous choisissez la durée.</h2>
<p class="intro">Chaque licence comprend tout ce qui précède et débloque aussi <a href="/photo-video-repair/">Photo &amp; Video Repair</a>. Vous recevez votre clé de licence par e-mail juste après le paiement.</p></div>
{price_cards('hdd_page')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Paiement sécurisé par Stripe. Les licences sont vendues via Onelink (ou « Link »), le service de revendeur officiel (merchant of record) de Stripe, qui gère le paiement, les taxes et les reçus. <a href="/pricing/">Détails des tarifs et remboursements →</a></p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Honnête sur les limites</p><h2>Ce qu’aucun logiciel ne peut faire</h2></div>
<div class="limits">
<div class="limit"><h3>Les données écrasées sont perdues</h3><p>Si un disque a réutilisé l’espace d’un fichier supprimé, aucun logiciel ne peut le récupérer. Ce logiciel vous le dit fichier par fichier, au lieu de vendre de faux espoirs.</p></div>
<div class="limit"><h3>Les SSD effacent les fichiers supprimés</h3><p>Sur un SSD, les fichiers supprimés sont généralement effacés définitivement par le disque lui-même en quelques minutes (TRIM), et un formatage rapide efface tout le disque. Le logiciel signale ces fichiers comme effacés par le disque.</p></div>
<div class="limit"><h3>Le chiffrement a besoin de ses clés</h3><p>Les fichiers chiffrés avec EFS de Windows sont illisibles sans la clé du compte utilisateur d’origine. Les disques BitLocker ne peuvent pas être lus. Les volumes Mac chiffrés avec FileVault sont détectés mais ne peuvent pas être lus.</p></div>
<div class="limit" id="failing-drive"><h3>Un disque défaillant relève du laboratoire</h3><p>Il fait des clics, n’est pas détecté ou son rapport d’état indique qu’il est défaillant — c’est un travail pour un laboratoire professionnel, pas pour un logiciel. Le logiciel vous le dit et s’arrête. Une exception : si le seul défaut signalé par un SSD NVMe est d’avoir enregistré des erreurs de données, vous êtes averti et pouvez quand même l’analyser ou en créer une image, à vos risques. Cela ne s’applique jamais aux disques durs. <a href="/guides/is-my-hard-drive-failing/">Les signes d’un disque défaillant →</a></p></div>
</div>
</div></section>

<section><div class="wrap center">
<p class="eyebrow blue">Nouveautés</p><h2>Version {H['version']} · {_rel(H['released'])}</h2>
<p class="intro">{WHATSNEW}</p>
<p><a href="/download/">Page de téléchargement, sommes de contrôle et aide à l’installation →</a></p>
</div></section>
{faq_block(HDD_FAQ, "Questions fréquentes")}
{band("Voyez ce qui peut être récupéré — avant de payer", f"Téléchargement gratuit pour Windows 10 et 11. Version {H['version']}.", dl_hdd("Télécharger gratuitement"))}
""")

# ================================================================ CARD PRODUCT  (English original: 2026-12-24)
CARD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
              "name": "Data Clinic Memory Card Recovery : comment ça marche",
              "description": "Comment le logiciel gratuit Data Clinic Memory Card Recovery analyse une carte SD ou microSD, affiche les photos supprimées en miniatures, les ouvre en aperçu, les enregistre dans un dossier de votre PC et vous prévient si la carte a une panne physique.",
              "thumbnailUrl": SITE + "/img/memory-card-recovery-video-poster.jpg", "contentUrl": SITE + "/img/memory-card-recovery-how-it-works.mp4",
              "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M6S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
CARD_FAQ = [
    ("Est-ce vraiment gratuit ?", "Oui — pas de version d’essai, pas d’achats dans l’application, pas d’inscription."),
    ("Avec quelles cartes fonctionne-t-il ?", "Avec les cartes mémoire SD et microSD formatées en FAT32 ou exFAT — c’est le cas de presque toutes les cartes d’appareils photo, de drones et de smartphones. Branchez la carte avec un lecteur de cartes."),
    ("Fonctionne-t-il avec une clé USB, un disque dur ou un SSD ?", "Non — il est conçu uniquement pour les cartes mémoire et n’affiche même pas les disques de votre PC. Pour les clés USB, les disques durs et les SSD, utilisez <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a> (qui peut aussi analyser une carte placée dans un lecteur de cartes USB)."),
    ("Quels types de fichiers peut-il récupérer ?", "Une analyse rapide récupère tout type de fichier supprimé qui figure encore dans la table de fichiers de la carte, avec son nom et son dossier d’origine. Une analyse approfondie — pour les cartes formatées et les tables de fichiers endommagées — reconnaît 17 formats : JPEG, PNG, GIF, TIFF, HEIC, CR2, CR3, NEF, ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF et Word (.docx). Les résultats d’une analyse approfondie reviennent sans leurs noms d’origine."),
    ("Certaines de mes photos sont signalées comme endommagées. Pourquoi ?", "Chaque photo trouvée par une analyse approfondie est vérifiée du début à la fin. Les photos endommagées sont signalées comme telles et affichées telles qu’elles seront réellement enregistrées — jamais sous forme de miniature propre. Si beaucoup de photos d’une carte sont endommagées, c’est peut-être la carte elle-même qui est défaillante ; l’application vous dit alors de ne plus l’utiliser."),
    ("Existe-t-il une version Mac ?", "Pas encore — il fonctionne sous Windows 10 et 11 (64 bits)."),
    ("Pourquoi Windows affiche-t-il un avertissement au lancement ?", "C’est Microsoft SmartScreen, qui se méfie de tout logiciel récemment publié, quel que soit son éditeur. L’installateur est signé numériquement par Data Clinic Ltd : cliquez sur « Informations complémentaires », vérifiez que l’éditeur indiqué est Data Clinic Ltd, puis cliquez sur « Exécuter quand même »."),
    ("Ma carte affiche 0 Mo ou n’est pas détectée.", "C’est généralement une panne physique qu’aucun logiciel ne peut réparer — et essayer d’autres logiciels peut l’aggraver. N’utilisez plus la carte. " + LAB_NOTE),
]
PAGES["/memory-card-recovery-software/"] = dict(src="2026-12-24", uk_twin=CARD["cot_uk"],
    title="Récupération de carte SD gratuite : logiciel pour Windows | Data Clinic",
    desc="Logiciel gratuit pour récupérer les photos et vidéos supprimées ou formatées sur cartes SD et microSD. Lecture seule, sans inscription. Windows 10/11.",
    schema=[CARD_APP, CARD_VIDEO, faq_schema(CARD_FAQ)], crumbs=[("/", T["home"]), ("/memory-card-recovery-software/", "Recovery for Memory Cards")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Logiciel Windows gratuit · cartes SD et microSD</p>
<h1>Data Clinic Recovery for Memory Cards</h1>
<p class="lead">Photos ou vidéos perdues sur une carte mémoire ? Un logiciel gratuit, créé par les ingénieurs de Data Clinic, pour les cartes SD et microSD des appareils photo, drones et smartphones. Sans inscription, sans piège.</p>
<div class="ctas">{dl_card(f"Télécharger gratuitement — {CARD['size']}")}<a class="btn ghost" href="/guides/recover-deleted-photos-sd-card/">Comment l’utiliser</a></div>
<p class="fine">Windows 10/11, 64 bits · version {CARD['version']} · signé par Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/mc-device-picker.jpg" alt="Choisissez la carte mémoire à analyser : le logiciel n’affiche que les cartes amovibles et ne les modifie jamais" width="980" height="380" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>100 % gratuit</span><span>Sans inscription</span><span>Uniquement en lecture</span><span>Chaque photo vérifiée</span></div></div>

<section><div class="wrap">
<div class="center"><h2>Trois étapes simples</h2></div>
<div class="steps three">
<div class="step"><h3>Brancher la carte</h3><p>Utilisez un lecteur de cartes sur votre PC Windows. Seules les cartes amovibles apparaissent — les disques de votre PC ne sont jamais touchés.</p></div>
<div class="step"><h3>Analyser</h3><p>Une <b>analyse rapide</b> retrouve les fichiers récemment supprimés avec leurs noms ; une <b>analyse approfondie</b> retrouve les photos et vidéos d’une carte formatée ou dont la table de fichiers est endommagée.</p></div>
<div class="step"><h3>Enregistrer</h3><p>Prévisualisez ce qui a été trouvé et enregistrez-le sur un autre disque — jamais sur la carte.</p></div>
</div>
{how_video("memory-card-recovery", "card-how-it-works", 6.1, "Expliqué en une minute")}
</div></section>

<section class="alt"><div class="wrap split">
<div>
<h2>Honnête sur ce qu’il trouve</h2>
<ul class="ticks">
<li><b>Chaque photo vérifiée du début à la fin.</b> Les photos endommagées sont signalées comme telles et affichées telles qu’elles seront réellement enregistrées — jamais sous forme de miniature propre.</li>
<li><b>Vous prévient si la carte est défaillante.</b> Si beaucoup de photos d’une carte sont endommagées, l’application vous indique que la carte elle-même est peut-être défaillante et qu’il ne faut plus l’utiliser.</li>
<li><b>Lecture seule.</b> Il n’écrit jamais sur la carte analysée, ne la répare pas et ne la formate pas.</li>
</ul>
<h3>L’analyse approfondie reconnaît 17 formats</h3>
<p class="muted">Photos : JPEG, PNG, GIF, TIFF, HEIC · RAW : Canon CR2 et CR3, Nikon NEF, Sony ARW, Adobe DNG · Vidéo : MP4, MOV, AVI · Audio : MP3, WAV · Documents : PDF, Word (.docx).</p>
</div>
<div>
<div class="limits one">
<div class="limit"><h3>Les photos écrasées sont perdues</h3><p>Arrêtez tout de suite d’utiliser la carte — chaque nouvelle photo peut écraser une photo que vous voulez récupérer.</p></div>
<div class="limit"><h3>L’analyse approfondie ne retrouve pas les noms</h3><p>Les fichiers trouvés par une analyse approfondie reviennent sans leurs noms ni leurs dossiers d’origine, et les vidéos fragmentées peuvent être incomplètes.</p></div>
<div class="limit"><h3>Une panne physique relève du laboratoire</h3><p>Une carte qui affiche 0 Mo, n’est pas détectée ou renvoie sans cesse des erreurs a une panne matérielle — aucun logiciel ne peut la réparer.</p></div>
</div>
</div>
</div></section>

<section><div class="wrap center">
<h2>Des fichiers sur un disque dur, un SSD ou une clé USB ?</h2>
<p class="intro">Les clés USB contiennent beaucoup de types de fichiers que le logiciel pour cartes ne recherche pas — tableurs, présentations, archives. Utilisez plutôt <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> : analyse et aperçu gratuits.</p>
<p class="intro">La vidéo de la carte ne se lit plus après une coupure d’alimentation de l’appareil photo, de la dashcam ou du drone ? <a href="/guides/repair-corrupted-mp4-video/">Comment réparer une vidéo MP4 ou MOV endommagée →</a></p>
<p class="intro">Des photos récupérées à moitié grises, ou qui ne s’ouvrent pas ? <a href="/guides/jpeg-photo-wont-open/">Comment réparer une photo JPEG →</a> · <a href="/guides/raw-photo-wont-open/">Un fichier RAW qui ne s’ouvre pas →</a> · <a href="/guides/recovered-photos-wont-open/">Des photos récupérées qui ne s’ouvrent pas →</a></p>
<p class="muted small">Nouveautés de la {CARD['version']} ({_rel(CARD['released'])}) : arrêter une analyse approfondie pouvait faire perdre les fichiers déjà trouvés ; ils sont désormais conservés et affichés dans la liste. Les aperçus d’une analyse précédente pouvaient continuer à se charger et ralentir la suivante ; c’est corrigé. Dans le menu d’aide, le signalement d’un problème propose maintenant des motifs à cocher et explique dans quels cas la cause vient généralement des données de la carte, et non du programme.</p>
<p class="muted small">Version 1.1.0 (28/10/2026) : cartes mémoire uniquement (les clés USB relèvent de Recovery for Hard Drives) ; l’analyse approfondie vérifie chaque photo du début à la fin et signale honnêtement celles qui sont endommagées ; nouvel écran de résultats avec filtres et conseils.</p>
</div></section>
{faq_block(CARD_FAQ, "Questions fréquentes")}
{band("Récupérez vos photos — gratuitement", "Windows 10 et 11, 64 bits. Sans inscription.", dl_card("Télécharger gratuitement"))}
""")

# ================================================================ LICENCE page (after payment) (English original: 2026-12-22)
# Swapped into the English /licence/ body (pages.LICENCE_BODY); build.py fails if an English string disappears.
LICENCE_TITLE = "Merci pour votre commande — Data Clinic Recovery for Hard Drives"
LICENCE_DESC = "Votre clé de licence pour Data Clinic Recovery for Hard Drives."
LICENCE_REPL = [
    ("<h1>Thank you for your order</h1>", "<h1>Merci pour votre commande</h1>"),
    ('<p class="intro">Your key is on its way…</p>', '<p class="intro">Votre clé arrive…</p>'),
    ('<p class="intro">Your licence key:</p>', '<p class="intro">Votre clé de licence :</p>'),
    ('id="ty-copy">Copy licence key</button>', 'id="ty-copy">Copier la clé de licence</button>'),
    ('<p id="ty-how">Open Data Clinic Recovery for Hard Drives, choose <b>Help → Licence…</b> (or enter it on the <b>Save files</b> step), paste the key and press <b>Apply key</b>. We\'ve also emailed it to you.</p>',
     '<p id="ty-how">Ouvrez Data Clinic Recovery for Hard Drives, allez dans la fenêtre de licence (dans le menu <b>Aide</b> ou à l’étape d’<b>enregistrement des fichiers</b>), collez la clé et validez. Nous vous l’avons aussi envoyée par e-mail.</p>'),
    ('<p class="intro">Your key is in your email.</p>', '<p class="intro">Votre clé vous attend dans votre boîte e-mail.</p>'),
    ("Your key will arrive by email within a few minutes. If it hasn't come in 30 minutes, contact",
     "Votre clé arrivera par e-mail d’ici quelques minutes. Si elle n’est pas là au bout de 30 minutes, écrivez à"),
    ('Download Data Clinic Recovery for Hard Drives</a>', 'Télécharger Data Clinic Recovery for Hard Drives</a>'),
    ("Bought a licence for Mac? Mac keys start DCHM- and work in the Mac programs only; your licence email has the Mac download link.",
     "Vous avez acheté une licence pour Mac ? Les clés Mac commencent par DCHM- et ne fonctionnent que dans les logiciels Mac ; le lien de téléchargement Mac figure dans l’e-mail de votre licence."),
    ("TYPES={personal_28d:'Personal licence (28 days)',personal_1y:'Personal licence (1 year)',business_1y:'Business licence (1 year)'}",
     "TYPES={personal_28d:'Licence particulier (28 jours)',personal_1y:'Licence particulier (1 an)',business_1y:'Licence entreprise (1 an)'}"),
    ("var mo=['January','February','March','April','May','June','July','August','September','October','November','December'];return (+m[3])+' '+mo[+m[2]-1]+' '+m[1]",
     "var mo=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];return (+m[3])+' '+mo[+m[2]-1]+' '+m[1]"),
    # " (" → " pour Mac (": "Licence particulier pour Mac (1 an)", "Licence entreprise pour Mac (1 an)".
    ("TYPES[t].replace('licence','licence for Mac'):'Licence for Mac'", "TYPES[t].replace(' (',' pour Mac ('):'Licence pour Mac'"),
    ("'Open the Data Clinic program on your Mac and paste the key where it asks for your licence key. Mac keys work in the Mac programs only. We’ve also emailed it to you, with the Mac download link.'",
     "'Ouvrez le logiciel Data Clinic sur votre Mac et collez la clé là où votre clé de licence est demandée. Les clés Mac ne fonctionnent que dans les logiciels Mac. Nous vous l’avons aussi envoyée par e-mail, avec le lien de téléchargement Mac.'"),
    ("'Renews automatically on '+fmt(j.renews)):'Renews automatically each year.'", "'Renouvellement automatique le '+fmt(j.renews)):'Renouvellement automatique chaque année.'"),
    ("'Valid until '+fmt(j.expires)+' (does not renew)'", "'Valable jusqu’au '+fmt(j.expires)+' (non renouvelée)'"),
    ("b.textContent='Copied ✓'", "b.textContent='Copiée ✓'"),
]

# ================================================================ GUIDES (English original: 2026-12-24)
# Translated from the English guides as they stood on 2026-12-24 ("src"). Same slugs as guides.py.
G_LAB = (f'Le laboratoire de Data Clinic se trouve au Royaume-Uni (<a href="{CO_UK}/">dataclinic.co.uk</a>) ; '
         'dans les autres pays, choisissez un laboratoire professionnel de récupération de données près de chez vous.')

G_STOP = ('<div class="callout warn"><b>Arrêtez-vous si le disque a une panne physique.</b> S’il fait des clics, grince ou bipe, '
          'si Windows ne le détecte pas ou l’affiche avec 0 Mo, ou s’il se déconnecte sans cesse, il a une panne matérielle. '
          'N’importe quel logiciel peut alors aggraver la situation — <a href="/guides/is-my-hard-drive-failing/">lisez d’abord ceci</a>.</div>')

G_STEPS = """<ol class="numbered">
<li><b>Téléchargez et installez</b> <a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> sur un <i>autre</i> disque que celui que vous voulez récupérer.</li>
<li><b>Choisissez le disque.</b> Branchez-le et sélectionnez-le dans la liste. Le logiciel lit aussitôt son rapport d’état ; si le disque signale une défaillance, il s’arrête là (avec <a href="/hard-drive-recovery-software/#failing-drive">une exception pour les SSD NVMe</a>).</li>
<li><b>Recherchez les fichiers.</b> {scan}</li>
<li><b>Choisissez les fichiers.</b> Parcourez les résultats avec aperçus, dossiers et filtres, et cochez ce dont vous avez besoin. Chaque fichier indique s’il est vraiment récupérable. L’analyse et l’aperçu sont gratuits.</li>
<li><b>Enregistrez les fichiers</b> — sur un autre disque. Seule cette étape nécessite une licence.</li>
</ol>"""

GUIDES = [
# ------------------------------------------------------------------ corbeille
dict(slug="recover-deleted-files-recycle-bin", product="hdd", src="2026-12-24", published="2026-12-28",
 title="Corbeille vidée ? Récupérer des fichiers supprimés (même avec Maj+Suppr)",
 h1="Récupérer des fichiers après avoir vidé la corbeille ou utilisé Maj+Suppr",
 desc="Corbeille vidée ou Maj+Suppr ? Ce qu’il faut vérifier d’abord, pourquoi ne plus utiliser le disque, et comment récupérer les fichiers sous Windows — limites comprises.",
 answer="Quand vous videz la corbeille ou appuyez sur Maj+Suppr, le fichier n’est pas effacé tout de suite d’un disque dur : Windows marque simplement l’espace comme libre, et le fichier reste là jusqu’à ce que quelque chose de nouveau soit écrit par-dessus. Arrêtez d’utiliser le disque, vérifiez les sauvegardes ci-dessous, puis analysez le disque avec un logiciel de récupération depuis un autre ordinateur ou un autre disque. Sur un SSD, la réponse honnête est différente — voir les limites.",
 body=f"""
<h2>D’abord : vérifiez les endroits où Windows garde des copies</h2>
<ul>
<li><b>La corbeille elle-même</b>, si vous ne l’avez pas encore vidée : faites un clic droit sur le fichier et choisissez <i>Restaurer</i>.</li>
<li><b>OneDrive, Google Drive ou Dropbox</b> : chaque service a sa propre corbeille ou sa vue des fichiers supprimés sur son site, et conserve généralement les fichiers 30 jours ou plus.</li>
<li><b>L’Historique des fichiers ou un disque de sauvegarde</b> : faites un clic droit sur le dossier qui contenait le fichier et choisissez <i>Propriétés → Versions précédentes</i>.</li>
</ul>

<h2>Ensuite : n’écrivez plus rien sur le disque</h2>
<p>Chaque fichier que vous enregistrez, téléchargez ou installez peut atterrir exactement là où se trouve encore votre fichier supprimé. N’installez pas le logiciel de récupération sur ce disque et n’y enregistrez pas les fichiers récupérés.</p>
<div class="callout"><b>Le fichier était sur le disque C: ?</b> Recovery for Hard Drives n’analyse jamais le disque sur lequel Windows fonctionne — les lectures et écritures permanentes de Windows mettraient vos fichiers en danger. Éteignez l’ordinateur, retirez le disque et branchez-le sur un autre PC Windows avec un adaptateur USB, où il pourra être analysé sans risque. Si ce n’est pas faisable, demandez à quelqu’un qui s’y connaît ou à un professionnel.</div>

<h2>Récupérer les fichiers avec Recovery for Hard Drives</h2>
{G_STEPS.format(scan="Lancez une <b>analyse rapide</b>. Elle lit les tables de fichiers du disque et liste les fichiers supprimés avec leurs noms et dossiers d’origine — y compris ceux retirés de la corbeille sur les disques NTFS, exFAT et FAT32. Si ce que vous cherchez n’y est pas, essayez une <b>analyse approfondie</b> (dans les autres options d’analyse), qui retrouve aussi les fichiers d’après leur contenu.")}
<p>Vous ne savez pas où chercher ? Activez <b>Ask Rex AI</b> et décrivez ce qui manque — <i>« le dossier Comptabilité 2025 que j’ai supprimé hier »</i>. Rex propose un plan, et rien ne démarre sans votre accord.</p>
<p>Vous avez déjà essayé un autre logiciel comme Recuva sans rien trouver ? <a href="/guides/recuva-not-finding-files/">Pourquoi une analyse revient vide, et quand un second logiciel peut aider →</a></p>

<h2>Les limites, honnêtement</h2>
<ul>
<li><b>Les fichiers écrasés sont perdus.</b> Si de nouvelles données ont été écrites par-dessus un fichier supprimé, aucun logiciel ne peut le récupérer. Le logiciel signale ces fichiers au lieu de faire semblant.</li>
<li><b>Les SSD effacent généralement les fichiers supprimés en quelques minutes.</b> La plupart des ordinateurs portables ont aujourd’hui un SSD, qui nettoie lui-même les données supprimées (TRIM). Le logiciel le vérifie et signale ces fichiers comme « effacés par le disque ». <a href="/guides/ssd-deleted-files-trim/">Pourquoi les SSD sont différents →</a></li>
<li><b>Les fichiers récupérés portent la date du jour</b>, pas leur date d’origine.</li>
</ul>
""",
 faq=[("Maj+Suppr supprime-t-il un fichier définitivement ?", "Il contourne la corbeille, mais sur un disque dur les données restent en place jusqu’à ce qu’elles soient écrasées — c’est pourquoi on peut souvent les récupérer. Sur un SSD, le disque les efface généralement lui-même en quelques minutes."),
      ("De combien de temps est-ce que je dispose pour récupérer un fichier supprimé ?", "Sur un disque dur, jusqu’à ce que quelque chose l’écrase — quelques minutes sur un disque système très sollicité, ou des mois sur un disque externe que vous n’utilisez pas. Arrêtez d’utiliser le disque dès que vous remarquez la perte."),
      ("Peut-on récupérer des fichiers supprimés sans logiciel ?", "Seulement à partir d’une copie : la corbeille, le dossier des fichiers supprimés d’un service cloud, l’Historique des fichiers ou une autre sauvegarde. Si tout est vide, il vous faut un logiciel de récupération."),
      ("L’analyse est-elle gratuite ?", "Oui. L’analyse et l’aperçu sont gratuits ; une licence n’est nécessaire que pour enregistrer les fichiers récupérés.")]),
# ------------------------------------------------------------------ RAW
dict(slug="drive-shows-raw", product="hdd", src="2026-12-24", published="2026-12-28",
 title="Disque en RAW ? Récupérer les données sans formater",
 h1="Disque affiché en RAW ? Récupérez vos fichiers sans le formater",
 desc="Disque en RAW dans la Gestion des disques, et Windows veut le formater ? Pourquoi cela arrive, ce qu’il ne faut pas faire, et comment copier les fichiers en sécurité.",
 answer="Un disque apparaît en RAW quand Windows ne reconnaît pas son système de fichiers — généralement parce qu’il est endommagé, que le disque a été débranché pendant une écriture, ou qu’il est dans un format que Windows ne lit pas (un disque Mac, par exemple). Les fichiers sont en général toujours là. Ne le formatez pas et ne lancez pas CHKDSK ; analysez-le avec un logiciel de récupération et copiez les fichiers sur un autre disque.",
 body=f"""
<h2>Pourquoi un disque passe en RAW</h2>
<ul>
<li><b>Un système de fichiers endommagé</b> — souvent après avoir débranché le disque sans « Retirer le périphérique en toute sécurité », ou après une coupure de courant.</li>
<li><b>Un disque formaté sur Mac</b> (APFS ou HFS+) branché sur un PC Windows. Windows l’affiche en RAW ou illisible — le disque va bien. <a href="/guides/read-mac-drive-on-windows/">Lire un disque Mac sous Windows →</a></li>
<li><b>Un disque défaillant</b> qui n’arrive plus à lire sa propre table de fichiers. S’il est lent, fait des clics ou se déconnecte, c’est la cause.</li>
</ul>
{G_STOP}

<h2>Ce qu’il ne faut pas faire</h2>
<ul>
<li><b>Ne cliquez pas sur « Formater le disque »</b> quand Windows le propose.</li>
<li><b>Ne lancez pas CHKDSK.</b> Windows peut le suggérer, et il lui arrive de « réparer » un système de fichiers endommagé en supprimant les parties qu’il ne comprend pas — vos fichiers compris.</li>
<li><b>N’initialisez pas et ne repartitionnez pas le disque</b> dans la Gestion des disques.</li>
</ul>

<h2>Récupérer les fichiers</h2>
{G_STEPS.format(scan="Commencez par l’analyse recommandée. Une <b>analyse rapide</b> sait lire des tables de fichiers que Windows ne comprend plus — y compris APFS, HFS+ et HFS du Mac — et liste les fichiers avec leurs noms et dossiers. Si la table de fichiers est trop endommagée, une <b>analyse approfondie</b> lit tout le disque et retrouve les fichiers d’après leur contenu.")}
<p>Une fois vos fichiers copiés en lieu sûr, vous pouvez formater le disque et le réutiliser — à condition que son rapport d’état soit bon.</p>

<h2>Les limites, honnêtement</h2>
<ul><li>Si le disque est en RAW parce qu’il est défaillant, un logiciel n’est pas le bon outil — le disque doit aller en laboratoire. {G_LAB}</li>
<li>Les disques chiffrés avec BitLocker peuvent aussi apparaître en RAW ; Recovery for Hard Drives ne peut pas lire BitLocker.</li></ul>
""",
 faq=[("Peut-on réparer un disque RAW sans perdre de données ?", "Copiez d’abord les fichiers avec un logiciel de récupération, puis formatez le disque. Chercher à le « réparer » directement met les fichiers en danger."),
      ("CHKDSK répare-t-il un disque RAW ?", "En général, il indique qu’il ne peut pas s’exécuter sur un disque RAW. S’il s’exécute quand même sur un disque endommagé, il peut supprimer ce qu’il n’arrive pas à rattacher — ne l’utilisez donc pas avant que vos fichiers soient en sécurité."),
      ("Mon disque externe est en RAW sous Windows mais fonctionne sur Mac.", "Il est alors formaté pour Mac. Windows ne sait pas lire APFS ni HFS+, mais Recovery for Hard Drives oui — et il peut copier les fichiers sur un disque Windows.")]),
# ------------------------------------------------------------------ disque externe
dict(slug="recover-deleted-files-external-hard-drive", product="hdd", src="2026-12-24", published="2026-12-28",
 title="Disque dur externe : récupérer des fichiers supprimés",
 h1="Récupérer des fichiers supprimés sur un disque dur externe",
 desc="Fichiers supprimés d’un disque dur externe ou d’un disque USB ? Où ils peuvent encore être, pourquoi ne plus utiliser le disque, et comment les récupérer sous Windows.",
 answer="Les fichiers supprimés d’un disque dur externe y sont généralement encore, jusqu’à ce qu’ils soient écrasés — et les disques externes se récupèrent souvent bien, parce qu’ils servent moins que le disque principal. Ne copiez plus rien dessus, vérifiez la corbeille, puis analysez le disque avec un logiciel de récupération.",
 body=f"""
<h2>Vérifiez d’abord la corbeille — selon le type de disque</h2>
<p>Windows traite les <b>disques durs</b> externes comme les disques internes : les fichiers supprimés normalement vont dans la corbeille, regardez donc là en premier. Les fichiers supprimés d’une <b>clé USB</b> contournent la corbeille et disparaissent immédiatement. Dans les deux cas, Maj+Suppr contourne la corbeille.</p>

<h2>N’utilisez plus le disque</h2>
<p>N’y enregistrez, copiez ou téléchargez plus rien. Laissez-le débranché jusqu’à ce que vous puissiez l’analyser, et enregistrez les fichiers récupérés sur un autre disque.</p>
{G_STOP}

<h2>Récupérer les fichiers</h2>
{G_STEPS.format(scan="Lancez une <b>analyse rapide</b> : elle liste les fichiers supprimés qui figurent encore dans la table de fichiers du disque, avec leurs noms et dossiers. S’il en manque, une <b>analyse approfondie</b> parcourt en plus tout le disque à la recherche du contenu des fichiers. Si le disque présente des signes d’alerte, le logiciel propose <b>d’en créer d’abord une image</b> — de le copier une fois dans un fichier — pour qu’un disque fragile ne soit pas relu sans cesse.")}

<h2>Les SSD externes sont différents</h2>
<p>Les SSD portables effacent souvent eux-mêmes les fichiers supprimés en quelques minutes (TRIM). Le logiciel vérifie chaque fichier supprimé et signale ceux que le disque a déjà effacés. <a href="/guides/ssd-deleted-files-trim/">En savoir plus sur les SSD →</a></p>

<h2>Les limites, honnêtement</h2>
<ul><li>Personne ne peut récupérer des fichiers écrasés.</li>
<li>Un disque qui fait des clics, n’est pas détecté ou se déconnecte doit aller en laboratoire. {G_LAB}</li></ul>
""",
 faq=[("Les fichiers supprimés d’un disque dur externe vont-ils dans la corbeille ?", "Pour un disque dur externe, en général oui. Pour une clé USB, non — ils sont supprimés immédiatement."),
      ("Peut-on récupérer les fichiers d’un disque dur externe tombé par terre ?", "S’il fait maintenant des clics, n’est pas détecté ou émet des bruits inhabituels, n’utilisez aucun logiciel — une chute endommage souvent les têtes de lecture. C’est un travail de laboratoire."),
      ("Cela fonctionne-t-il avec Seagate, WD, Toshiba et les autres marques ?", "Oui — pour des fichiers supprimés, la marque ne compte pas. Ce qui compte, c’est que le disque fonctionne encore.")]),
# ------------------------------------------------------------------ disque Mac sous Windows
dict(slug="read-mac-drive-on-windows", product="hdd", src="2026-12-24", published="2026-12-28",
 title="Lire un disque Mac sous Windows 10/11 (APFS et HFS+)",
 h1="Lire un disque Mac sous Windows et en copier les fichiers",
 desc="Windows veut formater votre disque Mac ? Surtout pas. Lisez les disques APFS et HFS+ sous Windows 10/11 et copiez les fichiers. Analyse et aperçu gratuits.",
 answer="Windows ne sait pas lire les disques formatés sur Mac (APFS, HFS+ ou HFS) : il les affiche comme illisibles ou vous propose de les formater — ne le faites pas. Le disque va bien. Recovery for Hard Drives lit les disques Mac sous Windows et copie les fichiers sur un disque Windows, y compris les fichiers supprimés sur le Mac tant qu’une ancienne copie de la table de fichiers existe encore.",
 body=f"""
<h2>Pourquoi Windows ne peut pas l’ouvrir</h2>
<p>Les Mac utilisent leurs propres systèmes de fichiers : <b>APFS</b> sur les Mac récents et <b>HFS+</b> (« Mac OS étendu ») sur les plus anciens et sur beaucoup de disques Time Machine. Windows ne prend en charge ni l’un ni l’autre, et affiche donc le disque en RAW ou vous dit qu’il faut le formater. <b>Cliquez sur Annuler.</b></p>

<h2>Copier les fichiers sous Windows</h2>
{G_STEPS.format(scan="Lancez une <b>analyse rapide</b>. Elle lit directement APFS, HFS+ et HFS, et liste tous les fichiers encore présents sur le disque avec leurs noms et dossiers. Les fichiers Mac supprimés reviennent avec leur nom tant qu’une ancienne copie de la table de fichiers existe encore (APFS et HFS+).")}
<p>Les fichiers récupérés sont enregistrés sur un disque Windows (NTFS ou exFAT) et utilisables tout de suite.</p>

<h2>Limites</h2>
<ul>
<li>Les volumes <b>chiffrés avec FileVault</b> sont détectés mais ne peuvent pas être lus.</li>
<li>Certains fichiers qu’Apple stocke compressés peuvent ne pas revenir ; les <b>Fusion Drive</b> APFS nécessitent un laboratoire.</li>
<li>Le logiciel fonctionne uniquement sous Windows — il n’existe pas encore de version Mac.</li>
</ul>
<p>Si, à l’avenir, vous voulez simplement échanger des fichiers entre Mac et PC, formatez un disque en <b>exFAT</b> — les deux systèmes savent le lire et y écrire.</p>
""",
 faq=[("Windows peut-il lire un disque dur Mac ?", "Pas sans logiciel supplémentaire. Windows ne prend en charge ni APFS ni HFS+."),
      ("Peut-on récupérer sous Windows des fichiers supprimés d’un disque Mac ?", "Souvent oui : les fichiers Mac supprimés reviennent avec leur nom tant qu’une ancienne copie de la table de fichiers existe encore (APFS et HFS+). Si le disque Mac est un SSD interne, le disque efface généralement lui-même les fichiers supprimés."),
      ("Le logiciel modifie-t-il quelque chose sur le disque Mac ?", "Non. Il lit le disque strictement en lecture seule et enregistre les fichiers sur un autre disque.")]),
# ------------------------------------------------------------------ photos carte SD
dict(slug="recover-deleted-photos-sd-card", product="card", src="2026-12-24", published="2026-12-28",
 title="Carte SD : récupérer des photos supprimées (outil gratuit)",
 h1="Récupérer des photos supprimées ou formatées sur une carte SD",
 desc="Photos supprimées ou carte SD / microSD formatée ? N’utilisez plus la carte, puis récupérez photos et vidéos gratuitement sous Windows. Ce qui marche, et ce qui ne marche pas.",
 answer="Retirez tout de suite la carte de l’appareil photo ou du téléphone — chaque nouvelle photo peut écraser une photo que vous voulez récupérer. Branchez-la ensuite sur un PC Windows avec un lecteur de cartes et analysez-la avec le logiciel gratuit Data Clinic Recovery for Memory Cards : analyse rapide pour les photos supprimées, analyse approfondie pour une carte formatée.",
 body=f"""
<h2>Faites d’abord ceci</h2>
<ul>
<li><b>N’utilisez plus la carte.</b> Ne prenez plus de photos et ne la formatez pas dans l’appareil.</li>
<li><b>Utilisez un lecteur de cartes</b> sur un PC sous Windows 10 ou 11. Un téléphone ou un appareil photo relié par câble ne peut souvent pas être analysé directement.</li>
</ul>

<h2>Récupérer les photos — gratuitement</h2>
<ol class="numbered">
<li><b>Téléchargez</b> le logiciel gratuit <a href="/memory-card-recovery-software/">Data Clinic Recovery for Memory Cards</a> et installez-le sur votre PC (pas sur la carte).</li>
<li><b>Branchez la carte.</b> Seules les cartes mémoire amovibles apparaissent — les disques de votre PC ne sont jamais touchés.</li>
<li><b>Analyse rapide</b> pour les fichiers récemment supprimés. Elle retrouve tout type de fichier qui figure encore dans la table de fichiers de la carte, avec ses nom et dossier d’origine.</li>
<li><b>Analyse approfondie</b> si la carte a été formatée ou si l’analyse rapide ne trouve pas tout. Elle reconnaît 17 formats : JPEG, PNG, GIF, TIFF, HEIC, Canon CR2/CR3, Nikon NEF, Sony ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF et Word.</li>
<li><b>Enregistrez</b> les photos sur votre PC — jamais sur la carte.</li>
</ol>
<p>Chaque photo trouvée par l’analyse approfondie est vérifiée entièrement. Les photos endommagées sont signalées comme telles et affichées telles qu’elles seront réellement enregistrées — vous savez donc ce que vous obtenez.</p>

<h2>Les limites, honnêtement</h2>
<ul>
<li>Les photos écrasées ne peuvent pas être récupérées.</li>
<li>Les résultats de l’analyse approfondie reviennent sans leurs noms de fichiers d’origine.</li>
<li>Les vidéos stockées en plusieurs morceaux peuvent revenir incomplètes. Une vidéo récupérée qui ne se lit pas peut parfois encore être réparée — <a href="/guides/repair-corrupted-mp4-video/">réparer un fichier MP4 ou MOV endommagé →</a></li>
<li>Une photo récupérée qui s’ouvre à moitié grise, ou pas du tout, peut parfois aussi être réparée — <a href="/guides/jpeg-photo-wont-open/">réparer un JPEG qui ne s’ouvre pas →</a></li>
<li>Un fichier RAW d’appareil photo récupéré (CR2, NEF, ARW, DNG) qui ne s’ouvre pas ? <a href="/guides/raw-photo-wont-open/">Sauvez l’image qu’il contient →</a></li>
<li>Beaucoup de photos ou de vidéos récupérées qui ne s’ouvrent pas ? <a href="/guides/recovered-photos-wont-open/">Pourquoi les fichiers récupérés reviennent abîmés, et ce qui peut être réparé →</a></li>
<li>Une carte qui affiche <b>0 Mo</b>, n’est pas détectée ou renvoie sans cesse des erreurs a une panne physique — aucun logiciel ne peut la réparer. Si beaucoup de photos récupérées sont endommagées, c’est peut-être la carte elle-même qui est défaillante ; ne l’utilisez plus.</li>
</ul>
<p>Des formats RAW d’appareils qui ne figurent pas ci-dessus, ou une carte dans un lecteur USB avec d’autres types de fichiers ? <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> peut aussi analyser une carte dans un lecteur de cartes et reconnaît beaucoup plus de formats.</p>
""",
 faq=[("Peut-on récupérer des photos après avoir formaté une carte SD ?", "Souvent oui, si vous n’avez pas pris de nouvelles photos depuis. Lancez une analyse approfondie."),
      ("Le logiciel pour cartes mémoire est-il vraiment gratuit ?", "Oui — pas de période d’essai, pas d’inscription et pas d’options payantes dans le logiciel."),
      ("Peut-on récupérer des photos de la mémoire interne d’un téléphone ?", "Pas avec ce logiciel — il fonctionne avec les cartes SD et microSD amovibles. La mémoire interne des téléphones est chiffrée et demande d’autres méthodes."),
      ("Fonctionne-t-il sur Mac ?", "Pas encore — il fonctionne sous Windows 10 et 11.")]),
]
GUIDES_INDEX = dict(title="Guides de récupération de données : disques supprimés, formatés et RAW | Data Clinic",
                    desc="Guides pas à pas d’une société de récupération de données : fichiers supprimés, disques formatés et RAW, disques Mac sous Windows, SSD, cartes mémoire et disques défaillants.",
                    h1="Guides de récupération de données",
                    intro="Écrits par des gens dont le métier est de récupérer des données — y compris quand un logiciel n’est pas la solution.",
                    more=f'D’autres guides, pour l’instant en anglais : <a href="{SITE}/guides/" hreflang="en">tous les guides</a>.')
GUIDE_UI = {
    "repair": ("Réparez vos photos et vos vidéos", "Diagnostic et aperçu gratuits sous Windows 10 et 11. Vos originaux ne sont jamais modifiés.", "Télécharger Photo &amp; Video Repair",
               '<aside class="side"><div class="sidebox"><h3>Photo &amp; Video Repair</h3><p>Répare les fichiers JPEG, RAW d’appareil photo et MP4/MOV. Diagnostic et aperçu gratuits. Les originaux ne sont jamais modifiés.</p>',
               "Télécharger et essayer gratuitement", '<p class="small"><a href="/photo-video-repair/">Comment ça marche →</a></p></div></aside>'),
    "hdd": ("Voyez gratuitement ce qui peut être récupéré", "Analyse et aperçu gratuits sous Windows 10 ou 11. Vous ne payez que pour enregistrer les fichiers.", "Télécharger Recovery for Hard Drives",
            '<aside class="side"><div class="sidebox"><h3>Recovery for Hard Drives</h3><p>Analyse et aperçu gratuits. Lit seulement, n’écrit jamais. Vérifie d’abord l’état du disque.</p>',
            "Télécharger gratuitement", '<p class="small"><a href="/hard-drive-recovery-software/">Comment ça marche →</a></p></div></aside>'),
    "card": ("Récupérez vos photos — gratuitement", "Data Clinic Recovery for Memory Cards. Windows 10 ou 11.", "Télécharger gratuitement",
             '<aside class="side"><div class="sidebox"><h3>Recovery for Memory Cards</h3><p>Gratuit pour les cartes SD et microSD. Sans inscription.</p>',
             "Télécharger gratuitement", '<p class="small"><a href="/memory-card-recovery-software/">Comment ça marche →</a></p></div></aside>'),
    "_eyebrow": "Guide", "_short": "En bref :", "_faq": "Questions fréquentes",
}
