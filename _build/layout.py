"""Shared page shell for dataclinic.com."""
import html, json, hashlib, os, re
import i18n
from config import *

E = html.escape
CSS_V = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site.css"), "rb").read()).hexdigest()[:8]


def pay_link(kind, src):
    return f"{PAY[kind]}?client_reference_id={PAY_REF}{src}"


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Data Clinic Ltd",
       "url": SITE + "/", "logo": SITE + "/img/logo.png",
       "sameAs": [CO_UK + "/"],
       "address": {"@type": "PostalAddress", "streetAddress": "The Pavilions, Bridge Hall Lane",
                   "addressLocality": "Bury", "postalCode": "BL9 7NX", "addressCountry": "GB"},
       "email": SUPPORT_EMAIL, "foundingDate": "2002"}

NAV = [("/hard-drive-recovery-software/", "Hard Drives"), ("/memory-card-recovery-software/", "Memory Cards"),
       ("/photo-video-repair/", "Photo & Video Repair"), ("/drive-health-check/", "Health Check"),
       ("/pricing/", "Pricing"), ("/guides/", "Guides"), ("/support/", "Support")]

# ---------------------------------------------------------------- languages (see I18N.md)
# AVAIL[lang] = set of English paths that have a version in that language; filled by build.py before any page
# of that language is rendered. English is always complete.
AVAIL = {}
_HREF = re.compile(r'href="(/[^"#?]*)([#?][^"]*)?"')


def lang_url(lang, path):
    """URL path of `path` (an English path) in `lang`, or the English path if that page isn't translated."""
    if lang == "en" or path not in AVAIL.get(lang, ()):
        return path
    return i18n.prefix(lang) + path


def localise(html_text, lang):
    """Point every internal link at the `lang` version where one exists; untranslated pages stay English."""
    if lang == "en":
        return html_text
    return _HREF.sub(lambda m: f'href="{lang_url(lang, m.group(1))}{m.group(2) or ""}"', html_text)


def _alternates(path, lang, uk_twin):
    """hreflang links. English pages: only when a live language has this page (otherwise exactly as before)."""
    live = [c for c in i18n.LANG_INFO if c != "en" and c in i18n.LIVE and path in AVAIL.get(c, ())]
    if lang != "en" and lang not in i18n.LIVE:
        return ""  # a language still being built: noindex, no hreflang
    if not live:
        if not uk_twin:
            return ""
        url = SITE + path
        return (f'<link rel="alternate" hreflang="en" href="{url}">\n'
                f'<link rel="alternate" hreflang="en-GB" href="{uk_twin}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{url}">\n')
    out = [f'<link rel="alternate" hreflang="en" href="{SITE + path}">\n']
    for c in live:
        out.append(f'<link rel="alternate" hreflang="{i18n.LANG_INFO[c][1]}" href="{SITE + i18n.prefix(c) + path}">\n')
    if uk_twin:
        out.append(f'<link rel="alternate" hreflang="en-GB" href="{uk_twin}">\n')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE + path}">\n')
    return "".join(out)


def _lang_menu(path, lang, T):
    if lang == "en" and not i18n.LIVE:  # no other language live yet: menu exactly as before
        return "".join(
            f'<li><a href="/"{" class=cur" if c == "en" else ""}>{n}{"" if c == "en" else " <small>coming soon</small>"}</a></li>'
            for c, (_, _, _, _, n) in i18n.LANG_INFO.items())
    items = []
    for c, (_, _, hl, _, n) in i18n.LANG_INFO.items():
        if c == lang or c == "en" or c in i18n.LIVE:
            if c == "en":
                href = path if path != "/404.html" else "/"
            else:
                href = i18n.prefix(c) + (path if path in AVAIL.get(c, ()) else "/")
            items.append(f'<li><a href="{href}" hreflang="{hl}" lang="{hl}"{" class=cur" if c == lang else ""}>{n}</a></li>')
        else:
            items.append(f'<li><a href="{i18n.prefix(lang) + "/" if lang != "en" else "/"}">{n} <small>{T["coming_soon"]}</small></a></li>')
    return "".join(items)


def _lang_memory(path, lang):
    """Remember the visitor's language, so Stripe's fixed after-payment redirect (/licence/) can send a buyer
    from a translated page to the licence page in their language. Nothing on English pages until a language is live."""
    if lang != "en":
        return f"<script>try{{localStorage.setItem('dcLang','{lang}')}}catch(e){{}}</script>\n"
    if not i18n.LIVE:
        return ""
    if path == "/licence/":
        targets = {c: i18n.prefix(c) + "/licence/" for c in i18n.LIVE}
        return ("<script>(function(){try{var t=" + json.dumps(targets) + "[localStorage.getItem('dcLang')];"
                "if(t)location.replace(t+location.search)}catch(e){}})();</script>\n")
    return "<script>try{localStorage.removeItem('dcLang')}catch(e){}</script>\n"


def page(path, title, desc, body, *, uk_twin=None, schema=(), crumbs=None, noindex=False, active=None, lang="en"):
    """path: the ENGLISH path, like '/pricing/' (a translation is served at /<lang>/pricing/).
    uk_twin: matching dataclinic.co.uk URL for hreflang en-GB."""
    T = i18n.ui(lang)
    pre = i18n.prefix(lang)
    url = SITE + pre + path
    if lang != "en" and lang not in i18n.LIVE:
        noindex = True
    robots = "noindex,follow" if (noindex or not LAUNCHED) else "index,follow"
    alts = _alternates(path, lang, uk_twin)
    blocks = [jsonld(s) for s in schema]
    if crumbs:
        items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + lang_url(lang, p)}
                 for i, (p, n) in enumerate(crumbs)]
        blocks.append(jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}))
    nav = "".join(f'<a href="{h}"{" class=on" if (active or path) == h else ""}>{E(t) if lang != "en" else t}</a>'
                  for (h, _), t in zip(NAV, T["nav"]))
    langs = _lang_menu(path, lang, T)
    uk = (f'<div class="ukbar" id="ukbar" hidden><div class="wrap">{T["ukbar"]} '
          f'<a href="{uk_twin or CO_UK + "/"}">dataclinic.co.uk&nbsp;→</a>'
          f'<button aria-label="{T["close"]}" onclick="dcCloseUk()">×</button></div></div>')
    bc = ""
    if crumbs and len(crumbs) > 1:
        bc = (f'<nav class="crumbs wrap" aria-label="{T["breadcrumb"]}">' +
              " › ".join(f'<a href="{p}">{E(n)}</a>' for p, n in crumbs[:-1]) +
              f' › <span>{E(crumbs[-1][1])}</span></nav>')
    html_lang, og_locale, lang_name = i18n.LANG_INFO[lang][2], i18n.LANG_INFO[lang][3], i18n.LANG_INFO[lang][4]
    og_loc = "" if lang == "en" else f'<meta property="og:locale" content="{og_locale}">\n'
    out = f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="website">
{og_loc}<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/hdd-02-results-screen.jpg">
<link rel="icon" type="image/png" href="/img/favicon-icon.png">
<link rel="stylesheet" href="/site.css?v={CSS_V}">
{chr(10).join(blocks)}
</head>
<body>
{uk}
<header class="hdr"><div class="wrap">
<a class="logo" href="/"><img src="/img/logo.png" alt="Data Clinic" width="163" height="28"><span>Recovery Software</span></a>
<button class="menu-t" aria-label="{T["menu"]}" onclick="document.querySelector('.nav').classList.toggle('open')">☰</button>
<nav class="nav">{nav}
<div class="lang" id="lang"><button onclick="document.getElementById('lang').classList.toggle('open')" aria-haspopup="true">🌐 {lang_name} ▾</button><ul>{langs}</ul></div>
<a class="btn sm" href="/download/">{T["download"]}</a>
</nav></div></header>
{bc}
<main>
{body}
</main>
{FOOTER if lang == "en" else footer(lang)}
{_lang_memory(path, lang)}</body></html>
"""
    if lang == "en":
        return out
    # localise links, but leave the language menu's own links as they are
    head, sep, rest = out.partition('<div class="lang" id="lang">')
    menu, sep2, tail = rest.partition("</ul></div>")
    return localise(head, lang) + sep + menu + sep2 + localise(tail, lang)


def footer(lang):
    T = i18n.ui(lang)
    sw = ["/hard-drive-recovery-software/", "/memory-card-recovery-software/", "/drive-health-check/", "/photo-video-repair/",
          "/which-software/", "/pricing/", "/download/"]
    hl = ["/guides/", "/support/", "/about/", CO_UK + "/"]
    lg = ["/legal/refund-policy/", "/legal/licence-agreement/", "/legal/privacy/"]
    note = f'<p class="small" style="opacity:.8;margin-top:8px">{T["foot_legal_note"]}</p>' if T["foot_legal_note"] else ""
    js = FOOTER[FOOTER.index("<script>"):]
    js = (js.replace("May we use Google Analytics cookies to see which pages help people? Nothing is set unless you say yes.", T["ck_text"])
          .replace('aria-label="Cookie choice"', f'aria-label="{T["ck_label"]}"')
          .replace('<a href="/legal/privacy/">Privacy</a>', f'<a href="/legal/privacy/">{T["ck_privacy"]}</a>')
          .replace(">No, thanks<", f'>{T["ck_no"]}<').replace(">Yes, that's fine<", f'>{T["ck_yes"]}<'))
    return f"""<footer class="ftr"><div class="wrap">
<div class="cols">
<div><img src="/img/logo.png" alt="Data Clinic" width="140" height="24" style="margin-bottom:12px">
<p>{T["foot_about"]}</p></div>
<div><h4>{T["foot_software"]}</h4>{"".join(f'<a href="{h}">{t}</a>' for h, t in zip(sw, T["foot_links"]))}</div>
<div><h4>{T["foot_help"]}</h4>{"".join(f'<a href="{h}">{t}</a>' for h, t in zip(hl, T["foot_help_links"]))}</div>
<div><h4>{T["foot_legal"]}</h4>{"".join(f'<a href="{h}" hreflang="en">{t}</a>' for h, t in zip(lg, T["foot_legal_links"]))}<a href="#" onclick="return dcCookieSettings()">{T["foot_legal_links"][3]}</a>{note}</div>
</div>
<div class="legal">© 2026 {COMPANY}. {T["foot_tm"]}</div>
</div></footer>
{js}"""


FOOTER = f"""<footer class="ftr"><div class="wrap">
<div class="cols">
<div><img src="/img/logo.png" alt="Data Clinic" width="140" height="24" style="margin-bottom:12px">
<p>Data recovery software from Data Clinic Ltd, a data recovery company working since 2002.</p></div>
<div><h4>Software</h4><a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a><a href="/memory-card-recovery-software/">Recovery for Memory Cards (free)</a><a href="/drive-health-check/">Drive Health Check (free)</a><a href="/photo-video-repair/">Photo &amp; Video Repair</a><a href="/which-software/">Which one do I need?</a><a href="/pricing/">Pricing</a><a href="/download/">Downloads</a></div>
<div><h4>Help</h4><a href="/guides/">Guides</a><a href="/support/">Support</a><a href="/about/">About Data Clinic</a><a href="{CO_UK}/">UK data recovery lab</a></div>
<div><h4>Legal</h4><a href="/legal/refund-policy/">Refund policy</a><a href="/legal/licence-agreement/">Licence agreement</a><a href="/legal/privacy/">Privacy</a><a href="#" onclick="return dcCookieSettings()">Cookie settings</a></div>
</div>
<div class="legal">© 2026 {COMPANY}. Windows is a trademark of Microsoft Corporation; Mac, APFS and FileVault are trademarks of Apple Inc. Other names are the property of their owners.</div>
</div></footer>
<script>
document.addEventListener('click',e=>{{const l=document.getElementById('lang');if(l&&!l.contains(e.target))l.classList.remove('open')}});
function dcCloseUk(){{try{{localStorage.setItem('dcUkBar','x')}}catch(e){{}}document.getElementById('ukbar').hidden=true}}
(function(){{try{{if(localStorage.getItem('dcUkBar'))return}}catch(e){{}}
var l=(navigator.languages||[navigator.language||'']).join(',');var tz='';try{{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}}catch(e){{}}
if(/en-GB/i.test(l)||tz==='Europe/London'){{document.getElementById('ukbar').hidden=false}}}})();
</script>
<div class="ckbar" id="ckbar" hidden role="dialog" aria-label="Cookie choice"><div class="wrap"><p>May we use Google Analytics cookies to see which pages help people? Nothing is set unless you say yes. <a href="/legal/privacy/">Privacy</a></p>
<div class="ckbtns"><button class="btn sm ghost" onclick="dcConsent('n')">No, thanks</button><button class="btn sm" onclick="dcConsent('y')">Yes, that's fine</button></div></div></div>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
function dcGa(){{if(window.dcGaOn)return;window.dcGaOn=1;var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id={GA4_ID}';document.head.appendChild(s);gtag('js',new Date());gtag('config','{GA4_ID}',{{anonymize_ip:true}})}}
function dcConsent(v){{try{{localStorage.setItem('dcCk',v)}}catch(e){{}}document.getElementById('ckbar').hidden=true;if(v==='y')dcGa()}}
function dcCookieSettings(){{document.getElementById('ckbar').hidden=false;return false}}
function dcEv(n,p){{if(window.dcGaOn)gtag('event',n,p||{{}})}}
(function(){{var v=null;try{{v=localStorage.getItem('dcCk')}}catch(e){{}}if(v==='y')dcGa();else if(v!=='n')document.getElementById('ckbar').hidden=false}})();
(function(){{try{{if(!window.fetch||/bot|crawl|spider|headless/i.test(navigator.userAgent))return;var r='';try{{if(document.referrer){{var u=new URL(document.referrer);r=u.hostname}}}}catch(e){{}}fetch('https://www.dataclinic.co.uk/wp-json/dc/v1/pv?p='+encodeURIComponent(location.pathname)+'&r='+encodeURIComponent(r),{{method:'POST',mode:'no-cors',keepalive:true,credentials:'omit'}}).catch(function(){{}})}}catch(e){{}}}})();
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.href||'';
if(/\\.exe($|[?&])/i.test(h))dcEv('dc_com_download_click',{{product:/HardDrive/i.test(h)?'hdd':/HealthCheck/i.test(h)?'health':/PhotoVideo/i.test(h)?'repair':'card',page:location.pathname}});
else if(/buy\\.stripe\\.com/.test(h))dcEv('dc_com_buy_click',{{plan:(/bJe5k/.test(h)?'personal_28d':/dRm6o/.test(h)?'personal_1y':'business_1y'),page:location.pathname}})}});
</script>"""

CUR_NOTE = ('<div class="curnote"><span aria-hidden="true">💱</span><div>Prices are set in pounds sterling (GBP). '
            '<b>At checkout you see the price in your own currency</b>, with any sales tax for your country worked out '
            'automatically. Payment is handled by Stripe.</div></div>')



def dl_link(url):
    """Download buttons go through the cookieless counter on dataclinic.co.uk (snippet 18722), which redirects to the installer."""
    return "https://www.dataclinic.co.uk/wp-json/dc/v1/dl?f=" + url.rsplit("/", 1)[1] + "&amp;src=com"

def dl_hdd(label="Download free for Windows", cls="btn"):
    return f'<a class="{cls}" href="{dl_link(HDD["installer"])}">{label}</a>'


def dl_health(label="Download free for Windows", cls="btn"):
    return f'<a class="{cls}" href="{dl_link(HEALTH["installer"])}">{label}</a>'


def dl_repair(label="Download free to try", cls="btn"):
    return f'<a class="{cls}" href="{dl_link(REPAIR["installer"])}">{label}</a>'


def dl_card(label="Download free for Windows", cls="btn"):
    return f'<a class="{cls}" href="{dl_link(CARD["installer"])}">{label}</a>'


NOT_WINDOWS = ('<p class="notwin" hidden>This software runs on a Windows 10 or 11 PC — not on phones, tablets or Macs. '
               'Open this page on your Windows PC to download it, or <button class="linkbtn" onclick="dcCopy(this)">copy the link</button>.</p>'
               '<script>(function(){var u=navigator.userAgent;if(!/Windows/i.test(u)){document.querySelectorAll(".notwin").forEach(e=>e.hidden=false)}})();'
               'function dcCopy(b){try{navigator.clipboard.writeText(location.href);b.textContent="link copied"}catch(e){}}</script>')


def faq_block(qas, heading="Questions"):
    items = "".join(f"<details><summary>{E(q)}</summary><p>{a}</p></details>" for q, a in qas)
    return (f'<section id="faq" class="faq"><div class="wrap narrow"><h2>{heading}</h2>{items}</div></section>')


def faq_schema(qas):
    import re
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in qas]}


def band(title, text, button):
    return f'<section class="band"><div class="wrap"><h2>{title}</h2><p>{text}</p>{button}</div></section>'


def tab_hero(tabs, panels, label):
    """Home-page banner with one tab per product. tabs: [(id, name, sub)]; panels: inner HTML per tab (first is shown by default).
    The visitor picks a tab; nothing rotates on its own. All panels share one grid cell, so the banner keeps the height of the tallest."""
    btns = "".join(
        f'<button type="button" role="tab" id="ht-{i}" aria-controls="hp-{i}" aria-selected="{"true" if n == 0 else "false"}"'
        f'{"" if n == 0 else " tabindex=\"-1\""}><b>{name}</b><span>{sub}</span></button>'
        for n, (i, name, sub) in enumerate(tabs))
    pans = "".join(
        f'<div class="hpanel grid{" on" if n == 0 else ""}" role="tabpanel" id="hp-{tabs[n][0]}" aria-labelledby="ht-{tabs[n][0]}"'
        f'{"" if n == 0 else " aria-hidden=\"true\""}>{p}</div>'
        for n, p in enumerate(panels))
    js = ("<script>(function(){var bar=document.querySelector('.htabs');if(!bar)return;var b=[].slice.call(bar.querySelectorAll('[role=tab]'));"
          "function go(t,f){b.forEach(function(x){var on=x===t,p=document.getElementById(x.getAttribute('aria-controls'));"
          "x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;p.classList.toggle('on',on);p.setAttribute('aria-hidden',!on);"
          "p.querySelectorAll('a,button').forEach(function(a){a.tabIndex=on?0:-1})});if(f)t.focus();"
          "try{if(window.gtag)gtag('event','dc_com_hero_tab',{tab:t.id.slice(3)})}catch(e){}}"
          "b.forEach(function(x,i){x.addEventListener('click',function(){go(x)});x.addEventListener('keydown',function(e){var k=e.key,j=-1;"
          "if(k==='ArrowRight')j=(i+1)%b.length;else if(k==='ArrowLeft')j=(i-1+b.length)%b.length;else if(k==='Home')j=0;else if(k==='End')j=b.length-1;"
          "if(j>=0){e.preventDefault();go(b[j],1)}})});"
          "document.querySelectorAll('.hpanel:not(.on)').forEach(function(p){p.querySelectorAll('a,button').forEach(function(a){a.tabIndex=-1})})})();</script>")
    return (f'<section class="hero htab"><div class="wrap"><div class="htabs" role="tablist" aria-label="{label}">{btns}</div>'
            f'<div class="hpanels">{pans}</div></div></section>{js}')
