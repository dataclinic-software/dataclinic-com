"""Core pages for dataclinic.com (English)."""
from layout import *

H = HDD
LAB_NOTE = (f'Data Clinic\'s own lab is in the UK (<a href="{CO_UK}/">dataclinic.co.uk</a>). '
            'Elsewhere, take the drive to a professional data recovery lab near you — and stop using it until then.')

HDD_APP = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": H["name"],
           "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
           "softwareVersion": H["version"], "downloadUrl": H["installer"], "fileSize": H["size"],
           "url": SITE + "/hard-drive-recovery-software/", "image": SITE + "/img/hdd-02-results-screen.jpg",
           "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"},
           "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "url": SITE + "/pricing/"}
                      for n, p in [("Free scan and preview", "0"), ("Personal licence, 28 days", "39.99"),
                                   ("Personal licence, 1 year", "69.99"), ("Business licence, 1 year", "149")]],
           "featureList": ["Quick scan with original names and folders", "Deep scan by file content",
                           "Imaging of struggling drives", "Drive health (SMART) check before scanning",
                           "Reads Mac APFS, HFS+ and HFS drives on Windows", "Ask Rex AI assistant",
                           "Strictly read-only"]}
CARD_APP = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": CARD["name"],
            "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
            "softwareVersion": CARD["version"], "downloadUrl": CARD["installer"], "fileSize": CARD["size"],
            "url": SITE + "/memory-card-recovery-software/", "isAccessibleForFree": True,
            "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"},
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}}

PRICE_CARDS = lambda src: f"""<div class="prices">
<div class="price"><h3>Personal — 28 days</h3><div class="amt">£39.99</div><div class="per">One-off. Never renews.</div>
<ul><li>A single recovery job on your own drives</li><li>Everything the software does</li><li>Changed your mind? Refund within 14 days</li></ul>
<a class="btn line" href="{pay_link('personal_28d', src)}">Buy — £39.99</a></div>
<div class="price best"><h3>Personal — 1 year</h3><div class="amt">£69.99</div><div class="per">Renews yearly · we email you before it does · cancel any time</div>
<ul><li>Your own drives, all year</li><li>Everything the software does</li><li>Recovery promise: 30 days</li><li>Costs less than two 28-day licences</li></ul>
<a class="btn" href="{pay_link('personal_1y', src)}">Buy — £69.99</a></div>
<div class="price"><h3>Business — 1 year</h3><div class="amt">£149</div><div class="per">Renews yearly · we email you before it does · cancel any time</div>
<ul><li>PC repair shops, IT support and other businesses</li><li>Commercial use on customers' drives</li><li>Up to 3 PCs at one business</li><li>Your business name on the job report</li></ul>
<a class="btn line" href="{pay_link('business_1y', src)}">Buy — £149</a></div>
</div>"""

# ---------------------------------------------------------------- HOME
HOME = page("/", "Data Recovery Software for Windows — See Your Files Before You Pay | Data Clinic",
            "Recover deleted, formatted and lost files from hard drives, SSDs, USB sticks and memory cards. Free scan and preview, Ask Rex AI, strictly read-only. From a data recovery company working since 2002.",
            f"""
{tab_hero([("hdd", "Hard drives", "Free scan · from £39.99"), ("card", "Memory cards", "Free"), ("health", "Drive health", "Free"), ("repair", "Photo &amp; video repair", "Free check and preview")], [
f"""<div>
<div class="rexpill"><b>NEW</b> Ask Rex AI — describe what you've lost in your own words</div>
<p class="eyebrow">Data recovery software for Windows</p>
<h1>Get your lost files back. <em>See them before you pay.</em></h1>
<p class="lead">Data recovery software written by a data recovery company. It finds deleted and lost files on hard drives, SSDs, USB sticks and memory cards — and it knows when a drive needs more than software.</p>
<div class="ctas">{dl_hdd()}<a class="btn ghost" href="/hard-drive-recovery-software/">About Recovery for Hard Drives</a></div>
<p class="fine">Windows 10/11 (64-bit) · free scan and preview · licences from £39.99, shown in your currency at checkout</p>
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Scan results with previews, folders and an honest verdict for every file" width="1400" height="724" fetchpriority="high"></div>""",
f"""<div>
<p class="eyebrow">Free Windows software · SD and microSD cards</p>
<h2 class="h1">Lost photos or videos from a memory card? <em>Get them back free.</em></h2>
<p class="lead">A free tool from the engineers at Data Clinic for SD and microSD cards from cameras, drones and phones. No registration, no catches.</p>
<div class="ctas">{dl_card(f"Free download — {CARD['size']}")}<a class="btn ghost" href="/memory-card-recovery-software/">About Recovery for Memory Cards</a></div>
<p class="fine">Windows 10/11, 64-bit · version {CARD['version']} · signed by Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-memory-cards.jpg" alt="Choose the memory card to scan: the tool lists only removable cards and never changes them" width="980" height="380" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Free Windows tool · hard drives, SSDs and USB drives</p>
<h2 class="h1">Is your drive about to fail? <em>Find out in plain words — free.</em></h2>
<p class="lead">The Data Clinic Drive Health Check reads each drive's own health report and tells you whether it's healthy, needs backing up now, or should not be used at all. It never writes to, repairs or formats any drive.</p>
<div class="ctas">{dl_health(f"Free download — {HEALTH['size']}")}<a class="btn ghost" href="/drive-health-check/">About Drive Health Check</a></div>
<p class="fine">Windows 10/11, 64-bit · version {HEALTH['version']} · signed by Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-health-check.jpg" alt="Drive Health Check listing every drive in a PC with its verdict" width="1280" height="520" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Data Clinic Photo &amp; Video Repair · Windows</p>
<h2 class="h1">Photos or videos that won't open? <em>Repair them.</em></h2>
<p class="lead">Repairs corrupted JPEG photos, camera RAW files and MP4/MOV videos — even videos cut off when the camera or phone lost power. See the result before you save. Your originals are never changed.</p>
<div class="ctas">{dl_repair(f"Download free — {REPAIR['size']}")}<a class="btn ghost" href="/photo-video-repair/">About Photo &amp; Video Repair</a></div>
<p class="fine">Free to check and preview · Windows 10/11, 64-bit · version {REPAIR['version']} · signed by Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-photo-video-repair.jpg" alt="Photo &amp; Video Repair checking a list of photos and videos and saying what can be saved" width="1264" height="825" loading="lazy"></div>"""],
"Our products")}
<div class="wrap">{NOT_WINDOWS}</div>
<div class="trust"><div class="wrap"><span>Free scan and preview</span><span>Strictly read-only</span><span>Checks drive health first</span><span>13 languages</span><span>Since 2002</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Our software</p><h2>Four products, each built for its job</h2></div>
<div class="prods">
<a class="prod" href="/hard-drive-recovery-software/"><div class="pshot"><img src="/img/card-hard-drives.jpg" alt="" width="925" height="511" loading="lazy"></div>
<div class="body"><p class="kind">Recovery software</p><h3>Recovery for Hard Drives</h3><p>Hard drives, SSDs and USB memory sticks — deleted files, formatted drives, RAW drives and Mac drives on Windows. Ask Rex AI built in.</p>
<div class="foot"><span class="pill">Free scan · licences from £39.99</span><span class="go">View product →</span></div></div></a>
<a class="prod" href="/memory-card-recovery-software/"><div class="pshot"><img src="/img/card-memory-cards.jpg" alt="" width="980" height="380" loading="lazy"></div>
<div class="body"><p class="kind">Recovery software</p><h3>Recovery for Memory Cards</h3><p>SD and microSD cards from cameras, drones and phones — deleted and formatted photos and videos.</p>
<div class="foot"><span class="pill free">Completely free</span><span class="go">View product →</span></div></div></a>
<a class="prod" href="/drive-health-check/"><div class="pshot"><span class="badge">New: Drive Health Monitor</span><img src="/img/card-health-check.jpg" alt="" width="1280" height="520" loading="lazy"></div>
<div class="body"><p class="kind">Drive health</p><h3>Drive Health Check</h3><p>Is a drive about to fail? Checks every hard drive, SSD and USB drive in your PC and gives a plain verdict. Never writes to a drive.</p>
<div class="foot"><span class="pill free">Completely free</span><span class="go">View product →</span></div></div></a>
<a class="prod" href="/photo-video-repair/"><div class="pshot"><span class="badge">New</span><img src="/img/card-photo-video-repair.jpg" alt="" width="1264" height="825" loading="lazy"></div>
<div class="body"><p class="kind">File repair</p><h3>Photo &amp; Video Repair</h3><p>Photos or videos that won't open, or open broken? Repairs damaged JPEGs and MP4/MOV videos — including videos recorded when a camera or phone lost power. Never changes your originals.</p>
<div class="foot"><span class="pill">Free diagnosis and preview · included with every licence</span><span class="go">View product →</span></div></div></a>
</div>
<p class="center muted small">Not sure? <a href="/which-software/">Answer two questions</a> and we'll point you to the right one.</p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">What it recovers</p><h2>When the drive works but the files are gone</h2>
<p class="intro">Deleted by mistake, formatted, or a drive Windows suddenly can't read — if the drive itself still works, this is where to start.</p></div>
<div class="cards">
<div class="card"><div class="ico">🗑️</div><h3>Deleted files</h3><p>Shift+Delete, an emptied Recycle Bin, a folder gone missing — found with original names and folders wherever the drive's file tables still list them.</p><a href="/guides/recover-deleted-files-recycle-bin/">Guide →</a></div>
<div class="card"><div class="ico">💽</div><h3>Formatted drives</h3><p>A deep scan reads the whole drive and recognises dozens of file types by their content — photos, video, music, documents, email and archives.</p><a href="/guides/recover-formatted-hard-drive/">Guide →</a></div>
<div class="card"><div class="ico">⚠️</div><h3>"You need to format the disk"</h3><p>Drives showing as RAW, or with a damaged file system, can usually be read without formatting — and the files copied off safely.</p><a href="/guides/you-need-to-format-the-disk/">Guide →</a></div>
<div class="card"><div class="ico">🍎</div><h3>Mac drives on Windows</h3><p>Reads Mac APFS, HFS+ and HFS drives that Windows can't open, and copies the files off — no Mac needed.</p><a href="/guides/read-mac-drive-on-windows/">Guide →</a></div>
<div class="card"><div class="ico">🔌</div><h3>External drives and USB sticks</h3><p>External hard drives, SSDs and USB memory sticks, plus internal drives other than the one Windows runs from.</p><a href="/guides/recover-deleted-files-external-hard-drive/">Guide →</a></div>
<div class="card"><div class="ico">📷</div><h3>Memory cards</h3><p>Deleted or formatted photos and videos on SD and microSD cards — with our free memory card tool.</p><a href="/guides/recover-deleted-photos-sd-card/">Guide →</a></div>
</div></div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI · in Recovery for Hard Drives</p>
<h2>Just say what you've lost</h2>
<p>Press <b>Ask Rex AI</b> and describe it the way you'd tell a person — <i>"my deleted folder called Dave"</i>, <i>"all my photos from last summer"</i>, <i>"Windows says my drive needs formatting and I'm scared"</i>.</p>
<ul class="ticks">
<li>Rex explains what's probably wrong and proposes a plan — which scan to run and which files to pick.</li>
<li>Nothing starts until you press <b>Yes</b>. Rex never presses anything himself.</li>
<li>The software checks every plan against its own safety rules — a failing drive gets no plan at all.</li>
<li>Off until you turn it on. Your files, their contents and the list of file names are never sent.</li>
</ul>
<p class="note">Free for planning and scanning within a daily limit. Powered by Claude, Anthropic's AI model; not offered where Anthropic's service isn't available.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Ask Rex proposing a plan to recover a deleted folder" width="488" height="882" loading="lazy"></div>
</div></section>

<section><div class="wrap split rev">
<div class="shot"><img src="/img/hdd-03-drive-health-smart.jpg" alt="Drive health check shown before any scan" width="1120" height="430" loading="lazy"></div>
<div>
<p class="eyebrow blue">Written by a data recovery company</p>
<h2>Software that knows when to stop</h2>
<p>Most recovery software will happily scan a dying drive until it's beyond saving. Ours was written by the engineers at Data Clinic, who have recovered data from failed drives since 2002 — so it behaves the way they would.</p>
<ul class="ticks">
<li><b>Health check first.</b> It reads the drive's own health report before anything is scanned, and refuses to scan a drive that reports failure (there's <a href="/hard-drive-recovery-software/#failing-drive">one NVMe SSD exception</a>).</li>
<li><b>Strictly read-only.</b> It never writes to, repairs or formats the drive it scans, and won't let you save files back onto it.</li>
<li><b>Honest verdicts.</b> Every file shows whether it can really be recovered before you pay — files that are gone are marked as gone.</li>
</ul>
</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Pricing</p><h2>Scan and preview free. Pay only to recover.</h2>
<p class="intro">Every Recovery for Hard Drives licence includes everything the software does. The memory card tool is free.</p></div>
{PRICE_CARDS('home')}
{CUR_NOTE}
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Guides</p><h2>Start with the right guide</h2></div>
<ul class="glist">
<li><a href="/guides/recover-deleted-files-recycle-bin/">Recover files deleted from the Recycle Bin or with Shift+Delete</a></li>
<li><a href="/guides/recover-formatted-hard-drive/">Recover files from a formatted hard drive</a></li>
<li><a href="/guides/drive-shows-raw/">Drive showing as RAW? Get your files back without formatting</a></li>
<li><a href="/guides/is-my-hard-drive-failing/">Is my hard drive failing? The signs, and when to stop</a></li>
<li><a href="/guides/ssd-deleted-files-trim/">Can deleted files be recovered from an SSD?</a></li>
<li><a href="/guides/">All guides →</a></li>
</ul>
</div></section>
{band("Find out what's recoverable — free", "Download, scan and preview without paying anything. Windows 10 or 11, 64-bit.", dl_hdd("Download free"))}
""", schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "Data Clinic Recovery Software", "url": SITE + "/"}])

# ---------------------------------------------------------------- HDD PRODUCT

def how_video(slug, ev, mins, mb, heading):
    return (f'<div class="pvvid" id="video"><h3>{heading}</h3><p class="muted">Real screens from the program, step by step. Captions on screen, so no sound needed.</p>\n'
            f'<video controls playsinline preload="none" width="1920" height="1080" poster="/img/{slug}-video-poster.jpg" '
            f'onplay="if(!this.dataset.p){{this.dataset.p=1;dcEv(\'dc_com_video_play\',{{video:\'{ev}\'}})}}">'
            f'<source src="/img/{slug}-how-it-works.mp4" type="video/mp4">Your browser can\'t play this video. '
            f'<a href="/img/{slug}-how-it-works.mp4">Download it ({mb} MB)</a>.</video></div>')

def video_schema(slug, name, desc, dur):
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": name, "description": desc,
            "thumbnailUrl": SITE + f"/img/{slug}-video-poster.jpg", "contentUrl": SITE + f"/img/{slug}-how-it-works.mp4",
            "uploadDate": "2026-12-03T23:30:00+00:00", "duration": dur, "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}

HDD_VIDEO = video_schema("recovery-for-hard-drives", "Data Clinic Recovery for Hard Drives – how it works",
    "How Data Clinic Recovery for Hard Drives checks a drive's health first, scans for deleted and lost files, shows how likely each file is to come back, previews them for free, saves them to a different drive, and how the Ask Rex assistant can do it for you.", "PT1M38S")
CARD_VIDEO = video_schema("memory-card-recovery", "Data Clinic Memory Card Recovery – how it works",
    "How the free Data Clinic Memory Card Recovery scans an SD or microSD card, shows deleted photos with thumbnails, previews them, saves them to a folder on your computer and warns you if the card is physically failing.", "PT1M6S")
HEALTH_VIDEO = video_schema("drive-health-check", "Data Clinic Drive Health Check – how it works",
    "How the free Data Clinic Drive Health Check gives every drive a plain verdict, explains early warning signs, runs a read-only surface test, and how the Drive Health Monitor warns you as soon as a drive starts to fail.", "PT1M")

HDD_FAQ = [
    ("Is the scan really free?", "Yes. Choosing the drive, scanning, imaging, previewing files, the job report and CSV export are all free. You only need a licence at the final step, to save recovered files."),
    ("Can this software damage my drive or make things worse?", "No. It opens the drive strictly read-only and never writes to, repairs or formats it. The one caution: if a drive is physically failing, any reading — by any software — makes the failing hardware work. That's why it checks the drive's own health report before every scan, and stops and tells you when it sees failure symptoms."),
    ("What's the difference between a quick scan and a deep scan?", "A quick scan reads the drive's file tables — fast, with names and folders. A deep scan does the same first, then reads every sector and finds files by their content, even after a format, so it always finds at least what a quick scan finds. Files found only by content come back with numbered names like Rescued_0001.jpg in a [Found by content] folder. On a large drive a deep scan takes hours; you can stop at any time and keep what has been found."),
    ("When should I use “Image the drive first”?", "Whenever a drive shows any sign of trouble — read errors, slow patches, a caution on its health report. The software reads every sector once and saves an exact copy to a file on another drive; scans then work from the copy, so the drive isn't read again and again. Imaging is free. A drive whose health report says it is failing is not imaged — that's a job for a lab. There is one exception: if an NVMe SSD's only reported fault is recorded data errors, you're warned and can choose to scan or image it anyway at your own risk. This never applies to hard disks."),
    ("Does it work on SSDs?", "It scans them, with one honest limit: most SSDs erase deleted data themselves within minutes (TRIM), and a quick format on an SSD erases the whole drive, so deleted and formatted files are usually gone for good. The software checks each deleted file and marks any the drive has erased. Files lost to a damaged file table can still be found."),
    ("Does it read Mac drives?", "Yes — APFS, HFS+ and HFS, on Windows, including files the Mac had deleted where an old copy of the file table survives (APFS and HFS+). FileVault-encrypted volumes are identified but cannot be read; APFS Fusion Drives need a lab. The software itself runs on Windows only."),
    ("Can it recover files from the drive Windows runs from?", "No. To keep that drive safe, it never appears in the drive list. To recover from it, take the drive out and connect it to another Windows PC, where it shows up like any other drive."),
    (f"What won't version {H['version']} do?", "It can't read BitLocker-encrypted drives, Windows dynamic disks (spanned or striped volumes), RAID arrays that need rebuilding from their member disks, or ReFS, Linux and FAT16 file systems. Recovered files are dated the day you recover them, not their original date. The deep scan doesn't find Fujifilm, Olympus or Panasonic raw files. The program needs administrator rights each time it starts, and the licence key is saved per Windows user."),
    ("Why might a recovered video not play?", "Videos are big, so drives often store them in fragments. A deep scan finds a video's start but can't always reassemble scattered pieces, so a recovered video may be incomplete. That's a limit of how drives store data, not something more scanning can fix."),
    ("What does Ask Rex send over the internet?", "Ask Rex is off until you turn it on. When you use it, what you type and basic job details (such as the drive's size and health and how many files were found) go through Data Clinic's server to Anthropic, the provider of the Claude AI model behind Rex. Your files, their contents and the list of file names are never sent; a file or folder name is sent only if you type it. Please don't type passwords or personal details into it."),
    ("What does the software send over the internet?", "Anonymous usage counts (version 1.1.2 and later), unless you switch them off in Settings (“Send anonymous usage counts”; off until you agree if your region is in the EU/EEA): which steps you used, the drive type and health result, rough ranges of how many files were found and recovered, and error codes. Never file or folder names, file contents, drive models or serial numbers, licence keys or anything you type. Otherwise, only what you choose to send — a problem report from the Help menu, or a contact request from the failure screen — plus two small automatic checks when it starts online: whether a newer version is available (nothing about you or your drives), and, if a licence key is entered, the key and version to check whether it has been renewed or refunded. And, if you turn it on, Ask Rex as described above. It never sends the contents of your files. See the <a href=\"/legal/privacy/\">privacy policy</a>."),
    ("Do I need to be online?", "No. The licence key is verified on your PC. You need to be online only to buy — and, for a yearly licence, the program picks up your renewed key by itself the next time it starts online."),
    ("Which languages?", "13: English, Spanish, German, French, Italian, Portuguese (Brazil), Dutch, Polish, Turkish, Russian, Hindi, Japanese and Chinese (Simplified). The software follows your Windows display language; change it in Help → Language. Job reports are in English."),
    ("My drive is clicking or isn't detected. Will this help?", "No — those are physical faults, and running any software on the drive can make things worse. Stop using it and take it to a professional data recovery lab. " + LAB_NOTE),
]

HDD_PAGE = page("/hard-drive-recovery-software/", "Hard Drive & SSD Recovery Software for Windows | Data Clinic",
                "Recover deleted, formatted and lost files from hard drives, SSDs and USB sticks on Windows. Free scan and preview, Ask Rex AI, drive health check, strictly read-only. Licences from £39.99.",
                f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Windows software · hard drives, SSDs and USB sticks</p>
<h1>Data Clinic Recovery for Hard Drives</h1>
<p class="lead">Recover deleted and lost files from hard drives, SSDs and USB memory sticks — with a free scan and preview, so you never pay to find out whether your files are there.</p>
<div class="ctas">{dl_hdd("Download free")}<a class="btn ghost" href="/pricing/">See prices</a></div>
<p class="fine">Windows 10/11, 64-bit · needs administrator rights · version {H['version']} · 13 languages</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Scan results with previews, filters and folders" width="1400" height="724" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Free scan and preview</span><span>Strictly read-only</span><span>Health check before every scan</span><span>Ask Rex AI</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">What it does</p><h2>Three ways to get files back</h2>
<p class="intro">It recovers from external USB drives and sticks, and from internal drives other than the one Windows runs from.</p></div>
<div class="cards">
<div class="card"><div class="ico">⚡</div><h3>Quick scan</h3><p>Reads the drive's file tables (NTFS, exFAT, FAT32 and Mac APFS, HFS+ and HFS) and brings back any kind of file they still list — documents, email, photos, video, project files — with original names and folders, including files emptied from the Recycle Bin.</p></div>
<div class="card"><div class="ico">🔍</div><h3>Deep scan</h3><p>Reads the file tables first, then the whole drive, recognising files by their content — for formatted drives and damaged file tables. It always finds at least what a quick scan finds.</p></div>
<div class="card"><div class="ico">🧬</div><h3>Image a struggling drive</h3><p>Copies a drive showing early trouble to an image file once, so every scan works from the copy. Unreadable sectors are mapped; interrupted images resume. Imaging is free.</p></div>
</div>
<p class="center muted small" style="margin-top:26px">Deep scan recognises JPEG, PNG, GIF, TIFF, BMP, WebP, Photoshop, HEIC, Canon, Nikon, Sony and Adobe DNG raw, MP4, MOV, AVI, MKV/WebM, WMV, MP3, WAV, FLAC, M4A, WMA, Ogg/Opus, PDF, Word, Excel, PowerPoint, OpenDocument, Outlook PST/OST and MSG, ZIP, RAR, 7-Zip and ISO — and you can add signatures for your own file types.</p>
</div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI</p>
<h2>Tell it what you've lost, in your own words</h2>
<p>A chat panel opens beside the normal screens. Describe what you want back and Rex proposes a plan: which scan to run and which files to pick. Part of a name is enough — <i>"Laurie project"</i> finds <i>"Laurie's Project File.txt"</i>.</p>
<ul class="ticks">
<li><b>Nothing starts until you press Yes</b> — and before you agree, the file list shows exactly which files Rex would tick.</li>
<li><b>Guided to your saved files.</b> Rex names the button to press on each screen and rings it in green. He never presses anything himself.</li>
<li><b>Safety stays in the software.</b> A failing drive gets no plan; a drive with warning signs is imaged first; the drive is never written to.</li>
<li><b>Private by design.</b> Off until you turn it on. Files, file contents and the list of file names are never sent.</li>
</ul>
<p class="note">Free for planning and scanning within a daily limit — recovering files needs a licence. Powered by Claude, Anthropic's AI model, and not offered where Anthropic's service isn't available. AI suggestions can be wrong — which is why the software checks every plan and waits for your Yes.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Rex proposes a plan for a deleted folder" width="488" height="882" loading="lazy"></div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">How it works</p><h2>Four steps. Only the last one costs anything.</h2></div>
<div class="steps">
<div class="step"><h3>Choose drive</h3><p>Install, plug in the drive and choose it. Its health report is checked straight away; a drive that reports failure stops here (there's <a href="#failing-drive">one NVMe SSD exception</a>).</p><span class="tag">Free</span></div>
<div class="step"><h3>Look for files</h3><p>The software recommends one way to look — usually a quick scan, or imaging first if the drive shows warning signs. Deep scan and imaging are under "Other ways".</p><span class="tag">Free</span></div>
<div class="step"><h3>Pick files</h3><p>Browse with thumbnail previews, folders and filters. Files that can't be recovered are hidden by default.</p><span class="tag">Free</span></div>
<div class="step"><h3>Save files</h3><p>Choose another drive to save to. Enter your licence key here — and only here.</p><span class="tag pay">Licence needed</span></div>
</div>
{how_video("recovery-for-hard-drives", "hdd-how-it-works", 0, 9.2, "Watch it in 90 seconds")}
<div class="split" style="margin-top:56px">
<div class="shot"><img src="/img/hdd-01-drive-picker.jpg" alt="The drive picker only lists drives that can safely be read" width="925" height="511" loading="lazy"></div>
<div><h3>It can't touch the wrong drive</h3><p class="muted">The picker only lists drives that can safely be read. The drive Windows runs from never appears, so it can never be scanned or changed — and recovered files can only be saved to a different drive. Enforced, not just advised.</p>
<h3>Free extras</h3><p class="muted">File details and a read-only hex view, a printable job report (PDF) with the drive's health data and the file list, CSV export, the full SMART table, and saved scan results you can reopen later without rescanning.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Pricing</p><h2>One feature set. Choose how long you need it.</h2>
<p class="intro">Every licence includes everything above, and also unlocks <a href="/photo-video-repair/">Photo &amp; Video Repair</a>. Your licence key arrives by email straight after payment.</p></div>
{PRICE_CARDS('hdd_page')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Secure checkout by Stripe. Licences are sold through Onelink (or "Link"), Stripe's merchant-of-record service, which handles payment, tax and receipts. <a href="/pricing/">Pricing details and refunds →</a></p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Honest about the limits</p><h2>What no software can do</h2></div>
<div class="limits">
<div class="limit"><h3>Overwritten data is gone</h3><p>When a drive has re-used the space a deleted file occupied, no software can bring it back. This software tells you, file by file, rather than selling false hope.</p></div>
<div class="limit"><h3>SSDs erase deleted files</h3><p>On an SSD, deleted files are usually erased by the drive itself within minutes (TRIM), and a quick format erases the whole drive. The software marks such files "erased by the drive".</p></div>
<div class="limit"><h3>Encryption needs its keys</h3><p>Windows EFS files come back unreadable without the original account's key. BitLocker drives can't be read. FileVault-encrypted Mac volumes are named but cannot be read.</p></div>
<div class="limit" id="failing-drive"><h3>A failing drive needs a lab</h3><p>Clicking, not detected, or a health report that says failing — that's a job for a professional lab, not software. The software says so and stops. There is one exception: if an NVMe SSD's only reported fault is recorded data errors, you're warned and can choose to scan or image it anyway at your own risk. This never applies to hard disks. <a href="/guides/is-my-hard-drive-failing/">Signs of a failing drive →</a></p></div>
</div>
</div></section>

<section><div class="wrap center">
<p class="eyebrow blue">What's new</p><h2>Version {H['version']} · {H['released']}</h2>
<p class="intro">{H['whatsnew']}</p>
<p><a href="/download/">Download page, checksums and installation help →</a></p>
</div></section>
{faq_block(HDD_FAQ)}
{band("See what's recoverable — before you pay", f"Free download for Windows 10 and 11. Version {H['version']}.", dl_hdd("Download free"))}
""", uk_twin=H["cot_uk"], schema=[HDD_APP, HDD_VIDEO, faq_schema(HDD_FAQ)],
                crumbs=[("/", "Home"), ("/hard-drive-recovery-software/", "Recovery for Hard Drives")])

# ---------------------------------------------------------------- CARD PRODUCT
CARD_FAQ = [
    ("Is it really free?", "Yes — no trial, no upsell inside the app, no registration."),
    ("Which cards does it work on?", "SD and microSD memory cards formatted FAT32 or exFAT, which is how virtually all camera, drone and phone cards are formatted. Connect the card with a card reader."),
    ("Will it work on a USB stick, hard drive or SSD?", "No — it's built for memory cards only and won't even show your PC's own drives. For USB sticks, hard drives and SSDs, use <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a> (a card in a USB card reader can also be scanned there)."),
    ("Which file types can it recover?", "A quick scan recovers any type of deleted file the card's file table still lists, with its original name and folder. A deep scan — for formatted cards and damaged file tables — recognises 17 formats: JPEG, PNG, GIF, TIFF, HEIC, CR2, CR3, NEF, ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF and Word (.docx). Deep-scan results come back without their original names."),
    ("Some of my photos are marked as damaged. Why?", "Every photo found by a deep scan is checked all the way through. Damaged photos are marked as damaged and shown as they'll actually be saved, never as a clean thumbnail. If many photos on a card are damaged, the card itself may be failing — the app tells you to stop using it."),
    ("Is there a Mac version?", "Not yet — it runs on Windows 10 and 11 (64-bit)."),
    ("Why does Windows show a warning when I run it?", "That's Microsoft SmartScreen, which is cautious about newly released software whoever published it. The installer is digitally signed by Data Clinic Ltd — click “More info”, check the publisher says Data Clinic Ltd, then “Run anyway”."),
    ("My card shows 0 MB or isn't recognised.", "That's usually physical failure, which no software can fix — and trying more tools can make things worse. Stop using the card. " + LAB_NOTE),
]
CARD_PAGE = page("/memory-card-recovery-software/", "Free Memory Card & SD Card Recovery Software for Windows | Data Clinic",
                 "Free software to recover deleted and formatted photos and videos from SD and microSD cards. Read-only, no registration, checks every photo for damage. Windows 10/11.",
                 f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Free Windows software · SD and microSD cards</p>
<h1>Data Clinic Recovery for Memory Cards</h1>
<p class="lead">Lost photos or videos from a memory card? A free tool from the engineers at Data Clinic for SD and microSD cards from cameras, drones and phones. No registration, no catches.</p>
<div class="ctas">{dl_card(f"Free download — {CARD['size']}")}<a class="btn ghost" href="/guides/recover-deleted-photos-sd-card/">How to use it</a></div>
<p class="fine">Windows 10/11, 64-bit · version {CARD['version']} · signed by Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/mc-device-picker.jpg" alt="Choose the memory card to scan: the tool lists only removable cards and never changes them" width="980" height="380" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>100% free</span><span>No registration</span><span>Strictly read-only</span><span>Every photo checked for damage</span></div></div>

<section><div class="wrap">
<div class="center"><h2>Three simple steps</h2></div>
<div class="steps three">
<div class="step"><h3>Connect the card</h3><p>Use a card reader on your Windows PC. Only removable cards show up — your PC's own drives are never touched.</p></div>
<div class="step"><h3>Scan</h3><p>A <b>quick scan</b> finds recently deleted files with their names; a <b>deep scan</b> finds photos and videos on a formatted card or one with a damaged file table.</p></div>
<div class="step"><h3>Save</h3><p>Preview what was found and save it to a different drive — never back onto the card.</p></div>
</div>
{how_video("memory-card-recovery", "card-how-it-works", 0, 6.1, "Watch it in a minute")}
</div></section>

<section class="alt"><div class="wrap split">
<div>
<h2>Honest about what it finds</h2>
<ul class="ticks">
<li><b>Every photo checked all the way through.</b> Damaged photos are marked as damaged and shown as they'll actually be saved — never as a clean thumbnail.</li>
<li><b>Warns you about a failing card.</b> If many photos on a card are damaged, the app tells you the card itself may be failing and to stop using it.</li>
<li><b>Read-only.</b> It never writes to, repairs or formats the card being scanned.</li>
</ul>
<h3>Deep scan recognises 17 formats</h3>
<p class="muted">Photos: JPEG, PNG, GIF, TIFF, HEIC · Raw: Canon CR2 and CR3, Nikon NEF, Sony ARW, Adobe DNG · Video: MP4, MOV, AVI · Audio: MP3, WAV · Documents: PDF, Word (.docx).</p>
</div>
<div>
<div class="limits one">
<div class="limit"><h3>Overwritten photos are gone</h3><p>Stop using the card straight away — every new photo can overwrite one you're trying to recover.</p></div>
<div class="limit"><h3>Deep scan finds no names</h3><p>Files found by a deep scan come back without their original names or folders, and fragmented videos can come back incomplete.</p></div>
<div class="limit"><h3>Physical failure needs a lab</h3><p>A card that shows 0 MB, isn't recognised or gives constant errors has failed in hardware — no software can fix that.</p></div>
</div>
</div>
</div></section>

<section><div class="wrap center">
<h2>Files on a hard drive, SSD or USB stick?</h2>
<p class="intro">USB sticks hold many file types the card tool doesn't look for — spreadsheets, presentations, archives. Use <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> instead: free to scan and preview.</p>
<p class="intro">Video on the card won't play after the camera, dashcam or drone lost power? <a href="/guides/repair-corrupted-mp4-video/">How to repair a corrupted MP4 or MOV video →</a></p>
<p class="intro">Recovered photos open half grey, or won't open? <a href="/guides/jpeg-photo-wont-open/">How to repair a JPEG photo →</a> · <a href="/guides/raw-photo-wont-open/">RAW file won't open →</a> · <a href="/guides/recovered-photos-wont-open/">Recovered photos won't open →</a></p>
<p class="muted small">What's new in {CARD['version']} ({CARD['released']}): pressing Stop during a deep scan could lose the files found so far; they are now kept and listed. Previews from an earlier scan could keep loading and slow down the next one; that's fixed. Help &gt; Report a problem now has reasons to tick, and explains when the cause is usually the data on the card, not the program.</p>
<p class="muted small">Version 1.1.0 (28-10-2026): memory cards only (USB sticks are covered by Recovery for Hard Drives); deep scan checks every photo all the way through and marks damaged ones honestly; new results screen with filters and helper tips.</p>
</div></section>
{faq_block(CARD_FAQ)}
{band("Get your photos back — free", "Windows 10 and 11, 64-bit. No registration.", dl_card("Free download"))}
""", uk_twin=CARD["cot_uk"], schema=[CARD_APP, CARD_VIDEO, faq_schema(CARD_FAQ)],
                 crumbs=[("/", "Home"), ("/memory-card-recovery-software/", "Recovery for Memory Cards")])

# ---------------------------------------------------------------- PRICING
PRICING_FAQ = [
    ("Does my licence work with Photo & Video Repair?", "Yes. Data Clinic Photo & Video Repair uses the same licence key, and all three Recovery for Hard Drives licences include it. <a href=\"/photo-video-repair/\">About Photo & Video Repair →</a>"),
    ("What currency will I pay in?", "Prices are set in pounds sterling. Checkout shows the price in your own currency, with any sales tax for your country worked out automatically."),
    ("How do I get my licence key?", "By email, straight after payment. Open the software, go to Help → Licence… (or the Save files step), paste the key and press Apply key."),
    ("Which licence do I need?", "For your own drives, a Personal licence: 28 days for a single recovery job, or a year if you'd like it on hand. If you recover data for customers — a PC repair shop or IT support — you need the Business licence, which allows commercial use on up to three PCs at one business."),
    ("Can I get a refund?", "Yes. A licence can be refunded within 14 days of purchase, no questions asked. If files the software showed as recoverable come back unusable and support can't put it right, you get a full refund — within 14 days for a 28-day licence, or 30 days for a yearly one. See the <a href=\"/legal/refund-policy/\">refund policy</a>."),
    ("Do yearly licences renew automatically?", "Yes. We email you before a renewal, and you can cancel at any time. An unwanted renewal is refunded in full if you ask within 14 days. A 28-day licence never renews."),
    ("Who sells the licence?", "Licences are sold through Onelink (or “Link”), Stripe's merchant-of-record service, which handles payment, tax, receipts and refunds — your receipt will say “Sold through Onelink”. The licence itself is granted by Data Clinic Ltd."),
]
PRICING = page("/pricing/", "Pricing — Data Clinic Recovery Software",
               "Recovery for Hard Drives: free scan and preview; licences from £39.99, shown in your currency at checkout. Recovery for Memory Cards is free.",
               f"""
<section class="pagehead"><div class="wrap center"><h1>Pricing</h1>
<p class="intro">Scan and preview are always free. You only pay to save recovered files with Recovery for Hard Drives — and the memory card tool is free.</p></div></section>
<section class="tight"><div class="wrap">
<h2 class="center">Recovery for Hard Drives</h2>
{PRICE_CARDS('pricing')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Every licence includes everything the software does — quick scan, deep scan, imaging, Ask Rex and the job report. What differs is who may use it, for how long, and the business extras. Every licence also unlocks <a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap split">
<div><h2>Recovery for Memory Cards</h2><p>SD and microSD cards. <b>Free</b> — no trial, no registration, no upsell inside the app.</p>{dl_card("Free download", "btn line")}</div>
<div><h3>If the drive turns out to need a lab</h3><p class="muted">Some drives are beyond any software. If yours turns out to be physically failing, you can have a full refund. Licence holders who send the drive to Data Clinic's lab in the UK also get a lab benefit: a Personal licence fee comes off the lab's price (within 90 days of buying), and Business licences get 10% off lab jobs. Details in the <a href="/legal/refund-policy/">refund policy</a>.</p></div>
</div></section>
{faq_block(PRICING_FAQ)}
""", schema=[faq_schema(PRICING_FAQ)], crumbs=[("/", "Home"), ("/pricing/", "Pricing")])

# ---------------------------------------------------------------- CHOOSER
CHOOSER = page("/which-software/", "Which Data Recovery Software Do I Need? | Data Clinic",
               "Two questions to find the right Data Clinic recovery tool for your drive, card or USB stick — and when software isn't the answer.",
               f"""
<section class="pagehead"><div class="wrap center"><h1>Which software do I need?</h1>
<p class="intro">Two quick questions, so you download the right tool — or know when software isn't the answer.</p></div></section>
<section class="tight"><div class="wrap narrow">
<div class="chooser" id="ch">
<fieldset><legend>1. What were the files on?</legend>
<label><input type="radio" name="dev" value="card"> An SD or microSD memory card (camera, drone, phone)</label>
<label><input type="radio" name="dev" value="usb"> A USB memory stick</label>
<label><input type="radio" name="dev" value="hdd"> An external hard drive or SSD</label>
<label><input type="radio" name="dev" value="int"> A drive inside my computer</label>
<label><input type="radio" name="dev" value="mac"> A Mac or a Mac-formatted drive</label>
</fieldset>
<fieldset><legend>2. What is the drive doing?</legend>
<label><input type="radio" name="sym" value="ok"> It works — the files were deleted or the drive was formatted</label>
<label><input type="radio" name="sym" value="raw"> Windows asks me to format it, or it shows as RAW</label>
<label><input type="radio" name="sym" value="phys"> It clicks, isn't detected, shows 0 MB or keeps disconnecting</label>
</fieldset>
<div class="answer" id="ans" aria-live="polite"><p class="muted">Choose an answer to each question.</p></div>
</div>
<p class="center small" style="margin-top:14px"><b>Already have the files, but they won't open?</b> Photos that are half grey or won't open, or videos that won't play after the power went, need <a href="/photo-video-repair/">Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>At a glance</h2>
<table class="tbl"><thead><tr><th></th><th>Recovery for Hard Drives</th><th>Recovery for Memory Cards</th></tr></thead><tbody>
<tr><td>Hard drives and SSDs</td><td>✓</td><td>—</td></tr>
<tr><td>USB memory sticks</td><td>✓</td><td>—</td></tr>
<tr><td>SD and microSD cards</td><td>✓ (in a USB card reader)</td><td>✓</td></tr>
<tr><td>Mac drives (APFS, HFS+) on Windows</td><td>✓</td><td>—</td></tr>
<tr><td>File types by content (deep scan)</td><td>Dozens, plus your own</td><td>17 photo, video, audio and document formats</td></tr>
<tr><td>Drive health check, imaging, Ask Rex AI</td><td>✓</td><td>—</td></tr>
<tr><td>Price</td><td>Free scan; licence to recover</td><td>Free</td></tr>
</tbody></table>
</div></section>
<script>
(function(){{
var A={{
 card:'<h3>Recovery for Memory Cards — free</h3><p>Built for SD and microSD cards. Connect the card with a card reader.</p><a class="btn" href="/memory-card-recovery-software/">Get the memory card tool</a>',
 hdd:'<h3>Recovery for Hard Drives</h3><p>Free to scan and preview; a licence only to save the files.</p><a class="btn" href="/hard-drive-recovery-software/">Get Recovery for Hard Drives</a>',
 int:'<h3>Recovery for Hard Drives — on another PC</h3><p>The software never scans the drive Windows runs from, to keep it safe. Stop using the computer, take the drive out and connect it to another Windows PC with a USB adapter. Other internal drives can be scanned directly. If the drive is an SSD, read <a href="/guides/ssd-deleted-files-trim/">this first</a>.</p><a class="btn" href="/hard-drive-recovery-software/">Get Recovery for Hard Drives</a>',
 mac:'<h3>Recovery for Hard Drives — on a Windows PC</h3><p>The software runs on Windows and reads Mac APFS, HFS+ and HFS drives. Connect the Mac drive to a Windows PC. A Mac edition isn\\'t available yet.</p><a class="btn" href="/guides/read-mac-drive-on-windows/">Read the Mac drive guide</a>',
 raw:'<p><b>Don\\'t format it.</b> Click Cancel on the format message — formatting makes recovery harder. See <a href="/guides/you-need-to-format-the-disk/">what to do instead</a>.</p>',
 phys:'<h3>This needs a lab, not software</h3><p>Clicking, not detected, 0 MB or constant disconnects are physical faults. Running any recovery software can make them worse. Stop using the drive and take it to a professional data recovery lab. {LAB_NOTE.replace("'", "&#39;")}</p><p><a href="/guides/is-my-hard-drive-failing/">Signs of a failing drive →</a></p>'
}};
function upd(){{var d=(document.querySelector('[name=dev]:checked')||{{}}).value,s=(document.querySelector('[name=sym]:checked')||{{}}).value,o=document.getElementById('ans');
 if(!d||!s){{return}}
 if(s==='phys'){{o.innerHTML=A.phys;return}}
 var k=d==='card'?'card':(d==='usb'||d==='hdd')?'hdd':d;
 o.innerHTML=(s==='raw'?A.raw:'')+A[k];}}
document.querySelectorAll('#ch input').forEach(function(i){{i.addEventListener('change',upd)}});
}})();
</script>
""", crumbs=[("/", "Home"), ("/which-software/", "Which software do I need?")])

# ---------------------------------------------------------------- DOWNLOAD
DOWNLOAD = page("/download/", "Download Data Clinic Recovery Software for Windows",
                "Download Data Clinic Recovery for Hard Drives and the free Recovery for Memory Cards. Signed installers for Windows 10 and 11, checksums and installation help.",
                f"""
<section class="pagehead"><div class="wrap center"><h1>Downloads</h1>
<p class="intro">All four installers are digitally signed by Data Clinic Ltd. Windows 10 or 11, 64-bit.</p>{NOT_WINDOWS}</div></section>
<section class="tight"><div class="wrap">
<div class="dlrow">
<div class="dlbox"><h2>Recovery for Hard Drives</h2>
<p>Hard drives, SSDs and USB sticks. Free scan and preview; a licence to save recovered files.</p>
<p class="meta">Version {H['version']} · {H['released']} · {H['size']} · needs administrator rights</p>
{dl_hdd("Download " + H['version'])}
<p class="meta">SHA-256: <code>{H['sha256']}</code></p>
<p class="small"><a href="/hard-drive-recovery-software/">Product details</a> · What's new: {H['whatsnew']}</p></div>
<div class="dlbox"><h2>Recovery for Memory Cards</h2>
<p>SD and microSD cards. Completely free.</p>
<p class="meta">Version {CARD['version']} · {CARD['released']} · {CARD['size']}</p>
{dl_card("Download " + CARD['version'])}
<p class="meta">SHA-256: <code>{CARD['sha256']}</code></p>
<p class="small"><a href="/memory-card-recovery-software/">Product details</a></p></div>
<div class="dlbox"><h2>Drive Health Check</h2>
<p>Checks every drive's health in plain words. Completely free. Never writes to a drive.</p>
<p class="meta">Version {HEALTH['version']} · {HEALTH['released']} · {HEALTH['size']} · asks for administrator permission</p>
{dl_health("Download " + HEALTH['version'])}
<p class="meta">SHA-256: <code>{HEALTH['sha256']}</code></p>
<p class="small"><a href="/drive-health-check/">Product details</a></p></div>
<div class="dlbox"><h2>Photo &amp; Video Repair</h2>
<p>Repairs photos and videos that won't open. Free diagnosis and preview; saving needs a Data Clinic licence key.</p>
<p class="meta">Version {REPAIR['version']} · {REPAIR['released']} · {REPAIR['size']} · no administrator rights needed</p>
{dl_repair("Download " + REPAIR['version'])}
<p class="meta">SHA-256: <code>{REPAIR['sha256']}</code></p>
<p class="small"><a href="/photo-video-repair/">Product details</a></p></div>
</div>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>Installing</h2>
<ol class="numbered">
<li><b>Install on a different drive from the one you're recovering.</b> Never download or install recovery software onto the drive with the lost files — the installer could overwrite them.</li>
<li><b>Run the installer.</b> Windows asks for permission because the software reads drives directly. Check that the verified publisher shows <b>Data Clinic Ltd</b>.</li>
<li><b>If Microsoft SmartScreen appears</b> ("Windows protected your PC"), click <b>More info</b>, check the publisher says Data Clinic Ltd, then <b>Run anyway</b>. SmartScreen is cautious about newly released software whoever published it; every new version is submitted to Microsoft.</li>
<li><b>Updating.</b> When Recovery for Hard Drives starts online, it tells you if a newer version is available. Install the new version over the old one; your licence key carries over.</li>
</ol>
<p class="small muted">To check a download, run <code>certutil -hashfile &lt;file&gt; SHA256</code> in Command Prompt and compare the result with the checksums above.</p>
</div></section>
""", crumbs=[("/", "Home"), ("/download/", "Downloads")])

# ---------------------------------------------------------------- SUPPORT
SUPPORT_FAQ = [
    ("I bought a licence. Where's my key?", f"It's emailed straight after payment, usually within a few minutes. Check your spam folder. If it hasn't arrived within 30 minutes, email <a href=\"mailto:{SUPPORT_EMAIL}\">{SUPPORT_EMAIL}</a> with your order number."),
    ("How do I enter my licence key?", "Open Recovery for Hard Drives, choose Help → Licence… (or enter it on the Save files step), paste the key and press Apply key. The key is saved per Windows user, so another account on the same PC needs it entered again."),
    ("My yearly licence renewed. Do I need a new key?", "No. The program picks up the renewed key by itself the next time it starts online."),
    ("How do I cancel a yearly licence?", f"Use the link in the email we send before each renewal, or email {SUPPORT_EMAIL}. An unwanted renewal is refunded in full if you ask within 14 days."),
    ("How do I get a refund?", "Email <a href=\"mailto:customerservices@dataclinic.co.uk\">customerservices@dataclinic.co.uk</a> with your order number. Onelink/Stripe refunds your original payment method and the key is deactivated. See the <a href=\"/legal/refund-policy/\">refund policy</a>."),
    ("Windows says “Windows protected your PC”.", "That's Microsoft SmartScreen, which is cautious about new software. Click More info, check the publisher is Data Clinic Ltd, then Run anyway."),
    ("My drive doesn't appear in the list.", "The drive Windows runs from never appears, by design. Other drives may be missing if Windows can't see them at all — check Disk Management. A drive Windows doesn't detect, or that shows 0 MB, is usually physically failing: stop using it. See <a href=\"/guides/is-my-hard-drive-failing/\">signs of a failing drive</a>."),
    ("The software says my drive is failing.", "Stop using the drive — every further read can make things worse, and software can't fix physical failure. You can claim a full refund. " + LAB_NOTE),
    ("How do I send a problem report?", "In Recovery for Hard Drives, use the Help menu. The report includes your description and the program's technical log; you can save it to a file and read it before sending."),
]
SUPPORT = page("/support/", "Support — Data Clinic Recovery Software",
               "Help with licence keys, installation, SmartScreen, refunds and renewals for Data Clinic recovery software, and how to contact support.",
               f"""
<section class="pagehead"><div class="wrap center"><h1>Support</h1>
<p class="intro">Answers to common questions — and a real team behind them.</p></div></section>
<section class="tight"><div class="wrap">
<div class="cards">
<div class="card"><div class="ico">✉️</div><h3>Email support</h3><p>Write to <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Include your order number if you've bought a licence. Office hours Monday–Friday, 8am–4pm UK time (GMT/BST).</p></div>
<div class="card"><div class="ico">📥</div><h3>Downloads</h3><p>Latest versions, checksums and installation help.</p><a href="/download/">Downloads →</a></div>
<div class="card"><div class="ico">📚</div><h3>Guides</h3><p>Step-by-step help for deleted files, formatted and RAW drives, Mac drives and memory cards.</p><a href="/guides/">Guides →</a></div>
</div>
</div></section>
{faq_block(SUPPORT_FAQ, "Common questions")}
""", schema=[faq_schema(SUPPORT_FAQ)], crumbs=[("/", "Home"), ("/support/", "Support")])

# ---------------------------------------------------------------- ABOUT
ABOUT = page("/about/", "About Data Clinic — Data Recovery Software from a Data Recovery Company",
             "Data Clinic Ltd has recovered data since 2002. Our software is built from what that work has taught us: check the drive first, never write to it, and be honest about what's recoverable.",
             f"""
<section class="pagehead"><div class="wrap center"><h1>About Data Clinic</h1></div></section>
<section class="tight"><div class="wrap narrow prose">
<p>Data Clinic is a data recovery company, not a software company. Data Clinic Ltd has been recovering data in the United Kingdom since 2002: our engineers work on failed hard drives, SSDs, RAID systems, phones and memory cards every day, in our own lab.</p>
<p>Our software is built from what that work has taught us. That's why it checks a drive's health before it scans, never writes to the drive it's reading, and tells you plainly when a file is gone or a drive needs more than software. We'd rather you knew the truth before you paid than after.</p>
<h2>What we make</h2>
<ul><li><a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> — hard drives, SSDs and USB sticks, with Ask Rex AI.</li>
<li><a href="/memory-card-recovery-software/">Data Clinic Recovery for Memory Cards</a> — free, for SD and microSD cards.</li></ul>
<h2>Company details</h2>
<p>{COMPANY}.<br>Email: <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.<br>Our UK website and data recovery lab: <a href="{CO_UK}/">dataclinic.co.uk</a>.</p>
</div></section>
""", schema=[ORG], crumbs=[("/", "Home"), ("/about/", "About")])

# ---------------------------------------------------------------- LICENCE (after payment)
LICENCE_BODY = f"""
<section class="pagehead"><div class="wrap center narrow">
<h1>Thank you for your order</h1>
<div id="ty-pending"><p class="intro">Your key is on its way…</p></div>
<div id="ty-ready" hidden>
<p class="intro">Your licence key:</p>
<div class="keybox"><button class="btn" id="ty-copy">Copy licence key</button><code id="ty-key"></code></div>
<p id="ty-type" class="muted"></p><p id="ty-valid" class="muted"></p>
<p id="ty-how">Open Data Clinic Recovery for Hard Drives, choose <b>Help → Licence…</b> (or enter it on the <b>Save files</b> step), paste the key and press <b>Apply key</b>. We've also emailed it to you.</p>
</div>
<div id="ty-mail" hidden><p class="intro">Your key is in your email.</p></div>
<div id="ty-late" hidden><p class="intro">Your key will arrive by email within a few minutes. If it hasn't come in 30 minutes, contact <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</p></div>
<p style="margin-top:26px" id="ty-dlrow">{dl_hdd("Download Data Clinic Recovery for Hard Drives")}</p>
<p class="muted small" id="ty-macnote">Bought a licence for Mac? Mac keys start DCHM- and work in the Mac programs only; your licence email has the Mac download link.</p>
</div></section>
<script>
(function(){{
var API="{LICENCE_KEY_API}",TYPES={{personal_28d:'Personal licence (28 days)',personal_1y:'Personal licence (1 year)',business_1y:'Business licence (1 year)'}};
function $(i){{return document.getElementById(i)}}
function fmt(s){{var m=/^(\\d{{4}})-(\\d{{2}})-(\\d{{2}})/.exec(s||'');if(!m)return s||'';var mo=['January','February','March','April','May','June','July','August','September','October','November','December'];return (+m[3])+' '+mo[+m[2]-1]+' '+m[1]}}
var sid=null;try{{sid=new URLSearchParams(location.search).get('session')}}catch(e){{}}
var done=false;function show(id){{if(done)return;done=true;$('ty-pending').hidden=true;$(id).hidden=false}}
if(!sid){{show('ty-mail');return}}
var t0=Date.now(),fails=0;
function ready(j){{show('ty-ready');dcEv('dc_com_licence_key_shown',{{type:j.type||''}});$('ty-key').textContent=j.key;var t=j.type||'',y=!!j.renews||/1y|year/i.test(t);$('ty-type').textContent=TYPES[t]||'';
 if(j.platform==='mac'||/^DCHM-/i.test(j.key||'')){{$('ty-type').textContent=TYPES[t]?TYPES[t].replace('licence','licence for Mac'):'Licence for Mac';$('ty-how').textContent='Open the Data Clinic program on your Mac and paste the key where it asks for your licence key. Mac keys work in the Mac programs only. We’ve also emailed it to you, with the Mac download link.';$('ty-dlrow').hidden=true;$('ty-macnote').hidden=true}}else{{$('ty-macnote').hidden=true}}
 if(y){{$('ty-valid').textContent=j.renews?('Renews automatically on '+fmt(j.renews)):'Renews automatically each year.'}}else if(j.expires){{$('ty-valid').textContent='Valid until '+fmt(j.expires)+' (does not renew)'}}}}
function tick(){{if(done)return;if(Date.now()-t0>120000){{show('ty-late');return}}
 fetch(API+'?session='+encodeURIComponent(sid),{{cache:'no-store',credentials:'omit'}}).then(function(r){{if(r.status===429||r.status===400){{show('ty-late');return null}}return r.json()}}).then(function(j){{
  if(done)return;if(j&&j.status==='ready'&&j.key){{ready(j);return}}if(j&&j.status==='expired'){{show('ty-mail');return}}setTimeout(tick,3500)}})
 ['catch'](function(){{if(++fails>=3){{show('ty-late');return}}setTimeout(tick,3500)}})}}
tick();
$('ty-copy').addEventListener('click',function(){{var b=this;try{{navigator.clipboard.writeText($('ty-key').textContent).then(function(){{b.textContent='Copied ✓';dcEv('dc_com_key_copied')}})}}catch(e){{}}}});
}})();
</script>
"""
LICENCE = page("/licence/", "Thank you for your order — Data Clinic Recovery for Hard Drives",
               "Your licence key for Data Clinic Recovery for Hard Drives.", LICENCE_BODY, noindex=True)

# ---------------------------------------------------------------- LEGAL
def legal(src, path, title, desc):
    import re
    frag = open(f"legal/{src}").read()
    frag = (frag.replace('href="hard-drive-recovery-software.html"', 'href="/hard-drive-recovery-software/"')
            .replace('href="refund-policy.html"', 'href="/legal/refund-policy/"')
            .replace('href="licence-agreement.html"', 'href="/legal/licence-agreement/"')
            .replace('href="privacy.html"', 'href="/legal/privacy/"'))
    frag = re.sub(r"\s*·\s*0800 151 2207", "", frag)
    return page(path, title, desc, f'<section class="tight"><div class="wrap narrow prose legaldoc">{frag}</div></section>',
                crumbs=[("/", "Home"), (path, title.split(" — ")[0])])


REFUND = legal("refund.frag.html", "/legal/refund-policy/", "Refund policy — Data Clinic Recovery for Hard Drives",
               "Refunds for Data Clinic Recovery for Hard Drives licences: 14 days no questions asked, plus our recovery promise.")
EULA = legal("licence.frag.html", "/legal/licence-agreement/", "Licence agreement — Data Clinic Recovery for Hard Drives",
             "End-user licence agreement for Data Clinic Recovery for Hard Drives.")
PRIVACY = legal("privacy.frag.html", "/legal/privacy/", "Privacy policy — Data Clinic",
                "How Data Clinic Ltd handles personal information, including what its recovery software sends.")
PRIVACY = PRIVACY.replace('<section class="tight"><div class="wrap narrow prose legaldoc">',
                          '<section class="tight"><div class="wrap narrow prose legaldoc"><div class="note-box">'
                          '<b>This website (dataclinic.com)</b> sets no cookies unless you agree. If you choose "Yes" in the cookie '
                          'message, it uses Google Analytics cookies to count visits and see which pages help people; '
                          'you can change your mind at any time with "Cookie settings" at the bottom of every page. '
                          'Without cookies, we also count page views: just the page, the day and the website you came from, '
                          'with no IP address and nothing that identifies you. '
                          'It does not collect personal information. Downloads and some links go to our UK '
                          f'website, <a href="{CO_UK}/">dataclinic.co.uk</a>. The policy below is Data Clinic Ltd\'s '
                          'privacy policy and covers our software.</div>', 1)

NOTFOUND = page("/404.html", "Page not found — Data Clinic Recovery Software", "Page not found.",
                f"""<section class="pagehead"><div class="wrap center"><h1>Page not found</h1>
<p class="intro">That page doesn't exist — but your files might still. Try one of these:</p>
<p><a class="btn" href="/">Home</a> <a class="btn line" href="/guides/">Guides</a> <a class="btn line" href="/download/">Downloads</a></p></div></section>""",
                noindex=True)

# ---------------------------------------------------------------- DRIVE HEALTH CHECK (1.0.0 beta 25-11-2026; 1.1.0 + Monitor 27-11-2026)
# Facts only from the Software project's 1.0.0 release note. No lab mention on the .com (Chris, 25-11-2026).
HEALTH_APP = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": HEALTH["name"],
              "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
              "softwareVersion": HEALTH["version"], "downloadUrl": HEALTH["installer"], "fileSize": HEALTH["size"],
              "url": SITE + "/drive-health-check/", "image": SITE + "/img/hc-01-your-drives.jpg", "isAccessibleForFree": True,
              "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"},
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
              "featureList": ["Checks hard drives, SATA and NVMe SSDs, USB drives and the system drive",
                              "Four plain-English verdicts with reasons", "Optional read-only surface test",
                              "Save the report as a PDF", "Drive Health Monitor: warns you when a drive gets worse", "Never writes to, repairs or formats any drive", "13 languages"]}
HEALTH_FAQ = [
    ("Is the Drive Health Check really free?", "Yes. It's free to download and use, with no licence key and no time limit."),
    ("Can it damage my drive or change anything on it?", "No. It never writes to, repairs or formats any drive. It reads each drive's own health report, and the optional surface test only reads. The surface test stops by itself if the drive starts struggling, and it is never offered on a drive that is already failing."),
    ("Which drives can it check?", "Every drive in or attached to the PC: hard drives, SSDs (SATA and NVMe), USB drives, and the PC's own system drive."),
    ("What do the four verdicts mean?", "<b>Healthy</b>: the drive's report shows nothing wrong. <b>Back it up now</b>: the report shows warning signs, so copy anything important while you still can. <b>Stop using it</b>: the report shows the drive is failing, and every further use can make things worse. <b>Can't read the health report</b>: the drive didn't pass its report through to Windows. Each verdict lists its reasons in plain words, and the full report is there for experts."),
    ("Why does it say it can't read the health report?", "This is common with drives in USB cases and with memory sticks, which often don't pass the drive's health report through to Windows. It doesn't mean the drive is failing; it means the tool can't see its report."),
    ("Why does it ask for administrator permission?", "Windows only lets a program read a drive's health report if it has administrator permission, so the tool asks for it when it starts."),
    ("My drive says “Stop using it”. What should I do?", "Stop using the drive, and don't run recovery software on it — every further read of a failing drive can make things worse. If the files on it matter, take it to a professional data recovery lab."),
    ("Can it get my files back?", "No. It only checks drive health. If the drive is healthy and you've lost files, <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a> can scan for them, with a free scan and preview."),
    ("What does it send over the internet?", "Nothing about your drives or files. It checks for a newer version. It can also send anonymous usage counts, but that is off unless you tick “Send anonymous usage counts to Data Clinic”. The counts say which verdicts were shown, the type of drive and how many drives, whether a surface test was started and how it ended, and which next-step button was pressed, when a Drive Health Monitor warning was shown (the kind of change and the drive's verdict), and your answer to the Monitor question. If you switch the Monitor on, it keeps each drive's last health reading and a short history of changes on your PC only — nothing about your drives leaves the PC. The counts never include drive models, serial numbers, sizes, file names or anything you type. See the <a href=\"/legal/privacy/\">privacy policy</a>."),
    ("How do I stop the Monitor?", "Open the Health Check and untick “Watch my drives” at the top. Uninstalling the Health Check removes the Monitor too."),
    ("What do the Monitor icon colours mean?", "<b>Green</b>: no warning signs. <b>Amber</b>: back the drive up now. <b>Red</b>: stop using the drive. <b>Grey</b>: Windows can't read the drive's health report, which is common with USB cases."),
    ("Is there a Mac version?", "Not yet. This release is for Windows 10 and 11 (64-bit). A Mac version is planned after the Windows beta."),
    ("Windows says “Windows protected your PC”. Is it safe?", "The installer is signed by Data Clinic Ltd. Because it's a brand-new file, Windows may show this warning until enough people have downloaded it. Click <b>More info</b>, check the publisher says Data Clinic Ltd, then <b>Run anyway</b>."),
]
HEALTH_PAGE = page("/drive-health-check/", "Free Drive Health Check for Windows — Is Your Drive Failing? | Data Clinic",
                   "Free Windows tool that checks every hard drive, SSD and USB drive in your PC and tells you in plain words if it's healthy or failing. Never writes to a drive.",
                   f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Free Windows tool · hard drives, SSDs and USB drives</p>
<h1>Is your drive about to fail? <em>Find out in plain words — free.</em></h1>
<p class="lead">The Data Clinic Drive Health Check reads each drive's own health report and tells you whether it's healthy, needs backing up now, or should not be used at all. It never writes to, repairs or formats any drive.</p>
<div class="ctas">{dl_health(f"Free download — {HEALTH['size']}")}<a class="btn ghost" href="#verdicts">What it tells you</a></div>
<p class="fine">Windows 10/11, 64-bit · asks for administrator permission · version {HEALTH['version']} · signed by Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/hc-01-your-drives.jpg" alt="Drive Health Check listing every drive in a PC with its verdict: three marked Healthy and a USB stick marked Can't read the health report" width="1280" height="520" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Free, no licence key</span><span>Never writes to a drive</span><span>HDD, SSD, NVMe and USB</span><span>PDF report</span><span>13 languages</span></div></div>

<section id="verdicts"><div class="wrap">
<div class="center"><h2>One plain verdict for every drive</h2>
<p class="intro">It checks every drive in or attached to the PC — hard drives, SSDs (SATA and NVMe), USB drives and the PC's own system drive — by reading the health report each drive keeps about itself (SMART, or the NVMe health log). Each verdict comes with its reasons in plain words, and the full report for experts.</p></div>
<div class="cards">
<div class="card"><h3>🟢 Healthy</h3><p>The drive's report shows nothing wrong.</p></div>
<div class="card"><h3>🟠 Back it up now</h3><p>Warning signs in the report. Copy anything important while you still can.</p></div>
<div class="card"><h3>🔴 Stop using it</h3><p>The report shows the drive is failing. Every further use can make it worse — take it to a professional data recovery lab if the files matter.</p></div>
<div class="card"><h3>⚪ Can't read the health report</h3><p>Common with USB cases and memory sticks, which often don't pass the report through to Windows.</p></div>
</div>
{how_video("drive-health-check", "health-how-it-works", 0, 3.5, "Watch it in a minute")}
</div></section>

<section id="monitor"><div class="wrap">
<div class="center"><h2>New: the Drive Health Monitor warns you before a drive fails</h2>
<p class="intro">After the first check, the Health Check offers to keep an eye on your drives. A small round icon by the clock re-reads each drive's own health report every few hours and whenever a drive is plugged in, and warns you the moment one gets worse — for example new damaged sectors, or a drive that has started to fail.</p></div>
<div class="cards">
<div class="card"><h3>🟢 Green</h3><p>No warning signs.</p></div>
<div class="card"><h3>🟠 Amber</h3><p>Back the drive up now.</p></div>
<div class="card"><h3>🔴 Red</h3><p>Stop using the drive.</p></div>
<div class="card"><h3>⚪ Grey</h3><p>Windows can't read the drive's health report, which is common with USB cases.</p></div>
</div>
<p class="center">Like the Health Check, the Monitor only reads health reports — it never writes to a drive. Switch it on or off at any time with “Watch my drives” at the top of the Health Check. A drive's page and its PDF report list the changes the Monitor noticed.</p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><h2>What it looks like when a drive is in trouble</h2>
<p class="intro">Most drives come back Healthy. When one doesn't, the verdict says so plainly and tells you what to do next.</p></div>
<div class="hcshots">
<figure><img src="/img/hc-02-back-it-up-now.jpg" alt="Back it up now verdict: an SSD that has used 104% of its rated life" width="1280" height="248" loading="lazy"><figcaption><b>Back it up now.</b> An SSD past its rated life still works, but it's time to copy your files off.</figcaption></figure>
<figure><img src="/img/hc-03-stop-using-it.jpg" alt="Stop using this drive now verdict: sectors waiting to be retried and sectors that could not be read or corrected" width="1279" height="303" loading="lazy"><figcaption><b>Stop using it.</b> A hard drive reporting sectors it can't read, with the reasons in plain words.</figcaption></figure>
<figure><img src="/img/hc-04-surface-test-struggling.jpg" alt="Read-only surface test stopped by itself after finding 16 unreadable areas" width="1280" height="444" loading="lazy"><figcaption><b>The surface test stops itself.</b> When a drive starts struggling to read, the test stops rather than wearing it further.</figcaption></figure>
<figure><img src="/img/hc-05-surface-test-passed.jpg" alt="Read-only surface test completed: every part of the drive was read without an error" width="1280" height="482" loading="lazy"><figcaption><b>A clean result.</b> A healthy drive read from end to end without a single error.</figcaption></figure>
</div>
</div></section>

<section><div class="wrap">
<div class="center"><h2>What else it does</h2></div>
<div class="cards">
<div class="card"><h3>Optional read-only surface test</h3><p>Reads every part of the drive once. It stops by itself if the drive starts struggling, and it's never offered on a drive that is already failing.</p></div>
<div class="card"><h3>Save the report as a PDF</h3><p>Keep a record, or send it to a technician.</p></div>
<div class="card"><h3>Lost files on a healthy drive?</h3><p>It points you to <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>, which can scan for them with a free preview.</p></div>
</div>
</div></section>

<section><div class="wrap narrow">
<h2>What you need</h2>
<ul>
<li>Windows 10 or 11, 64-bit. Nothing else to install — the download includes everything.</li>
<li>Administrator permission: Windows asks when the program starts, because only programs with that permission can read a drive's health report.</li>
<li>If you switch on the Drive Health Monitor, it starts by itself when you sign in to Windows. It is set up once, when you say Yes, so there is no administrator prompt each time.</li>
<li>No Mac version yet. It's planned after the Windows beta.</li>
</ul>
<p class="muted small">What's new in {HEALTH['version']} ({HEALTH['released']}): the Drive Health Monitor. It keeps an eye on your drives after the check and warns you the moment one gets worse. A drive's page and its PDF report now list the changes the Monitor noticed. Install it over 1.0.0. Version 1.0.0 (beta, November 2026) was the first release.</p>
</div></section>
{faq_block(HEALTH_FAQ)}
{band("Check your drives — free", "Windows 10 and 11, 64-bit. It never writes to any drive.", dl_health("Free download"))}
""", uk_twin=HEALTH["cot_uk"], schema=[HEALTH_APP, HEALTH_VIDEO, faq_schema(HEALTH_FAQ)],
                   crumbs=[("/", "Home"), ("/drive-health-check/", "Drive Health Check")])


# ---------------------------------------------------------------- PHOTO & VIDEO REPAIR (1.0.0 30-11-2026; screenshots + rewrite 30-11-2026)
# Facts only from the Software project's note of 30-11-2026 and Chris's app screenshots. No UK-lab sales copy on the .com.
PV_SHOTS = [("pvr-01-add-files-and-see-what-can-be-saved", 1264, 825, "Photo & Video Repair file list: five photos and videos checked, each marked Opens fine, Can be repaired or Needs a reference file"),
            ("pvr-02-photo-cut-short-verdict", 1247, 292, "Photo & Video Repair says a photo was cut short and can be repaired: about 73% of it survives, and the missing part shows grey"),
            ("pvr-03-photo-wont-open-needs-a-good-photo", 1264, 494, "A photo whose start is damaged, with a button to add a reference photo from the same camera"),
            ("pvr-04-photo-repaired-with-a-good-photo", 1264, 825, "Before and after: a photo with a damaged start that Windows cannot show, and the same photo after repair using a reference photo from the same camera, now showing the picture"),
            ("pvr-05-raw-camera-copy-rescued", 1264, 825, "A damaged CR2 RAW file: the smaller copy the camera stored inside it is rescued as a new photo"),
            ("pvr-06-video-power-cut-needs-a-good-video", 1264, 514, "An MP4 recorded when the camera lost power: the index is missing and a reference video is needed"),
            ("pvr-07-video-rebuilt-picture-and-sound", 1264, 825, "MP4 video rebuilt frame by frame from a reference video, picture and sound"),
            ("pvr-08-repaired-copies-saved", 1264, 825, "Repaired copies saved as new files; the originals are never changed")]
_PV = {k: (w, h, a) for k, w, h, a in PV_SHOTS}
def pv_fig(k, cap, eager=False):
    w, h, a = _PV[k]
    lz = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<figure><img src="/img/{k}.jpg" alt="{E(a)}" width="{w}" height="{h}" {lz}>' + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>'

REPAIR_APP = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": REPAIR["name"],
              "alternateName": ["Photo and video repair software", "JPEG and MP4 repair tool"],
              "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "MultimediaApplication",
              "softwareVersion": REPAIR["version"], "downloadUrl": REPAIR["installer"], "fileSize": REPAIR["size"],
              "url": SITE + "/photo-video-repair/", "image": SITE + "/img/pvr-01-add-files-and-see-what-can-be-saved.jpg",
              "screenshot": [SITE + f"/img/{k}.jpg" for k, *_ in PV_SHOTS],
              "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"},
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP", "description": "Free check and preview; saving repaired files needs a Data Clinic licence key"},
              "featureList": ["Repairs JPEG photos that are cut short or damaged part-way through, and says how much survives",
                              "Repairs photos with a damaged start using a reference photo from the same camera",
                              "Rescues the camera's embedded copy from damaged RAW files (CR2, NEF, ARW, DNG and others)",
                              "Rebuilds MP4 and MOV videos (H.264, HEVC) recorded when power was lost, picture and sound",
                              "Checks whole folders and saves all repaired copies at once", "Never changes your original files", "13 languages"]}
REPAIR_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "name": "Data Clinic Photo & Video Repair – how it works",
                "description": "How Data Clinic Photo & Video Repair checks photos and videos that won't open, previews the repair for free, rebuilds damaged photos and power-cut videos using a good file from the same camera, and saves repaired copies without changing the originals.",
                "thumbnailUrl": SITE + "/img/photo-video-repair-video-poster.jpg", "contentUrl": SITE + "/img/photo-video-repair-how-it-works.mp4",
                "uploadDate": "2026-12-03T11:00:00+00:00", "duration": "PT1M4S",
                "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
REPAIR_FAQ = [
    ("How do I repair a corrupted JPEG photo?", "Add it to Photo & Video Repair. It checks the file and tells you in plain words what is wrong: cut short, damaged part-way through, or damaged at the start. You see the repaired photo before you save it. A photo whose start is damaged needs a reference photo: a good photo taken with the same camera, at the same size and quality settings — ideally on the same day."),
    ("How do I fix an MP4 or MOV video that won't play?", "The most common cause is a camera or phone losing power, or the card being removed, while recording. The video's index — the list of where every frame is — is never written, but the frames are usually still there. Add the broken video plus a reference video: a good video from the same camera or phone, at the same resolution and frame rate. A few seconds is enough. The program rebuilds the index frame by frame, picture and sound. H.264 and HEVC are supported."),
    ("Why is half my photo grey?", "The photo was cut short, often after a recovery or when a card was removed while copying. The end of the file is missing, so that part shows grey. The repair keeps every part that is intact and closes the file properly so it opens everywhere, and tells you roughly how much survives. The missing part was not saved, or was overwritten, and can't be brought back."),
    ("Can it repair RAW files (CR2, NEF, ARW, DNG)?", "When too little of a RAW file's own picture data is readable, it rescues the smaller complete copy the camera stored inside the file and saves it as a new photo. It tells you the size of that copy before you save."),
    ("Is Photo & Video Repair free?", "Checking your files and previewing the repairs is free. Saving repaired files needs a Data Clinic licence key — the same key as Recovery for Hard Drives, so one key works for both. All three Recovery for Hard Drives licences include it. <a href=\"/pricing/\">See the licences</a>."),
    ("I already have a Recovery for Hard Drives licence. Do I need another?", "No. Paste the same key into Photo & Video Repair."),
    ("Will it change my original files?", "No. Your original files are never changed. Repaired copies are saved as new files with “(repaired)” in the name, in the same folder as each original or a folder you choose."),
    ("What if the repaired video looks scrambled?", "The reference video was recorded with different settings. Try another reference video from the same camera, at the same resolution and frame rate. A short click in the sound where the recording was cut off is normal."),
    ("Can I repair lots of files at once?", "Yes. Add files or a whole folder, or drag them onto the window. Every file gets a plain verdict — Opens fine, Can be repaired, Needs a reference file or Can't be repaired — and you can save all the repaired copies in one go."),
    ("Can it bring back data that was overwritten?", "No. Overwritten data can't come back, with this or any other program. It never says “fixed” when it isn't: it tells you how much survived, and if a video's sound couldn't be rebuilt, it says so before you save."),
    ("Does it recover deleted photos and videos?", "No. It repairs files you already have. To find deleted photos on a memory card, try the free <a href=\"/memory-card-recovery-software/\">Recovery for Memory Cards</a>; for hard drives, SSDs and USB sticks, use <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a>. If the recovered files then open broken, Photo & Video Repair can try to fix them."),
    ("What if my file can't be repaired?", "The program tells you so, and suggests a professional data recovery lab."),
    ("What does it send over the internet?", "Nothing about you or your files. It works only on the files you add, and your photos and videos never leave your PC. It checks once at start-up whether a newer version is available. No usage counts are collected in this version, and licence keys are checked on your PC. See the <a href=\"/legal/privacy/\">privacy policy</a>."),
    ("Does it need administrator permission?", "No. It only works on files, so it doesn't need administrator rights."),
    ("Windows says “Windows protected your PC”. Is it safe?", "The installer is signed by Data Clinic Ltd. Because it's a brand-new file, Windows may show this warning until enough people have downloaded it. Click <b>More info</b>, check the publisher says Data Clinic Ltd, then <b>Run anyway</b>."),
]
REPAIR_PAGE = page("/photo-video-repair/", "Fix Corrupted Photos & Videos – JPEG, MP4, MOV | Data Clinic",
                   "Repair corrupted JPEG photos and MP4/MOV videos that won't open, including videos cut off by a power loss. Free check and preview on Windows.",
                   f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Data Clinic Photo &amp; Video Repair · Windows</p>
<h1>Photos or videos that won't open? <em>Repair them.</em></h1>
<p class="lead">Repairs corrupted JPEG photos, camera RAW files and MP4/MOV videos — even videos cut off when the camera or phone lost power. Add your files and it checks each one, telling you plainly what can be saved. See the result before you save. Your originals are never changed.</p>
<div class="ctas">{dl_repair(f"Download free — {REPAIR['size']}")}<a class="btn ghost" href="#repairs">See what it repairs</a></div>
<p class="fine">Free to check and preview · Windows 10/11, 64-bit · no administrator rights needed · version {REPAIR['version']} · signed by Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/pvr-01-add-files-and-see-what-can-be-saved.jpg" alt="{E(_PV['pvr-01-add-files-and-see-what-can-be-saved'][2])}" width="1264" height="825" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Free check and preview</span><span>Originals never changed</span><span>JPEG, RAW, MP4, MOV</span><span>Whole folders at once</span><span>13 languages</span></div></div>

<section><div class="wrap">
<div class="center"><h2>How it works</h2></div>
<div class="steps">
<div class="step"><h3>Add files</h3><p>Add photos and videos, a whole folder, or drag them onto the window.</p><span class="tag">Free</span></div>
<div class="step"><h3>See what can be saved</h3><p>Each file gets a plain verdict: Opens fine, Can be repaired, Needs a reference file or Can't be repaired.</p><span class="tag">Free</span></div>
<div class="step"><h3>Preview the repair</h3><p>See what's wrong in plain words, and the photo or video as it will look after the repair.</p><span class="tag">Free</span></div>
<div class="step"><h3>Save repaired copies</h3><p>One or all of them, as new files. Needs a Data Clinic licence key.</p><span class="tag">Licence</span></div>
</div>
<div class="pvvid" id="video"><h3>Watch it in a minute</h3><p class="muted">Real screens from the program, step by step. Captions on screen, so no sound needed.</p>
<video controls playsinline preload="none" width="1920" height="1080" poster="/img/photo-video-repair-video-poster.jpg" onplay="if(!this.dataset.p){{this.dataset.p=1;dcEv('dc_com_video_play',{{video:'pvr-how-it-works'}})}}"><source src="/img/photo-video-repair-how-it-works.mp4" type="video/mp4">Your browser can't play this video. <a href="/img/photo-video-repair-how-it-works.mp4">Download it (6.4 MB)</a>.</video></div>
</div></section>

<section class="alt" id="repairs"><div class="wrap">
<div class="center"><h2>What it repairs</h2></div>
<div class="pvrow"><div><h3>Photos cut short — half grey, or refused by phones and printers</h3>
<p>The end of the photo is missing, often after a recovery or when a card was removed while copying. Windows may show part of it, but many programs, phones and printing services refuse it. The repair keeps every intact part and closes the file properly, so the repaired copy opens everywhere. It tells you how much survives; the missing part shows grey.</p></div>
<div class="hcshots">{pv_fig("pvr-02-photo-cut-short-verdict", "<b>A plain answer before you save.</b> About 73% of this photo survives. The repaired copy opens in every program, phone and printing service; the grey part is gone for good.")}</div></div>
<div class="pvrow rev"><div><h3>Photos that won't open at all</h3>
<p>When the start of a photo — the part that tells a viewer how to read it — is damaged, nothing can open it, but the picture data after it may still be fine. Add a reference photo: a good photo taken with the same camera, at the same size and quality settings, ideally on the same day. The repair gives the photo a new start and keeps all of its own picture data.</p></div>
<div class="hcshots">{pv_fig("pvr-03-photo-wont-open-needs-a-good-photo", "<b>Needs a reference file.</b> It tells you exactly what to add.")}{pv_fig("pvr-04-photo-repaired-with-a-good-photo", "<b>Before and after.</b> Before the repair, Windows can&rsquo;t show this photo at all. After it, the picture is back and the file opens everywhere.")}</div></div>
<div class="pvrow"><div><h3>Camera RAW files (CR2, NEF, ARW, DNG)</h3>
<p>When too little of a RAW file's own picture data can be read, it rescues the smaller complete copy the camera stored inside the file and saves it as a new photo — and tells you its size first. The same works for JPEGs that can't be repaired.</p></div>
<div class="hcshots">{pv_fig("pvr-05-raw-camera-copy-rescued", "<b>RAW rescue.</b> The 800 × 600 copy the camera stored inside a CR2 file.")}</div></div>
<div class="pvrow rev"><div><h3>Videos that won't play after the power went</h3>
<p>If a camera or phone loses power, or the card is removed, while recording, the video's index — the list of where every frame is — is never written. The frames are usually still there. Add a reference video from the same camera or phone, at the same resolution and frame rate; a few seconds is enough. The repair rebuilds the index frame by frame, picture and sound, and tells you the length, frames and resolution. MP4 and MOV, H.264 and HEVC. A video that was simply cut short plays up to where it stops.</p></div>
<div class="hcshots">{pv_fig("pvr-06-video-power-cut-needs-a-good-video", "<b>Power cut while recording.</b> Add a good video from the same camera.")}{pv_fig("pvr-07-video-rebuilt-picture-and-sound", "<b>Rebuilt.</b> 134 frames, picture and sound.")}</div></div>
<div class="pvrow"><div><h3>Save them all at once — originals untouched</h3>
<p>Repaired copies are new files with “(repaired)” in the name, in the same folder as each original or a folder you choose. Your original files are never changed.</p><p>{dl_repair("Download free for Windows")}</p></div>
<div class="hcshots">{pv_fig("pvr-08-repaired-copies-saved", "<b>Done.</b> Four repaired copies saved; the photo that opened fine was left alone.")}</div></div>
</div></section>

<section><div class="wrap narrow">
<h2>Honest about what it can save</h2>
<ul>
<li><b>It shows you before you save.</b> Preview the repaired photo or video.</li>
<li><b>It never says “fixed” when it isn't.</b> It tells you how much of a photo survived, and if a video's sound couldn't be rebuilt, it says so before you save.</li>
<li><b>Overwritten data can't come back</b> — with this or any other program.</li>
<li><b>If a file can't be repaired</b>, it says so and suggests a professional data recovery lab.</li>
</ul>
<h2>Free to check. One licence for both programs.</h2>
<p>Checking files and previewing every repair is free. Saving repaired files needs a Data Clinic licence key — the same key as <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>, and all three of its licences include Photo &amp; Video Repair. Already have one? Just paste your key. <a href="/pricing/">See the licences →</a></p>
<p>Lost the files altogether? Photo &amp; Video Repair repairs files you already have. Find deleted photos on a memory card with the free <a href="/memory-card-recovery-software/">Recovery for Memory Cards</a>, or on a hard drive, SSD or USB stick with <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> — then repair any that open broken.</p>
<p>Step by step for videos: <a href="/guides/repair-corrupted-mp4-video/">repair a corrupted MP4 or MOV video that won't play →</a> Step by step for photos: <a href="/guides/jpeg-photo-wont-open/">JPEG photo won't open, or opens half grey →</a> Camera RAW: <a href="/guides/raw-photo-wont-open/">RAW photo won't open →</a> Recovered files that won't open: <a href="/guides/recovered-photos-wont-open/">why, and what can still be fixed →</a></p>
<h2>What you need</h2>
<ul>
<li>Windows 10 or 11, 64-bit.</li>
<li>No administrator rights — it only works on files.</li>
<li>For a video recorded when the power was lost, or a photo whose start is damaged: a good file from the same camera or phone.</li>
</ul>
<p class="muted small">Version {REPAIR['version']} ({REPAIR['released']}): first release. Repairs damaged JPEG photos and MP4/MOV videos, including videos recorded when the power was lost (picture and sound).</p>
</div></section>
{faq_block(REPAIR_FAQ)}
{band("Repair your photos and videos", "Free check and preview on Windows 10 and 11. Your originals are never changed.", dl_repair("Download free for Windows"))}
""", uk_twin=REPAIR["cot_uk"], schema=[REPAIR_APP, REPAIR_VIDEO, faq_schema(REPAIR_FAQ)],
                   crumbs=[("/", "Home"), ("/photo-video-repair/", "Photo & Video Repair")])

# ---------------------------------------------------------------- MAC (draft until the signed Mac builds exist)
MAC_FAQ = [
    ("Does my Windows licence work on a Mac?", "No. Mac and Windows licences are separate. A Windows key (it starts DCHD-) only unlocks the Windows programs, and a Mac key (it starts DCHM-) only unlocks the Mac programs. If you recover files on both a Mac and a Windows PC, you need one licence for each."),
    ("I bought the wrong licence. What can I do?", "Email customerservices@dataclinic.co.uk. Within 14 days of buying, a licence can be refunded with no questions asked, so you can buy the right one instead."),
    ("Which Macs does it run on?", "Macs with Apple silicon or an Intel processor, running macOS 12 Monterey or later."),
    ("How many Macs can I use it on?", "A Personal licence is for one person's own drives. A Business licence covers up to 3 Macs at one business and allows commercial use on customers' drives."),
    ("How do I get my licence key?", "By email, straight after payment. Mac keys start DCHM-. If it hasn't arrived within 30 minutes, check your spam folder, then contact " + SUPPORT_EMAIL + "."),
    ("Are the prices the same as for Windows?", "Yes: £39.99 for 28 days, £69.99 a year and £149 a year for businesses. At checkout you see the price in your own currency."),
]


def mac_pay(kind, src):
    return f"{PAY_MAC[kind]}?client_reference_id=web_com_mac_{src}"


MAC_APP = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": MAC["name"],
           "operatingSystem": "macOS 12 or later (Apple silicon or Intel)", "applicationCategory": "UtilitiesApplication",
           "url": SITE + "/hard-drive-recovery-software-mac/",
           "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"},
           "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "url": SITE + "/hard-drive-recovery-software-mac/"}
                      for n, p in [("Personal licence for Mac, 28 days", "39.99"), ("Personal licence for Mac, 1 year", "69.99"),
                                   ("Business licence for Mac, 1 year", "149")]]}

MAC_DL = (dl_link(MAC["installer"]) if MAC["installer"] else "")
MAC_PAGE = page("/hard-drive-recovery-software-mac/", "Data Recovery Software for Mac | Data Clinic",
                "Data Clinic Recovery for Hard Drives for Mac — macOS 12 or later, Apple silicon or Intel. Mac licences from £39.99, separate from Windows licences.",
                f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">Mac software · macOS 12 or later · Apple silicon or Intel</p>
<h1>Data Clinic Recovery for Hard Drives for Mac</h1>
<p class="lead">The Mac edition of Data Clinic's recovery software, from a data recovery company that has been recovering data since 2002.</p>
<div class="ctas">{('<a class="btn" href="' + MAC_DL + '">Download for Mac</a>') if MAC_DL else '<span class="btn line" aria-disabled="true">Mac download — available soon</span>'}<a class="btn ghost" href="#mac-prices">See prices</a></div>
<p class="fine">macOS 12 Monterey or later · Apple silicon or Intel{(' · version ' + MAC['version']) if MAC['version'] else ''}</p>
</div></section>

<section class="tight"><div class="wrap narrow">
<div class="answer-box"><b>Mac and Windows licences are separate.</b> A Mac licence works in Data Clinic's Mac programs only, and a Windows licence works in the Windows programs only — Mac keys start DCHM-, Windows keys start DCHD-. If you recover files on both a Mac and a Windows PC, you need one licence for each. On a Windows PC? You want <a href="/hard-drive-recovery-software/">Recovery for Hard Drives for Windows</a>.</div>
</div></section>

<section id="mac-prices"><div class="wrap">
<div class="center"><p class="eyebrow blue">Pricing</p><h2>The same prices as for Windows</h2>
<p class="intro">These licences are for Mac only. Your licence key (it starts DCHM-) arrives by email straight after payment.</p></div>
<div class="prices">
<div class="price"><h3>Personal — 28 days</h3><div class="amt">£39.99</div><div class="per">One-off. Never renews.</div>
<ul><li>A single recovery job on your own drives</li><li>For your Mac</li><li>Changed your mind? Refund within 14 days</li></ul>
<a class="btn line" href="{mac_pay('personal_28d', 'page')}">Buy for Mac — £39.99</a></div>
<div class="price best"><h3>Personal — 1 year</h3><div class="amt">£69.99</div><div class="per">Renews yearly · we email you before it does · cancel any time</div>
<ul><li>Your own drives, all year</li><li>For your Mac</li><li>Costs less than two 28-day licences</li></ul>
<a class="btn" href="{mac_pay('personal_1y', 'page')}">Buy for Mac — £69.99</a></div>
<div class="price"><h3>Business — 1 year</h3><div class="amt">£149</div><div class="per">Renews yearly · we email you before it does · cancel any time</div>
<ul><li>Mac repair shops, IT support and other businesses</li><li>Commercial use on customers' drives</li><li>Up to 3 Macs at one business</li></ul>
<a class="btn line" href="{mac_pay('business_1y', 'page')}">Buy for Mac — £149</a></div>
</div>
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Secure checkout by Stripe. Licences are sold through Onelink (or "Link"), Stripe's merchant-of-record service, which handles payment, tax and receipts. <a href="/legal/refund-policy/">Refund policy →</a></p>
</div></section>
{faq_block(MAC_FAQ)}
""", uk_twin=MAC["cot_uk"], schema=[MAC_APP, faq_schema(MAC_FAQ)], noindex=not MAC_LAUNCHED,
                crumbs=[("/", "Home"), ("/hard-drive-recovery-software-mac/", "Recovery for Hard Drives for Mac")])
