"""Build dataclinic.com into ../dist. Run from src/: python3 build.py"""
import os, shutil, datetime
from config import *
import importlib
import i18n
from layout import page, faq_block, faq_schema, band, dl_hdd, dl_card, dl_repair, jsonld, E, AVAIL

# ---------------- languages: load translations FIRST, so English pages (rendered when `pages` is imported)
# know which translations exist (hreflang + language menu once a language is live). See I18N.md.
LANGS = {}
for _code in i18n.LANG_INFO:
    if _code == "en":
        continue
    try:
        _mod = importlib.import_module("lang." + _code.replace("-", "_"))
    except ModuleNotFoundError:
        continue
    LANGS[_code] = _mod
    _paths = set(_mod.PAGES)
    if _mod.GUIDES:
        _paths |= {f"/guides/{g['slug']}/" for g in _mod.GUIDES} | {"/guides/"}
    AVAIL[_code] = _paths
for _code in i18n.LIVE:  # a live language must have its whole core set
    _missing = [p for p in i18n.CORE if p not in AVAIL.get(_code, ())]
    assert not _missing and len(LANGS[_code].GUIDES) >= i18n.MIN_GUIDES and LANGS[_code].LICENCE_REPL, (_code, _missing)

import pages
from guides import GUIDES

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist")
TODAY = datetime.date.today().isoformat()
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
written = []
written_lang = {}  # lang -> [url paths] (only live languages go in sitemaps)


# Real <lastmod> per page (14-12-2026): a page's date changes only when its built HTML differs from
# the copy currently published at the repo root. Stamping every page with the build date taught Google
# to ignore our lastmod. Dates are kept in _build/lastmod.json (commit it with the build).
import json as _json
_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_LM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")
try:
    LASTMOD = _json.load(open(_LM_FILE))
except Exception:
    LASTMOD = {}


def _note_lastmod(path, rel_file, content):
    try:
        old = open(os.path.join(_ROOT, rel_file), encoding="utf-8").read()
    except Exception:
        old = None
    if old != content:
        LASTMOD[path] = TODAY
    elif path not in LASTMOD:  # first time: date of the last commit that changed the published file
        import subprocess
        d = subprocess.run(["git", "-C", _ROOT, "log", "-1", "--format=%cs", "--", rel_file],
                           capture_output=True, text=True).stdout.strip()
        LASTMOD[path] = d or TODAY


def w(path, content, index=True, lang="en"):
    rel = path.strip("/")
    fn = os.path.join(OUT, rel, "index.html") if (path.endswith("/") or path == "") else os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, "w", encoding="utf-8").write(content)
    _note_lastmod(path, os.path.relpath(fn, OUT), content)
    if index:
        (written if lang == "en" else written_lang.setdefault(lang, [])).append(path)


w("/", pages.HOME)
w("/hard-drive-recovery-software/", pages.HDD_PAGE)
w("/memory-card-recovery-software/", pages.CARD_PAGE)
w("/drive-health-check/", pages.HEALTH_PAGE)
w("/photo-video-repair/", pages.REPAIR_PAGE)
w("/pricing/", pages.PRICING)
w("/which-software/", pages.CHOOSER)
w("/download/", pages.DOWNLOAD)
w("/support/", pages.SUPPORT)
w("/about/", pages.ABOUT)
w("/legal/refund-policy/", pages.REFUND)
w("/legal/licence-agreement/", pages.EULA)
w("/legal/privacy/", pages.PRIVACY)
w("/licence/", pages.LICENCE, index=False)
if MAC_LAUNCHED:  # Mac page is built only once the signed Mac builds exist (Chris, 06-12-2026)
    w("/hard-drive-recovery-software-mac/", pages.MAC_PAGE)
w("/404.html", pages.NOTFOUND, index=False)

# ---------------- guides
GUIDE_TEXT = {  # English values must stay exactly as they are; translations add their own in lang/<code>.py (GUIDE_UI)
    "repair": ("Repair your photos and videos", "Free check and preview on Windows 10 and 11. Your originals are never changed.", "Download Photo &amp; Video Repair",
               '<aside class="side"><div class="sidebox"><h3>Photo &amp; Video Repair</h3><p>Repairs JPEG, camera RAW and MP4/MOV files. Free check and preview. Originals never changed.</p>',
               "Download free to try", '<p class="small"><a href="/photo-video-repair/">How it works →</a></p></div></aside>'),
    "hdd": ("See what's recoverable — free", "Scan and preview for free on Windows 10 or 11. Pay only to save files.", "Download Recovery for Hard Drives",
            '<aside class="side"><div class="sidebox"><h3>Recovery for Hard Drives</h3><p>Free scan and preview. Strictly read-only. Checks drive health first.</p>',
            "Download free", '<p class="small"><a href="/hard-drive-recovery-software/">How it works →</a></p></div></aside>'),
    "card": ("Recover your photos — free", "Data Clinic Recovery for Memory Cards. Windows 10 or 11.", "Download free",
             '<aside class="side"><div class="sidebox"><h3>Recovery for Memory Cards</h3><p>Free for SD and microSD cards. No registration.</p>',
             "Download free", '<p class="small"><a href="/memory-card-recovery-software/">How it works →</a></p></div></aside>'),
    "_eyebrow": "Guide", "_short": "Short answer:", "_faq": "Questions",
}
DLF = {"repair": dl_repair, "hdd": dl_hdd, "card": dl_card}


def render_guide(g, lang="en", text=GUIDE_TEXT):
    path = f"/guides/{g['slug']}/"
    pre = i18n.prefix(lang)
    T = i18n.ui(lang)
    prod = g["product"] if g["product"] in ("repair", "hdd") else "card"
    bt, bx, bb, s1, sb, s2 = text[prod]
    cta = band(bt, bx, DLF[prod](bb))
    side = s1 + DLF[prod](sb, "btn sm") + s2
    article = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
               "author": {"@type": "Organization", "name": "Data Clinic Ltd"},
               "publisher": {"@type": "Organization", "name": "Data Clinic Ltd", "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png"}},
               # Fixed dates per guide (set "published"/"modified" in guides.py); never the build date.
               "datePublished": g.get("published", "2026-11-21"),
               "dateModified": g.get("modified", g.get("published", "2026-11-21")), "mainEntityOfPage": SITE + pre + path}
    if lang != "en":
        article["inLanguage"] = i18n.LANG_INFO[lang][2]
    body = f"""<article>
<section class="pagehead guidehead"><div class="wrap"><p class="eyebrow blue">{text['_eyebrow']}</p><h1>{g['h1']}</h1></div></section>
<section class="tight"><div class="wrap guidegrid">
<div class="prose">
<div class="answer-box"><b>{text['_short']}</b> {g['answer']}</div>
{g['body']}
</div>
{side}
</div></section>
</article>
{faq_block(g['faq'], text['_faq'])}
{cta}"""
    return page(path, g["title"] + " | Data Clinic", g["desc"], body, uk_twin=g.get("twin"),
                schema=[article, faq_schema(g["faq"])],
                crumbs=[("/", T["home"]), ("/guides/", T["guides"]), (path, g["h1"])], active="/guides/", lang=lang)


cards = []
for g in GUIDES:
    path = f"/guides/{g['slug']}/"
    w(path, render_guide(g))
    cards.append(f'<a class="gcard" href="{path}"><h3>{E(g["h1"])}</h3><p>{E(g["desc"])}</p></a>')

w("/guides/", page("/guides/", "Data Recovery Guides — Deleted, Formatted and RAW Drives | Data Clinic",
                   "Step-by-step data recovery guides from a data recovery company: deleted files, formatted and RAW drives, Mac drives on Windows, SSDs, memory cards and failing drives.",
                   f"""<section class="pagehead"><div class="wrap center"><h1>Data recovery guides</h1>
<p class="intro">Written by people who recover data for a living — including when software isn't the answer.</p></div></section>
<section class="tight"><div class="wrap"><div class="ggrid">{''.join(cards)}</div></div></section>""",
                   crumbs=[("/", "Home"), ("/guides/", "Guides")]))

# ---------------- other languages (I18N.md). Paths below are ENGLISH paths; page() serves them under /<lang>/.
for code, L in LANGS.items():
    pre = i18n.prefix(code)
    T = i18n.ui(code)
    for path, p in L.PAGES.items():
        w(pre + path, page(path, p["title"], p["desc"], p["body"], uk_twin=p.get("uk_twin"), schema=p.get("schema", ()),
                           crumbs=p.get("crumbs"), active=p.get("active"), lang=code), lang=code)
    if L.LICENCE_REPL:  # after-payment page: the English page with its strings swapped (each must still be found)
        body = pages.LICENCE_BODY
        for old, new in L.LICENCE_REPL:
            assert old in body, (code, "licence string no longer in English /licence/ page", old)
            body = body.replace(old, new)
        w(pre + "/licence/", page("/licence/", L.LICENCE_TITLE, L.LICENCE_DESC, body, noindex=True, lang=code), index=False)
    lcards = []
    for g in L.GUIDES:
        gp = f"/guides/{g['slug']}/"
        en = next((e for e in GUIDES if e["slug"] == g["slug"]), None)
        assert en, (code, "translated guide has no English original", g["slug"])
        g = dict(g, twin=en.get("twin"))
        w(pre + gp, render_guide(g, code, L.GUIDE_UI), lang=code)
        lcards.append(f'<a class="gcard" href="{gp}"><h3>{E(g["h1"])}</h3><p>{E(g["desc"])}</p></a>')
    if L.GUIDES:
        gi = L.GUIDES_INDEX
        w(pre + "/guides/", page("/guides/", gi["title"], gi["desc"],
                                 f"""<section class="pagehead"><div class="wrap center"><h1>{gi['h1']}</h1>
<p class="intro">{gi['intro']}</p></div></section>
<section class="tight"><div class="wrap"><div class="ggrid">{''.join(lcards)}</div>
<p class="center muted small" style="margin-top:20px">{gi['more']}</p></div></section>""",
                                 crumbs=[("/", T["home"]), ("/guides/", T["guides"])], lang=code), lang=code)

# ---------------- static files
shutil.copytree(os.path.join(os.path.dirname(__file__), "img"), os.path.join(OUT, "img"))
shutil.copy(os.path.join(os.path.dirname(__file__), "site.css"), OUT)
open(os.path.join(OUT, "CNAME"), "w").write("www.dataclinic.com\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
live = [c for c in LANGS if c in i18n.LIVE]
robots = "User-agent: *\nAllow: /\nDisallow: /licence/\n"
for c in live:
    robots += f"Disallow: {i18n.prefix(c)}/licence/\n"
robots += f"\nSitemap: {SITE}/sitemap.xml\n"
if live:
    robots += f"Sitemap: {SITE}/sitemap-index.xml\n"
open(os.path.join(OUT, "robots.txt"), "w").write(robots)


def urlset(paths):
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{LASTMOD.get(p, TODAY)}</lastmod></url>\n" for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


_json.dump(dict(sorted(LASTMOD.items())), open(_LM_FILE, "w"), indent=0)
open(os.path.join(OUT, "sitemap.xml"), "w").write(urlset(written))  # English (submitted to Search Console 21-11-2026)
maps = ["sitemap.xml"]
for c in live:  # one sitemap per live language; languages still being built stay out
    fn = f"sitemap-{i18n.LANG_INFO[c][0]}.xml"
    open(os.path.join(OUT, fn), "w").write(urlset(written_lang.get(c, [])))
    maps.append(fn)
if live:
    sm = "".join(f"<sitemap><loc>{SITE}/{m}</loc><lastmod>{TODAY}</lastmod></sitemap>\n" for m in maps)
    open(os.path.join(OUT, "sitemap-index.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</sitemapindex>\n')
llms = f"""# Data Clinic Recovery Software

> Data recovery software for Windows from Data Clinic Ltd, a UK data recovery company working since 2002. Software only on this site; the UK lab is at {CO_UK}/.

## Products
- [{HDD['name']}]({SITE}/hard-drive-recovery-software/): Windows 10/11 (64-bit). Hard drives, SSDs and USB sticks; reads NTFS, exFAT, FAT32 and Mac APFS, HFS+, HFS. Quick scan, deep scan, imaging, SMART health check before scanning, strictly read-only, Ask Rex AI assistant (optional, off by default). Free scan and preview; licences £39.99 (28 days), £69.99 (1 year), £149 (Business, 1 year). Current version {HDD['version']}.
- [{CARD['name']}]({SITE}/memory-card-recovery-software/): free; SD and microSD cards (FAT32/exFAT); deep scan recognises 17 formats. Version {CARD['version']}.
- [{REPAIR['name']}]({SITE}/photo-video-repair/): Windows 10/11 (64-bit). Repairs photos and videos that won't open or open broken: JPEG photos cut short or damaged (embedded previews rescued, including from RAW files), MP4/MOV videos (H.264, HEVC) cut short or recorded when power was lost. Never changes the originals. Free diagnosis and preview; saving needs a Data Clinic licence key (the Recovery for Hard Drives licence). Version {REPAIR['version']}.

## Honest limits
- Overwritten data cannot be recovered by any software.
- SSDs usually erase deleted files within minutes (TRIM); a quick format on an SSD erases the whole drive.
- Cannot read BitLocker, ReFS, Linux or FAT16 file systems, dynamic disks or RAID needing rebuild; never scans the drive Windows runs from.
- Physically failing drives (clicking, not detected, 0 MB) need a data recovery lab, not software.

## Guides
""" + "".join(f"- [{g['h1']}]({SITE}/guides/{g['slug']}/)\n" for g in GUIDES)
if live:
    llms += "\n## Other languages\n" + "".join(f"- [{i18n.LANG_INFO[c][4]}]({SITE}{i18n.prefix(c)}/)\n" for c in live)
open(os.path.join(OUT, "llms.txt"), "w").write(llms)
print("built", len(written), "indexable pages + licence + 404 →", os.path.abspath(OUT))
for c in LANGS:
    print(f"  {c}: {len(written_lang.get(c, []))} pages ({'LIVE' if c in i18n.LIVE else 'noindex, not in sitemaps'})")
