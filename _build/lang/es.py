"""Spanish (es) — dataclinic.com/es/. Written for native readers (neutral international Spanish, "tú"), not word for word.

Rules (I18N.md): prices, honest limits and safety warnings exactly as in English; product names stay in English
(Data Clinic Recovery for Hard Drives, …); in-app button names are not quoted because the app's Spanish labels
were not visible to this task — steps describe where to go instead. Legal pages are NOT translated: links go to
the English versions, with the footer note that the English text governs.

Do NOT import pages.py here (it would render the English pages before build.py knows which translations exist).
Each page records the CONTENT-LOG / git date of the English original it was translated from ("src"), so later
runs can see when an English page changed after its translation.
"""
from config import *
from layout import tab_hero, pay_link, dl_hdd, dl_card, dl_health, dl_repair, faq_block, faq_schema, band, dl_link, E
import i18n

T = i18n.UI["es"]
H = HDD
NOT_WINDOWS = (f'<p class="notwin" hidden>{T["not_windows"]}</p>'
               '<script>(function(){var u=navigator.userAgent;if(!/Windows/i.test(u)){document.querySelectorAll(".notwin").forEach(e=>e.hidden=false)}})();'
               f'function dcCopy(b){{try{{navigator.clipboard.writeText(location.href);b.textContent="{T["copied"]}"}}catch(e){{}}}}</script>')
CUR_NOTE = f'<div class="curnote"><span aria-hidden="true">💱</span><div>{T["cur_note"]}</div></div>'
LAB_NOTE = (f'El laboratorio propio de Data Clinic está en el Reino Unido (<a href="{CO_UK}/">dataclinic.co.uk</a>). '
            'En otros países, lleva la unidad a un laboratorio profesional de recuperación de datos cercano y, hasta entonces, deja de usarla.')
EN_NOTE = ' <span class="muted small">(en inglés)</span>'

# When config.py's English "what's new" changes (a new release), the Spanish text below is out of date:
# the build then shows the current English text instead, and the next language run translates it.
WHATSNEW_SRC = HDD["whatsnew"] if HDD["version"] == "1.1.2" else None
WHATSNEW = ("Corrige un aviso falso de «signos de fallo físico» que podían recibir algunas unidades sanas en cajas USB "
            "tras un escaneo rápido. La pantalla de escaneo muestra ahora un progreso constante de principio a fin, y el programa "
            "puede enviar recuentos de uso anónimos, que puedes desactivar en la configuración. Instálala encima de la 1.1.1: "
            "tu clave de licencia se conserva.") if WHATSNEW_SRC == HDD["whatsnew"] else HDD["whatsnew"]
RELEASED = {"November 2026": "noviembre de 2026", "28-10-2026": "28-10-2026"}


def price_cards(src):
    src = "es_" + src
    return f"""<div class="prices">
<div class="price"><h3>Personal — 28 días</h3><div class="amt">£39.99</div><div class="per">Pago único. Nunca se renueva.</div>
<ul><li>Un trabajo de recuperación en tus propias unidades</li><li>Todo lo que hace el software</li><li>¿Cambias de opinión? Reembolso en un plazo de 14 días</li></ul>
<a class="btn line" href="{pay_link('personal_28d', src)}">Comprar — £39.99</a></div>
<div class="price best"><h3>Personal — 1 año</h3><div class="amt">£69.99</div><div class="per">Se renueva cada año · te avisamos por email antes · cancela cuando quieras</div>
<ul><li>Tus propias unidades, todo el año</li><li>Todo lo que hace el software</li><li>Garantía de recuperación: 30 días</li><li>Cuesta menos que dos licencias de 28 días</li></ul>
<a class="btn" href="{pay_link('personal_1y', src)}">Comprar — £69.99</a></div>
<div class="price"><h3>Empresa — 1 año</h3><div class="amt">£149</div><div class="per">Se renueva cada año · te avisamos por email antes · cancela cuando quieras</div>
<ul><li>Talleres de reparación de PC, soporte informático y otras empresas</li><li>Uso comercial en unidades de clientes</li><li>Hasta 3 PC en una misma empresa</li><li>El nombre de tu empresa en el informe del trabajo</li></ul>
<a class="btn line" href="{pay_link('business_1y', src)}">Comprar — £149</a></div>
</div>"""


def how_video(slug, ev, mb, heading):
    return (f'<div class="pvvid" id="video"><h3>{heading}</h3><p class="muted">Pantallas reales del programa, paso a paso. Los rótulos en pantalla están en inglés y no hace falta sonido.</p>\n'
            f'<video controls playsinline preload="none" width="1920" height="1080" poster="/img/{slug}-video-poster.jpg" '
            f'onplay="if(!this.dataset.p){{this.dataset.p=1;dcEv(\'dc_com_video_play\',{{video:\'{ev}\'}})}}">'
            f'<source src="/img/{slug}-how-it-works.mp4" type="video/mp4">Tu navegador no puede reproducir este video. '
            f'<a href="/img/{slug}-how-it-works.mp4">Descárgalo ({str(mb).replace(".", ",")} MB)</a>.</video></div>')


def app_schema(prod, url, offers, extra=None):
    d = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": prod["name"], "inLanguage": "es",
         "operatingSystem": "Windows 10, Windows 11 (64-bit)", "applicationCategory": "UtilitiesApplication",
         "softwareVersion": prod["version"], "downloadUrl": prod["installer"], "fileSize": prod["size"],
         "url": SITE + "/es" + url, "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}, "offers": offers}
    d.update(extra or {})
    return d


HDD_APP = app_schema(H, "/hard-drive-recovery-software/",
                     [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "GBP", "url": SITE + "/es/pricing/"}
                      for n, p in [("Escaneo y vista previa gratis", "0"), ("Licencia personal, 28 días", "39.99"),
                                   ("Licencia personal, 1 año", "69.99"), ("Licencia de empresa, 1 año", "149")]],
                     {"image": SITE + "/img/hdd-02-results-screen.jpg"})
CARD_APP = app_schema(CARD, "/memory-card-recovery-software/", {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
                      {"isAccessibleForFree": True})
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Data Clinic Ltd", "url": SITE + "/",
       "logo": SITE + "/img/logo.png", "sameAs": [CO_UK + "/"], "email": SUPPORT_EMAIL, "foundingDate": "2002"}

PAGES = {}

# ================================================================ HOME  (English original: 2026-12-10)
PAGES["/"] = dict(src="2026-12-10",
    title="Programa de recuperación de datos para Windows: mira tus archivos antes de pagar | Data Clinic",
    desc="Recupera archivos borrados, formateados y perdidos de discos duros, SSD, memorias USB y tarjetas de memoria. Escaneo y vista previa gratis, Ask Rex AI y solo lectura. De una empresa de recuperación de datos en activo desde 2002.",
    schema=[ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": "Data Clinic Recovery Software", "url": SITE + "/es/", "inLanguage": "es"}],
    body=f"""
{tab_hero([("hdd", "Discos duros", "Escaneo gratis · desde £39.99"), ("card", "Tarjetas de memoria", "Gratis"), ("health", "Estado de la unidad", "Gratis"), ("repair", "Reparar fotos y videos", "Diagnóstico y vista previa gratis")], [
f"""<div>
<div class="rexpill"><b>NUEVO</b> Ask Rex AI: describe con tus palabras lo que has perdido</div>
<p class="eyebrow">Software de recuperación de datos para Windows</p>
<h1>Recupera tus archivos perdidos. <em>Míralos antes de pagar.</em></h1>
<p class="lead">Software de recuperación de datos hecho por una empresa de recuperación de datos. Encuentra archivos borrados y perdidos en discos duros, SSD, memorias USB y tarjetas de memoria, y sabe cuándo una unidad necesita algo más que software.</p>
<div class="ctas">{dl_hdd("Descarga gratis para Windows")}<a class="btn ghost" href="/hard-drive-recovery-software/">Sobre Recovery for Hard Drives</a></div>
<p class="fine">Windows 10/11 (64 bits) · escaneo y vista previa gratis · licencias desde £39.99, que verás en tu moneda al pagar</p>
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Resultados del escaneo con vistas previas, carpetas y un veredicto honesto para cada archivo" width="1400" height="724" fetchpriority="high"></div>""",
f"""<div>
<p class="eyebrow">Software gratis para Windows · tarjetas SD y microSD</p>
<h2 class="h1">¿Has perdido fotos o videos de una tarjeta de memoria? <em>Recupéralos gratis.</em></h2>
<p class="lead">Una herramienta gratuita de los ingenieros de Data Clinic para tarjetas SD y microSD de cámaras, drones y teléfonos. Sin registro y sin trampas.</p>
<div class="ctas">{dl_card(f"Descarga gratis — {CARD['size']}")}<a class="btn ghost" href="/memory-card-recovery-software/">Sobre Recovery for Memory Cards</a></div>
<p class="fine">Windows 10/11, 64 bits · versión {CARD['version']} · firmado por Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-memory-cards.jpg" alt="Elige la tarjeta de memoria que quieres escanear: la herramienta solo muestra tarjetas extraíbles y nunca las modifica" width="980" height="380" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Herramienta gratis para Windows · discos duros, SSD y unidades USB</p>
<h2 class="h1">¿Está a punto de fallar tu unidad? <em>Descúbrelo con palabras claras, gratis.</em></h2>
<p class="lead">Drive Health Check de Data Clinic lee el informe de estado de cada unidad y te dice si está sana, si debes hacer una copia ya o si no deberías seguir usándola. Nunca escribe en ninguna unidad, ni la repara ni la formatea.</p>
<div class="ctas">{dl_health(f"Descarga gratis — {HEALTH['size']}")}<a class="btn ghost" href="/drive-health-check/">Sobre Drive Health Check</a></div>
<p class="fine">Windows 10/11, 64 bits · versión {HEALTH['version']} · firmado por Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-health-check.jpg" alt="Drive Health Check muestra cada unidad del PC con su veredicto" width="1280" height="520" loading="lazy"></div>""",
f"""<div>
<p class="eyebrow">Data Clinic Photo &amp; Video Repair · Windows</p>
<h2 class="h1">¿Fotos o videos que no se abren? <em>Repáralos.</em></h2>
<p class="lead">Repara fotos JPEG dañadas, archivos RAW de cámara y videos MP4/MOV, incluso los que se cortaron cuando la cámara o el teléfono se quedó sin batería. Ves el resultado antes de guardar. Tus originales nunca se modifican.</p>
<div class="ctas">{dl_repair(f"Descarga gratis — {REPAIR['size']}")}<a class="btn ghost" href="/photo-video-repair/">Sobre Photo &amp; Video Repair</a></div>
<p class="fine">Diagnóstico y vista previa gratis · Windows 10/11, 64 bits · versión {REPAIR['version']} · firmado por Data Clinic Ltd</p>
</div>
<div class="shot"><img src="/img/card-photo-video-repair.jpg" alt="Photo &amp; Video Repair revisa una lista de fotos y videos y dice qué se puede salvar" width="1264" height="825" loading="lazy"></div>"""],
"Nuestros productos")}
<div class="wrap">{NOT_WINDOWS}</div>
<div class="trust"><div class="wrap"><span>Escaneo y vista previa gratis</span><span>Solo lectura</span><span>Comprueba primero el estado de la unidad</span><span>13 idiomas, también español</span><span>Desde 2002</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Nuestro software</p><h2>Cuatro productos, cada uno hecho para su tarea</h2></div>
<div class="prods">
<a class="prod" href="/hard-drive-recovery-software/"><div class="pshot"><img src="/img/card-hard-drives.jpg" alt="" width="925" height="511" loading="lazy"></div>
<div class="body"><p class="kind">Software de recuperación</p><h3>Recovery for Hard Drives</h3><p>Discos duros, SSD y memorias USB: archivos borrados, unidades formateadas, unidades RAW y discos de Mac en Windows. Con Ask Rex AI integrado.</p>
<div class="foot"><span class="pill">Escaneo gratis · licencias desde £39.99</span><span class="go">Ver producto →</span></div></div></a>
<a class="prod" href="/memory-card-recovery-software/"><div class="pshot"><img src="/img/card-memory-cards.jpg" alt="" width="980" height="380" loading="lazy"></div>
<div class="body"><p class="kind">Software de recuperación</p><h3>Recovery for Memory Cards</h3><p>Tarjetas SD y microSD de cámaras, drones y teléfonos: fotos y videos borrados o formateados.</p>
<div class="foot"><span class="pill free">Totalmente gratis</span><span class="go">Ver producto →</span></div></div></a>
<a class="prod" href="/drive-health-check/"><div class="pshot"><span class="badge">Nuevo: Drive Health Monitor</span><img src="/img/card-health-check.jpg" alt="" width="1280" height="520" loading="lazy"></div>
<div class="body"><p class="kind">Estado de la unidad</p><h3>Drive Health Check</h3><p>¿Está a punto de fallar una unidad? Revisa todos los discos duros, SSD y unidades USB de tu PC y da un veredicto claro. Nunca escribe en ninguna unidad.</p>
<div class="foot"><span class="pill free">Totalmente gratis</span><span class="go">Ver producto →</span></div></div></a>
<a class="prod" href="/photo-video-repair/"><div class="pshot"><span class="badge">Nuevo</span><img src="/img/card-photo-video-repair.jpg" alt="" width="1264" height="825" loading="lazy"></div>
<div class="body"><p class="kind">Reparación de archivos</p><h3>Photo &amp; Video Repair</h3><p>¿Fotos o videos que no se abren, o se abren rotos? Repara JPEG dañados y videos MP4/MOV, incluidos los grabados cuando la cámara o el teléfono se quedó sin batería. Nunca modifica tus originales.</p>
<div class="foot"><span class="pill">Diagnóstico y vista previa gratis · incluido con cada licencia</span><span class="go">Ver producto →</span></div></div></a>
</div>
<p class="center muted small">¿No lo tienes claro? <a href="/which-software/">Responde a dos preguntas</a> y te indicamos el adecuado.</p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Qué recupera</p><h2>Cuando la unidad funciona pero los archivos ya no están</h2>
<p class="intro">Borrados por error, una unidad formateada o un disco que Windows de repente no puede leer: si la unidad en sí funciona, este es el punto de partida.</p></div>
<div class="cards">
<div class="card"><div class="ico">🗑️</div><h3>Archivos borrados</h3><p>Mayús+Supr (Shift+Supr), la papelera de reciclaje vaciada, una carpeta que ha desaparecido: los encuentra con sus nombres y carpetas originales siempre que las tablas de archivos de la unidad aún los registren.</p><a href="/guides/recover-deleted-files-recycle-bin/">Guía →</a></div>
<div class="card"><div class="ico">💽</div><h3>Unidades formateadas</h3><p>El escaneo profundo lee la unidad entera y reconoce decenas de tipos de archivo por su contenido: fotos, video, música, documentos, correo y archivos comprimidos.</p><a href="/guides/recover-formatted-hard-drive/">Guía →</a></div>
<div class="card"><div class="ico">⚠️</div><h3>«Es necesario formatear el disco»</h3><p>Las unidades que aparecen como RAW, o con el sistema de archivos dañado, normalmente se pueden leer sin formatear, y los archivos se pueden copiar a salvo.</p><a href="/guides/you-need-to-format-the-disk/">Guía →</a></div>
<div class="card"><div class="ico">🍎</div><h3>Discos de Mac en Windows</h3><p>Lee unidades de Mac con APFS, HFS+ y HFS que Windows no puede abrir, y copia los archivos. Sin necesidad de un Mac.</p><a href="/guides/read-mac-drive-on-windows/">Guía →</a></div>
<div class="card"><div class="ico">🔌</div><h3>Discos externos y memorias USB</h3><p>Discos duros externos, SSD y memorias USB, además de las unidades internas que no sean la que usa Windows para arrancar.</p><a href="/guides/recover-deleted-files-external-hard-drive/">Guía →</a></div>
<div class="card"><div class="ico">📷</div><h3>Tarjetas de memoria</h3><p>Fotos y videos borrados o formateados en tarjetas SD y microSD, con nuestra herramienta gratuita para tarjetas.</p><a href="/guides/recover-deleted-photos-sd-card/">Guía →</a></div>
</div></div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI · en Recovery for Hard Drives</p>
<h2>Solo di lo que has perdido</h2>
<p>Abre <b>Ask Rex AI</b> y descríbelo como se lo contarías a una persona: <i>«la carpeta que borré, llamada Dave»</i>, <i>«todas mis fotos del verano pasado»</i>, <i>«Windows dice que hay que formatear el disco y tengo miedo»</i>.</p>
<ul class="ticks">
<li>Rex explica qué es lo más probable que ocurra y propone un plan: qué escaneo hacer y qué archivos elegir.</li>
<li>Nada empieza hasta que tú dices <b>Sí</b>. Rex nunca pulsa nada por su cuenta.</li>
<li>El software comprueba cada plan con sus propias reglas de seguridad: una unidad que está fallando no recibe ningún plan.</li>
<li>Desactivado hasta que lo activas. Tus archivos, su contenido y la lista de nombres de archivo nunca se envían.</li>
</ul>
<p class="note">Gratis para planificar y escanear, con un límite diario. Funciona con Claude, el modelo de IA de Anthropic; no está disponible donde el servicio de Anthropic no se ofrece.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Ask Rex propone un plan para recuperar una carpeta borrada" width="488" height="882" loading="lazy"></div>
</div></section>

<section><div class="wrap split rev">
<div class="shot"><img src="/img/hdd-03-drive-health-smart.jpg" alt="Comprobación del estado de la unidad antes de cualquier escaneo" width="1120" height="430" loading="lazy"></div>
<div>
<p class="eyebrow blue">Hecho por una empresa de recuperación de datos</p>
<h2>Un software que sabe cuándo parar</h2>
<p>La mayoría de los programas de recuperación escanean sin problema una unidad que se está muriendo hasta dejarla sin salvación. El nuestro lo han escrito los ingenieros de Data Clinic, que recuperan datos de unidades averiadas desde 2002, así que se comporta como lo harían ellos.</p>
<ul class="ticks">
<li><b>Primero, el estado de la unidad.</b> Lee el informe de salud de la propia unidad antes de escanear nada, y se niega a escanear una unidad que informa de un fallo.</li>
<li><b>Solo lectura.</b> Nunca escribe en la unidad que escanea, ni la repara ni la formatea, y no te deja guardar los archivos en ella.</li>
<li><b>Veredictos honestos.</b> Cada archivo muestra si de verdad se puede recuperar antes de que pagues; los que ya no existen aparecen como perdidos.</li>
</ul>
</div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Precios</p><h2>Escanea y previsualiza gratis. Paga solo para recuperar.</h2>
<p class="intro">Cada licencia de Recovery for Hard Drives incluye todo lo que hace el software. La herramienta para tarjetas de memoria es gratuita.</p></div>
{price_cards('home')}
{CUR_NOTE}
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Guías</p><h2>Empieza por la guía adecuada</h2></div>
<ul class="glist">
<li><a href="/guides/recover-deleted-files-recycle-bin/">Recuperar archivos borrados de la papelera de reciclaje o con Mayús+Supr</a></li>
<li><a href="/guides/recover-formatted-hard-drive/">Recuperar archivos de un disco duro formateado</a></li>
<li><a href="/guides/drive-shows-raw/">¿La unidad aparece como RAW? Recupera tus archivos sin formatear</a></li>
<li><a href="/guides/is-my-hard-drive-failing/">¿Está fallando mi disco duro? Las señales y cuándo parar</a></li>
<li><a href="/guides/ssd-deleted-files-trim/">¿Se pueden recuperar archivos borrados de un SSD?</a></li>
<li><a href="/guides/">Todas las guías →</a></li>
</ul>
</div></section>
{band("Descubre qué se puede recuperar, gratis", "Descarga, escanea y previsualiza sin pagar nada. Windows 10 u 11, 64 bits.", dl_hdd("Descarga gratis"))}
""")

# ================================================================ PRICING  (English original: 2026-12-10)
PRICING_FAQ = [
    ("¿Mi licencia sirve para Photo & Video Repair?", "Sí. Data Clinic Photo & Video Repair usa la misma clave de licencia, y las tres licencias de Recovery for Hard Drives la incluyen. <a href=\"/photo-video-repair/\">Sobre Photo & Video Repair →</a>"),
    ("¿En qué moneda pagaré?", "Los precios están fijados en libras esterlinas. En el pago verás el precio en tu propia moneda, con los impuestos que correspondan a tu país calculados automáticamente."),
    ("¿Cómo recibo mi clave de licencia?", "Por email, justo después del pago. Abre el software, ve a la ventana de licencia (en el menú Ayuda, o en el paso de guardar archivos), pega la clave y aplícala."),
    ("¿Qué licencia necesito?", "Para tus propias unidades, una licencia Personal: 28 días para un único trabajo de recuperación, o un año si quieres tenerla a mano. Si recuperas datos para clientes —un taller de reparación de PC o un servicio de soporte informático— necesitas la licencia de Empresa, que permite el uso comercial en hasta tres PC de una misma empresa."),
    ("¿Puedo pedir un reembolso?", "Sí. Una licencia se puede reembolsar en un plazo de 14 días desde la compra, sin preguntas. Si los archivos que el software mostró como recuperables resultan inservibles y el soporte no puede solucionarlo, te devolvemos el importe completo: en 14 días para una licencia de 28 días, o en 30 días para una anual. Consulta la <a href=\"/legal/refund-policy/\">política de reembolso</a>" + EN_NOTE + "."),
    ("¿Las licencias anuales se renuevan automáticamente?", "Sí. Te enviamos un email antes de la renovación y puedes cancelar cuando quieras. Si no querías la renovación, te la reembolsamos íntegramente si lo pides en un plazo de 14 días. Una licencia de 28 días nunca se renueva."),
    ("¿Quién vende la licencia?", "Las licencias se venden a través de Onelink (o «Link»), el servicio de comerciante registrado de Stripe, que gestiona el pago, los impuestos, los recibos y los reembolsos; tu recibo dirá «Sold through Onelink». La licencia en sí la concede Data Clinic Ltd."),
]
PAGES["/pricing/"] = dict(src="2026-12-10",
    title="Precios — Data Clinic Recovery Software",
    desc="Recovery for Hard Drives: escaneo y vista previa gratis; licencias desde £39.99, que verás en tu moneda al pagar. Recovery for Memory Cards es gratis.",
    schema=[faq_schema(PRICING_FAQ)], crumbs=[("/", T["home"]), ("/pricing/", "Precios")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Precios</h1>
<p class="intro">Escanear y previsualizar siempre es gratis. Solo pagas para guardar los archivos recuperados con Recovery for Hard Drives, y la herramienta para tarjetas de memoria es gratuita.</p></div></section>
<section class="tight"><div class="wrap">
<h2 class="center">Recovery for Hard Drives</h2>
{price_cards('pricing')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Cada licencia incluye todo lo que hace el software: escaneo rápido, escaneo profundo, creación de imagen, Ask Rex y el informe del trabajo. Lo que cambia es quién puede usarla, durante cuánto tiempo y los extras para empresas. Cada licencia también desbloquea <a href="/photo-video-repair/">Data Clinic Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap split">
<div><h2>Recovery for Memory Cards</h2><p>Tarjetas SD y microSD. <b>Gratis</b>: sin prueba limitada, sin registro y sin ventas adicionales dentro de la aplicación.</p>{dl_card("Descarga gratis", "btn line")}</div>
<div><h3>Si resulta que la unidad necesita un laboratorio</h3><p class="muted">Algunas unidades están fuera del alcance de cualquier software. Si la tuya resulta tener una avería física, puedes pedir el reembolso completo. Quienes tienen licencia y envían la unidad al laboratorio de Data Clinic en el Reino Unido obtienen además una ventaja: el importe de una licencia Personal se descuenta del precio del laboratorio (en los 90 días siguientes a la compra), y las licencias de Empresa tienen un 10 % de descuento en trabajos de laboratorio. Detalles en la <a href="/legal/refund-policy/">política de reembolso</a>{EN_NOTE}.</p></div>
</div></section>
{faq_block(PRICING_FAQ, "Preguntas")}
""")

# ================================================================ CHOOSER  (English original: 2026-12-10)
_LN = LAB_NOTE.replace("'", "&#39;")
PAGES["/which-software/"] = dict(src="2026-12-10",
    title="¿Qué programa de recuperación de datos necesito? | Data Clinic",
    desc="Dos preguntas para encontrar la herramienta de recuperación de Data Clinic adecuada para tu disco, tarjeta o memoria USB, y saber cuándo el software no es la solución.",
    crumbs=[("/", T["home"]), ("/which-software/", "¿Qué programa necesito?")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>¿Qué programa necesito?</h1>
<p class="intro">Dos preguntas rápidas para que descargues la herramienta adecuada, o sepas cuándo el software no es la solución.</p></div></section>
<section class="tight"><div class="wrap narrow">
<div class="chooser" id="ch">
<fieldset><legend>1. ¿Dónde estaban los archivos?</legend>
<label><input type="radio" name="dev" value="card"> En una tarjeta de memoria SD o microSD (cámara, dron, teléfono)</label>
<label><input type="radio" name="dev" value="usb"> En una memoria USB</label>
<label><input type="radio" name="dev" value="hdd"> En un disco duro externo o un SSD</label>
<label><input type="radio" name="dev" value="int"> En una unidad dentro de mi PC</label>
<label><input type="radio" name="dev" value="mac"> En un Mac o en una unidad formateada en Mac</label>
</fieldset>
<fieldset><legend>2. ¿Qué hace la unidad?</legend>
<label><input type="radio" name="sym" value="ok"> Funciona: los archivos se borraron o la unidad se formateó</label>
<label><input type="radio" name="sym" value="raw"> Windows me pide formatearla, o aparece como RAW</label>
<label><input type="radio" name="sym" value="phys"> Hace clics, no se detecta, muestra 0 MB o se desconecta una y otra vez</label>
</fieldset>
<div class="answer" id="ans" aria-live="polite"><p class="muted">Elige una respuesta en cada pregunta.</p></div>
</div>
<p class="center small" style="margin-top:14px"><b>¿Ya tienes los archivos, pero no se abren?</b> Las fotos que se ven medio grises o no se abren, o los videos que no se reproducen tras un corte de batería, necesitan <a href="/photo-video-repair/">Photo &amp; Video Repair</a>.</p>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>De un vistazo</h2>
<table class="tbl"><thead><tr><th></th><th>Recovery for Hard Drives</th><th>Recovery for Memory Cards</th></tr></thead><tbody>
<tr><td>Discos duros y SSD</td><td>✓</td><td>—</td></tr>
<tr><td>Memorias USB</td><td>✓</td><td>—</td></tr>
<tr><td>Tarjetas SD y microSD</td><td>✓ (en un lector de tarjetas USB)</td><td>✓</td></tr>
<tr><td>Discos de Mac (APFS, HFS+) en Windows</td><td>✓</td><td>—</td></tr>
<tr><td>Tipos de archivo por contenido (escaneo profundo)</td><td>Decenas, más los tuyos propios</td><td>17 formatos de foto, video, audio y documentos</td></tr>
<tr><td>Estado de la unidad, creación de imagen, Ask Rex AI</td><td>✓</td><td>—</td></tr>
<tr><td>Precio</td><td>Escaneo gratis; licencia para recuperar</td><td>Gratis</td></tr>
</tbody></table>
</div></section>
<script>
(function(){{
var A={{
 card:'<h3>Recovery for Memory Cards (gratis)</h3><p>Hecho para tarjetas SD y microSD. Conecta la tarjeta con un lector de tarjetas.</p><a class="btn" href="/memory-card-recovery-software/">Obtener la herramienta para tarjetas</a>',
 hdd:'<h3>Recovery for Hard Drives</h3><p>Escaneo y vista previa gratis; solo necesitas una licencia para guardar los archivos.</p><a class="btn" href="/hard-drive-recovery-software/">Obtener Recovery for Hard Drives</a>',
 int:'<h3>Recovery for Hard Drives, en otro PC</h3><p>Para protegerla, el software nunca escanea la unidad desde la que arranca Windows. Deja de usar el PC, saca la unidad y conéctala a otro PC con Windows mediante un adaptador USB. Las demás unidades internas se pueden escanear directamente. Si la unidad es un SSD, lee <a href="/guides/ssd-deleted-files-trim/">esto primero</a>.</p><a class="btn" href="/hard-drive-recovery-software/">Obtener Recovery for Hard Drives</a>',
 mac:'<h3>Recovery for Hard Drives, en un PC con Windows</h3><p>El software funciona en Windows y lee unidades de Mac con APFS, HFS+ y HFS. Conecta la unidad del Mac a un PC con Windows. Todavía no hay una edición para Mac.</p><a class="btn" href="/guides/read-mac-drive-on-windows/">Leer la guía sobre discos de Mac</a>',
 raw:'<p><b>No la formatees.</b> Pulsa Cancelar en el mensaje de formateo: formatear dificulta la recuperación. Mira <a href="/guides/you-need-to-format-the-disk/">qué hacer en su lugar</a>.</p>',
 phys:'<h3>Esto necesita un laboratorio, no software</h3><p>Los clics, que no se detecte, 0 MB o las desconexiones constantes son averías físicas. Usar cualquier software de recuperación puede empeorarlas. Deja de usar la unidad y llévala a un laboratorio profesional de recuperación de datos. {_LN}</p><p><a href="/guides/is-my-hard-drive-failing/">Señales de que una unidad está fallando →</a></p>'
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

# ================================================================ DOWNLOAD  (English original: 2026-12-10)
def _rel(x):
    return RELEASED.get(x, x)


PAGES["/download/"] = dict(src="2026-12-10",
    title="Descargar Data Clinic Recovery Software para Windows",
    desc="Descarga Data Clinic Recovery for Hard Drives y Recovery for Memory Cards (gratis). Instaladores firmados para Windows 10 y 11, sumas de comprobación y ayuda para instalar.",
    crumbs=[("/", T["home"]), ("/download/", "Descargas")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Descargas</h1>
<p class="intro">Los cuatro instaladores están firmados digitalmente por Data Clinic Ltd. Windows 10 u 11, 64 bits. Recovery for Hard Drives está en español y sigue el idioma de Windows.</p>{NOT_WINDOWS}</div></section>
<section class="tight"><div class="wrap">
<div class="dlrow">
<div class="dlbox"><h2>Recovery for Hard Drives</h2>
<p>Discos duros, SSD y memorias USB. Escaneo y vista previa gratis; licencia para guardar los archivos recuperados.</p>
<p class="meta">Versión {H['version']} · {_rel(H['released'])} · {H['size'].replace('.', ',')} · necesita permisos de administrador</p>
{dl_hdd("Descargar " + H['version'])}
<p class="meta">SHA-256: <code>{H['sha256']}</code></p>
<p class="small"><a href="/hard-drive-recovery-software/">Detalles del producto</a> · Novedades: {WHATSNEW}</p></div>
<div class="dlbox"><h2>Recovery for Memory Cards</h2>
<p>Tarjetas SD y microSD. Totalmente gratis.</p>
<p class="meta">Versión {CARD['version']} · {_rel(CARD['released'])} · {CARD['size']}</p>
{dl_card("Descargar " + CARD['version'])}
<p class="meta">SHA-256: <code>{CARD['sha256']}</code></p>
<p class="small"><a href="/memory-card-recovery-software/">Detalles del producto</a></p></div>
<div class="dlbox"><h2>Drive Health Check</h2>
<p>Revisa el estado de cada unidad y lo explica con palabras claras. Totalmente gratis. Nunca escribe en ninguna unidad.</p>
<p class="meta">Versión {HEALTH['version']} · {_rel(HEALTH['released'])} · {HEALTH['size'].replace('.', ',')} · pide permiso de administrador</p>
{dl_health("Descargar " + HEALTH['version'])}
<p class="meta">SHA-256: <code>{HEALTH['sha256']}</code></p>
<p class="small"><a href="/drive-health-check/">Detalles del producto</a></p></div>
<div class="dlbox"><h2>Photo &amp; Video Repair</h2>
<p>Repara fotos y videos que no se abren. Diagnóstico y vista previa gratis; para guardar se necesita una clave de licencia de Data Clinic.</p>
<p class="meta">Versión {REPAIR['version']} · {_rel(REPAIR['released'])} · {REPAIR['size'].replace('.', ',')} · no necesita permisos de administrador</p>
{dl_repair("Descargar " + REPAIR['version'])}
<p class="meta">SHA-256: <code>{REPAIR['sha256']}</code></p>
<p class="small"><a href="/photo-video-repair/">Detalles del producto</a></p></div>
</div>
</div></section>
<section class="alt tight"><div class="wrap narrow">
<h2>Instalación</h2>
<ol class="numbered">
<li><b>Instálalo en una unidad distinta de la que vas a recuperar.</b> Nunca descargues ni instales software de recuperación en la unidad que tiene los archivos perdidos: el instalador podría sobrescribirlos.</li>
<li><b>Ejecuta el instalador.</b> Windows te pide permiso porque el software lee las unidades directamente. Comprueba que el editor verificado es <b>Data Clinic Ltd</b>.</li>
<li><b>Si aparece Microsoft SmartScreen</b> («Windows protegió su PC»), haz clic en <b>Más información</b>, comprueba que el editor es Data Clinic Ltd y luego en <b>Ejecutar de todas formas</b>. SmartScreen es prudente con el software recién publicado, sea de quien sea; cada nueva versión se envía a Microsoft.</li>
<li><b>Actualizaciones.</b> Cuando Recovery for Hard Drives se inicia con conexión a internet, te avisa si hay una versión más reciente. Instala la nueva versión encima de la anterior; tu clave de licencia se conserva.</li>
</ol>
<p class="small muted">Para comprobar una descarga, ejecuta <code>certutil -hashfile &lt;archivo&gt; SHA256</code> en el Símbolo del sistema y compara el resultado con las sumas de comprobación de arriba.</p>
</div></section>
""")

# ================================================================ SUPPORT  (English original: 2026-12-10)
SUPPORT_FAQ = [
    ("He comprado una licencia. ¿Dónde está mi clave?", f"Se envía por email justo después del pago, normalmente en pocos minutos. Revisa la carpeta de spam. Si no ha llegado en 30 minutos, escribe a <a href=\"mailto:{SUPPORT_EMAIL}\">{SUPPORT_EMAIL}</a> con tu número de pedido."),
    ("¿Cómo introduzco mi clave de licencia?", "Abre Recovery for Hard Drives, ve a la ventana de licencia (en el menú Ayuda, o en el paso de guardar archivos), pega la clave y aplícala. La clave se guarda por usuario de Windows, así que otra cuenta en el mismo PC tendrá que introducirla de nuevo."),
    ("Mi licencia anual se ha renovado. ¿Necesito una clave nueva?", "No. El programa recoge la clave renovada por sí solo la próxima vez que se inicie con conexión a internet."),
    ("¿Cómo cancelo una licencia anual?", f"Usa el enlace del email que te enviamos antes de cada renovación, o escribe a {SUPPORT_EMAIL}. Si no querías la renovación, te la reembolsamos íntegramente si lo pides en un plazo de 14 días."),
    ("¿Cómo pido un reembolso?", "Escribe a <a href=\"mailto:customerservices@dataclinic.co.uk\">customerservices@dataclinic.co.uk</a> con tu número de pedido. Onelink/Stripe devuelve el dinero a tu método de pago original y la clave se desactiva. Consulta la <a href=\"/legal/refund-policy/\">política de reembolso</a>" + EN_NOTE + "."),
    ("Windows dice «Windows protegió su PC».", "Es Microsoft SmartScreen, que es prudente con el software nuevo. Haz clic en Más información, comprueba que el editor es Data Clinic Ltd y luego en Ejecutar de todas formas."),
    ("Mi unidad no aparece en la lista.", "La unidad desde la que arranca Windows nunca aparece, a propósito. Otras unidades pueden faltar si Windows no las ve en absoluto: compruébalo en Administración de discos. Una unidad que Windows no detecta, o que muestra 0 MB, normalmente tiene una avería física: deja de usarla. Mira las <a href=\"/guides/is-my-hard-drive-failing/\">señales de que una unidad está fallando</a>."),
    ("El software dice que mi unidad está fallando.", "Deja de usar la unidad: cada nueva lectura puede empeorar las cosas, y el software no puede arreglar una avería física. Puedes pedir el reembolso completo. " + LAB_NOTE),
    ("¿Cómo envío un informe de problema?", "En Recovery for Hard Drives, usa el menú Ayuda. El informe incluye tu descripción y el registro técnico del programa; puedes guardarlo en un archivo y leerlo antes de enviarlo."),
]
PAGES["/support/"] = dict(src="2026-12-10",
    title="Soporte — Data Clinic Recovery Software",
    desc="Ayuda con claves de licencia, instalación, SmartScreen, reembolsos y renovaciones del software de recuperación de Data Clinic, y cómo contactar con soporte.",
    schema=[faq_schema(SUPPORT_FAQ)], crumbs=[("/", T["home"]), ("/support/", "Soporte")],
    body=f"""
<section class="pagehead"><div class="wrap center"><h1>Soporte</h1>
<p class="intro">Respuestas a las preguntas más habituales, y un equipo real detrás.</p></div></section>
<section class="tight"><div class="wrap">
<div class="cards">
<div class="card"><div class="ico">✉️</div><h3>Soporte por email</h3><p>Escribe a <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Incluye tu número de pedido si has comprado una licencia. Horario: de lunes a viernes, de 8:00 a 16:00, hora del Reino Unido (GMT/BST).</p></div>
<div class="card"><div class="ico">📥</div><h3>Descargas</h3><p>Últimas versiones, sumas de comprobación y ayuda para instalar.</p><a href="/download/">Descargas →</a></div>
<div class="card"><div class="ico">📚</div><h3>Guías</h3><p>Ayuda paso a paso con archivos borrados, unidades formateadas y RAW, discos de Mac y tarjetas de memoria.</p><a href="/guides/">Guías →</a></div>
</div>
</div></section>
{faq_block(SUPPORT_FAQ, "Preguntas frecuentes")}
""")

# ================================================================ HDD PRODUCT  (English original: 2026-12-10)
HDD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
             "name": "Data Clinic Recovery for Hard Drives: cómo funciona",
             "description": "Cómo Data Clinic Recovery for Hard Drives comprueba primero el estado de la unidad, busca archivos borrados y perdidos, muestra la probabilidad de recuperar cada archivo, permite previsualizarlos gratis y guardarlos en otra unidad, y cómo el asistente Ask Rex puede hacerlo por ti.",
             "thumbnailUrl": SITE + "/img/recovery-for-hard-drives-video-poster.jpg", "contentUrl": SITE + "/img/recovery-for-hard-drives-how-it-works.mp4",
             "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M38S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
HDD_FAQ = [
    ("¿El escaneo es realmente gratis?", "Sí. Elegir la unidad, escanear, crear una imagen, previsualizar archivos, el informe del trabajo y la exportación a CSV son gratis. Solo necesitas una licencia en el último paso, para guardar los archivos recuperados."),
    ("¿Puede este software dañar mi unidad o empeorar las cosas?", "No. Abre la unidad en modo de solo lectura y nunca escribe en ella, ni la repara ni la formatea. La única precaución: si una unidad tiene una avería física, cualquier lectura —con cualquier software— hace trabajar al hardware que está fallando. Por eso comprueba el informe de salud de la propia unidad antes de cada escaneo, y se detiene y te avisa cuando ve síntomas de fallo."),
    ("¿Qué diferencia hay entre el escaneo rápido y el profundo?", "El escaneo rápido lee las tablas de archivos de la unidad: es rápido y conserva nombres y carpetas. El profundo hace lo mismo primero y luego lee todos los sectores y encuentra archivos por su contenido, incluso tras un formateo, así que siempre encuentra al menos lo que encuentra el rápido. Los archivos encontrados solo por su contenido vuelven con nombres numerados, como Rescued_0001.jpg, en una carpeta [Found by content]. En una unidad grande, el escaneo profundo tarda horas; puedes pararlo cuando quieras y quedarte con lo encontrado."),
    ("¿Cuándo conviene crear primero una imagen de la unidad?", "Siempre que una unidad muestre cualquier señal de problemas: errores de lectura, zonas lentas o una advertencia en su informe de salud. El software lee cada sector una sola vez y guarda una copia exacta en un archivo en otra unidad; después, los escaneos trabajan sobre la copia, así que la unidad no se lee una y otra vez. Crear la imagen es gratis. Una unidad cuyo informe de salud dice que está fallando no se copia: eso es trabajo para un laboratorio."),
    ("¿Funciona con SSD?", "Los escanea, con un límite que te decimos con sinceridad: la mayoría de los SSD borran por sí mismos los datos eliminados en cuestión de minutos (TRIM), y un formateo rápido en un SSD borra la unidad entera, así que los archivos borrados y formateados normalmente se pierden para siempre. El software revisa cada archivo borrado y marca los que la unidad ya ha borrado. Los archivos perdidos por una tabla de archivos dañada sí se pueden encontrar."),
    ("¿Lee discos de Mac?", "Sí: APFS, HFS+ y HFS, en Windows, incluidos archivos que el Mac había borrado cuando sobrevive una copia antigua de la tabla de archivos (APFS y HFS+). Los volúmenes cifrados con FileVault se identifican pero no se pueden leer; las Fusion Drive con APFS necesitan un laboratorio. El software en sí solo funciona en Windows."),
    ("¿Puede recuperar archivos de la unidad desde la que arranca Windows?", "No. Para protegerla, esa unidad nunca aparece en la lista. Para recuperar archivos de ella, saca la unidad y conéctala a otro PC con Windows, donde aparecerá como cualquier otra."),
    (f"¿Qué no hace la versión {H['version']}?", "No puede leer unidades cifradas con BitLocker, discos dinámicos de Windows (volúmenes distribuidos o seccionados), conjuntos RAID que haya que reconstruir a partir de sus discos, ni los sistemas de archivos ReFS, Linux y FAT16. Los archivos recuperados llevan la fecha del día en que los recuperas, no la original. El escaneo profundo no encuentra archivos RAW de Fujifilm, Olympus ni Panasonic. El programa necesita permisos de administrador cada vez que se inicia, y la clave de licencia se guarda por usuario de Windows."),
    ("¿Por qué un video recuperado puede no reproducirse?", "Los videos son grandes, así que las unidades a menudo los guardan en fragmentos. El escaneo profundo encuentra el inicio de un video, pero no siempre puede volver a unir las piezas dispersas, por lo que un video recuperado puede quedar incompleto. Es un límite de cómo las unidades guardan los datos, no algo que se arregle escaneando más."),
    ("¿Qué envía Ask Rex por internet?", "Ask Rex está desactivado hasta que lo activas. Cuando lo usas, lo que escribes y algunos datos básicos del trabajo (como el tamaño y el estado de la unidad y cuántos archivos se encontraron) pasan por el servidor de Data Clinic hasta Anthropic, el proveedor del modelo de IA Claude con el que funciona Rex. Tus archivos, su contenido y la lista de nombres de archivo nunca se envían; un nombre de archivo o carpeta solo se envía si lo escribes tú. Por favor, no escribas contraseñas ni datos personales."),
    ("¿Qué envía el software por internet?", "Recuentos de uso anónimos (desde la versión 1.1.2), salvo que los desactives en la configuración (en la UE/EEE están desactivados hasta que aceptas): qué pasos usaste, el tipo de unidad y el resultado de su estado, rangos aproximados de cuántos archivos se encontraron y recuperaron, y códigos de error. Nunca nombres de archivos o carpetas, contenido de archivos, modelos o números de serie de unidades, claves de licencia ni nada de lo que escribes. Aparte de eso, solo lo que tú decidas enviar —un informe de problema desde el menú Ayuda o una solicitud de contacto desde la pantalla de fallo—, más dos pequeñas comprobaciones automáticas al iniciarse con conexión: si hay una versión más reciente (nada sobre ti ni tus unidades) y, si has introducido una clave de licencia, la clave y la versión, para comprobar si se ha renovado o reembolsado. Y, si lo activas, Ask Rex como se describe arriba. Nunca envía el contenido de tus archivos. Consulta la <a href=\"/legal/privacy/\">política de privacidad</a>" + EN_NOTE + "."),
    ("¿Necesito conexión a internet?", "No. La clave de licencia se verifica en tu PC. Solo necesitas conexión para comprar y, con una licencia anual, el programa recoge tu clave renovada por sí solo la próxima vez que se inicie con conexión."),
    ("¿En qué idiomas está?", "En 13: inglés, español, alemán, francés, italiano, portugués (Brasil), neerlandés, polaco, turco, ruso, hindi, japonés y chino simplificado. El software sigue el idioma de pantalla de Windows, y puedes cambiarlo en el menú Ayuda. Los informes de trabajo están en inglés."),
    ("Mi unidad hace clics o no se detecta. ¿Me servirá?", "No: son averías físicas, y usar cualquier software en la unidad puede empeorarlas. Deja de usarla y llévala a un laboratorio profesional de recuperación de datos. " + LAB_NOTE),
]
PAGES["/hard-drive-recovery-software/"] = dict(src="2026-12-10", uk_twin=H["cot_uk"],
    title="Programa de recuperación de discos duros y SSD para Windows | Data Clinic",
    desc="Recupera archivos borrados, formateados y perdidos de discos duros, SSD y memorias USB en Windows. Escaneo y vista previa gratis, Ask Rex AI, comprobación del estado de la unidad y solo lectura. Licencias desde £39.99.",
    schema=[HDD_APP, HDD_VIDEO, faq_schema(HDD_FAQ)], crumbs=[("/", T["home"]), ("/hard-drive-recovery-software/", "Recovery for Hard Drives")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Software para Windows · discos duros, SSD y memorias USB</p>
<h1>Data Clinic Recovery for Hard Drives</h1>
<p class="lead">Recupera archivos borrados y perdidos de discos duros, SSD y memorias USB, con escaneo y vista previa gratis: nunca pagas solo por saber si tus archivos siguen ahí.</p>
<div class="ctas">{dl_hdd("Descarga gratis")}<a class="btn ghost" href="/pricing/">Ver precios</a></div>
<p class="fine">Windows 10/11, 64 bits · necesita permisos de administrador · versión {H['version']} · 13 idiomas, también español</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/hdd-02-results-screen.jpg" alt="Resultados del escaneo con vistas previas, filtros y carpetas" width="1400" height="724" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>Escaneo y vista previa gratis</span><span>Solo lectura</span><span>Estado de la unidad antes de cada escaneo</span><span>Ask Rex AI</span></div></div>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Qué hace</p><h2>Tres formas de recuperar archivos</h2>
<p class="intro">Recupera desde unidades y memorias USB externas, y desde unidades internas que no sean la que usa Windows para arrancar.</p></div>
<div class="cards">
<div class="card"><div class="ico">⚡</div><h3>Escaneo rápido</h3><p>Lee las tablas de archivos de la unidad (NTFS, exFAT, FAT32 y APFS, HFS+ y HFS de Mac) y recupera cualquier tipo de archivo que aún registren —documentos, correo, fotos, video, archivos de proyecto— con sus nombres y carpetas originales, incluidos los archivos vaciados de la papelera de reciclaje.</p></div>
<div class="card"><div class="ico">🔍</div><h3>Escaneo profundo</h3><p>Lee primero las tablas de archivos y después la unidad entera, reconociendo archivos por su contenido: para unidades formateadas y tablas de archivos dañadas. Siempre encuentra al menos lo que encuentra el escaneo rápido.</p></div>
<div class="card"><div class="ico">🧬</div><h3>Imagen de una unidad con problemas</h3><p>Copia una sola vez a un archivo de imagen una unidad que empieza a dar problemas, para que todos los escaneos trabajen sobre la copia. Los sectores ilegibles quedan registrados y las imágenes interrumpidas se reanudan. Crear la imagen es gratis.</p></div>
</div>
<p class="center muted small" style="margin-top:26px">El escaneo profundo reconoce JPEG, PNG, GIF, TIFF, BMP, WebP, Photoshop, HEIC, RAW de Canon, Nikon, Sony y Adobe DNG, MP4, MOV, AVI, MKV/WebM, WMV, MP3, WAV, FLAC, M4A, WMA, Ogg/Opus, PDF, Word, Excel, PowerPoint, OpenDocument, Outlook PST/OST y MSG, ZIP, RAR, 7-Zip e ISO, y puedes añadir firmas para tus propios tipos de archivo.</p>
</div></section>

<section class="rex"><div class="wrap split">
<div>
<p class="eyebrow">Ask Rex AI</p>
<h2>Cuéntale lo que has perdido, con tus palabras</h2>
<p>Se abre un panel de chat junto a las pantallas normales. Describe lo que quieres recuperar y Rex propone un plan: qué escaneo hacer y qué archivos elegir. Basta con parte de un nombre: <i>«proyecto Laurie»</i> encuentra <i>«Laurie's Project File.txt»</i>.</p>
<ul class="ticks">
<li><b>Nada empieza hasta que dices Sí</b> y, antes de aceptar, la lista de archivos muestra exactamente cuáles marcaría Rex.</li>
<li><b>Te guía hasta tus archivos guardados.</b> Rex te dice qué botón pulsar en cada pantalla y lo rodea en verde. Nunca pulsa nada por su cuenta.</li>
<li><b>La seguridad la pone el software.</b> Una unidad que falla no recibe ningún plan; de una unidad con señales de alerta se crea primero una imagen; nunca se escribe en la unidad.</li>
<li><b>Privado por diseño.</b> Desactivado hasta que lo activas. Los archivos, su contenido y la lista de nombres de archivo nunca se envían.</li>
</ul>
<p class="note">Gratis para planificar y escanear, con un límite diario; recuperar archivos necesita una licencia. Funciona con Claude, el modelo de IA de Anthropic, y no está disponible donde el servicio de Anthropic no se ofrece. Las sugerencias de una IA pueden equivocarse: por eso el software revisa cada plan y espera tu Sí.</p>
</div>
<div class="phone"><img src="/img/hdd-05-ask-rex-plan.jpg" alt="Rex propone un plan para una carpeta borrada" width="488" height="882" loading="lazy"></div>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Cómo funciona</p><h2>Cuatro pasos. Solo el último cuesta algo.</h2></div>
<div class="steps">
<div class="step"><h3>Elegir la unidad</h3><p>Instala el programa, conecta la unidad y elígela. Su informe de salud se comprueba de inmediato; si la unidad informa de un fallo, el proceso se detiene aquí.</p><span class="tag">Gratis</span></div>
<div class="step"><h3>Buscar archivos</h3><p>El software te recomienda una forma de buscar: normalmente un escaneo rápido, o crear primero una imagen si la unidad muestra señales de alerta. El escaneo profundo y la imagen están en las otras opciones.</p><span class="tag">Gratis</span></div>
<div class="step"><h3>Elegir archivos</h3><p>Explora con miniaturas, carpetas y filtros. Los archivos que no se pueden recuperar se ocultan por defecto.</p><span class="tag">Gratis</span></div>
<div class="step"><h3>Guardar archivos</h3><p>Elige otra unidad donde guardarlos. Aquí, y solo aquí, introduces tu clave de licencia.</p><span class="tag pay">Necesita licencia</span></div>
</div>
{how_video("recovery-for-hard-drives", "hdd-how-it-works", 9.2, "Míralo en 90 segundos")}
<div class="split" style="margin-top:56px">
<div class="shot"><img src="/img/hdd-01-drive-picker.jpg" alt="El selector solo muestra unidades que se pueden leer de forma segura" width="925" height="511" loading="lazy"></div>
<div><h3>No puede tocar la unidad equivocada</h3><p class="muted">El selector solo muestra unidades que se pueden leer de forma segura. La unidad desde la que arranca Windows nunca aparece, así que nunca se puede escanear ni modificar, y los archivos recuperados solo se pueden guardar en otra unidad. Es una regla del programa, no solo un consejo.</p>
<h3>Extras gratis</h3><p class="muted">Detalles de cada archivo y una vista hexadecimal de solo lectura, un informe del trabajo imprimible (PDF) con los datos de salud de la unidad y la lista de archivos, exportación a CSV, la tabla SMART completa y resultados de escaneo guardados que puedes volver a abrir más tarde sin escanear de nuevo.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="center"><p class="eyebrow blue">Precios</p><h2>Las mismas funciones. Tú eliges cuánto tiempo las necesitas.</h2>
<p class="intro">Cada licencia incluye todo lo anterior y también desbloquea <a href="/photo-video-repair/">Photo &amp; Video Repair</a>. Tu clave de licencia llega por email justo después del pago.</p></div>
{price_cards('hdd_page')}
{CUR_NOTE}
<p class="center muted small" style="margin-top:14px">Pago seguro con Stripe. Las licencias se venden a través de Onelink (o «Link»), el servicio de comerciante registrado de Stripe, que gestiona el pago, los impuestos y los recibos. <a href="/pricing/">Detalles de precios y reembolsos →</a></p>
</div></section>

<section class="alt"><div class="wrap">
<div class="center"><p class="eyebrow blue">Sinceros con los límites</p><h2>Lo que ningún software puede hacer</h2></div>
<div class="limits">
<div class="limit"><h3>Lo sobrescrito ya no existe</h3><p>Cuando una unidad ha reutilizado el espacio que ocupaba un archivo borrado, ningún software puede recuperarlo. Este software te lo dice, archivo por archivo, en lugar de venderte falsas esperanzas.</p></div>
<div class="limit"><h3>Los SSD borran los archivos eliminados</h3><p>En un SSD, la propia unidad suele borrar los archivos eliminados en cuestión de minutos (TRIM), y un formateo rápido borra la unidad entera. El software marca esos archivos como borrados por la unidad.</p></div>
<div class="limit"><h3>El cifrado necesita sus claves</h3><p>Los archivos con cifrado EFS de Windows se recuperan ilegibles sin la clave de la cuenta original. Las unidades con BitLocker no se pueden leer. Los volúmenes de Mac cifrados con FileVault se identifican pero no se pueden leer.</p></div>
<div class="limit"><h3>Una unidad que falla necesita un laboratorio</h3><p>Clics, que no se detecte, o un informe de salud que dice que está fallando: eso es trabajo para un laboratorio profesional, no para un software. El software lo dice y se detiene. <a href="/guides/is-my-hard-drive-failing/">Señales de que una unidad está fallando →</a></p></div>
</div>
</div></section>

<section><div class="wrap center">
<p class="eyebrow blue">Novedades</p><h2>Versión {H['version']} · {_rel(H['released'])}</h2>
<p class="intro">{WHATSNEW}</p>
<p><a href="/download/">Página de descargas, sumas de comprobación y ayuda para instalar →</a></p>
</div></section>
{faq_block(HDD_FAQ, "Preguntas")}
{band("Mira qué se puede recuperar, antes de pagar", f"Descarga gratis para Windows 10 y 11. Versión {H['version']}.", dl_hdd("Descarga gratis"))}
""")

# ================================================================ CARD PRODUCT  (English original: 2026-12-10)
CARD_VIDEO = {"@context": "https://schema.org", "@type": "VideoObject", "inLanguage": "en",
              "name": "Data Clinic Memory Card Recovery: cómo funciona",
              "description": "Cómo la herramienta gratuita Data Clinic Memory Card Recovery escanea una tarjeta SD o microSD, muestra las fotos borradas con miniaturas, las previsualiza, las guarda en una carpeta de tu PC y te avisa si la tarjeta tiene una avería física.",
              "thumbnailUrl": SITE + "/img/memory-card-recovery-video-poster.jpg", "contentUrl": SITE + "/img/memory-card-recovery-how-it-works.mp4",
              "uploadDate": "2026-12-03T23:30:00+00:00", "duration": "PT1M6S", "publisher": {"@type": "Organization", "name": "Data Clinic Ltd"}}
CARD_FAQ = [
    ("¿De verdad es gratis?", "Sí: sin periodo de prueba, sin ventas adicionales dentro de la aplicación y sin registro."),
    ("¿Con qué tarjetas funciona?", "Con tarjetas de memoria SD y microSD formateadas en FAT32 o exFAT, que es como vienen formateadas prácticamente todas las tarjetas de cámaras, drones y teléfonos. Conecta la tarjeta con un lector de tarjetas."),
    ("¿Funciona con una memoria USB, un disco duro o un SSD?", "No: está hecho solo para tarjetas de memoria y ni siquiera muestra las unidades de tu PC. Para memorias USB, discos duros y SSD, usa <a href=\"/hard-drive-recovery-software/\">Recovery for Hard Drives</a> (allí también se puede escanear una tarjeta en un lector de tarjetas USB)."),
    ("¿Qué tipos de archivo puede recuperar?", "El escaneo rápido recupera cualquier tipo de archivo borrado que la tabla de archivos de la tarjeta aún registre, con su nombre y carpeta originales. El escaneo profundo —para tarjetas formateadas y tablas de archivos dañadas— reconoce 17 formatos: JPEG, PNG, GIF, TIFF, HEIC, CR2, CR3, NEF, ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF y Word (.docx). Los resultados del escaneo profundo vuelven sin sus nombres originales."),
    ("Algunas de mis fotos aparecen como dañadas. ¿Por qué?", "Cada foto que encuentra el escaneo profundo se revisa de principio a fin. Las fotos dañadas se marcan como dañadas y se muestran tal como se guardarán realmente, nunca como una miniatura limpia. Si muchas fotos de una tarjeta están dañadas, puede que la propia tarjeta esté fallando, y la aplicación te dice que dejes de usarla."),
    ("¿Hay versión para Mac?", "Todavía no: funciona en Windows 10 y 11 (64 bits)."),
    ("¿Por qué Windows muestra un aviso al ejecutarlo?", "Es Microsoft SmartScreen, que es prudente con el software recién publicado, sea de quien sea. El instalador está firmado digitalmente por Data Clinic Ltd: haz clic en «Más información», comprueba que el editor es Data Clinic Ltd y luego en «Ejecutar de todas formas»."),
    ("Mi tarjeta muestra 0 MB o no se reconoce.", "Eso suele ser una avería física, que ningún software puede arreglar, y probar más herramientas puede empeorarla. Deja de usar la tarjeta. " + LAB_NOTE),
]
PAGES["/memory-card-recovery-software/"] = dict(src="2026-12-10", uk_twin=CARD["cot_uk"],
    title="Programa gratis para recuperar tarjetas de memoria y SD en Windows | Data Clinic",
    desc="Software gratuito para recuperar fotos y videos borrados y formateados de tarjetas SD y microSD. Solo lectura, sin registro, revisa cada foto en busca de daños. Windows 10/11.",
    schema=[CARD_APP, CARD_VIDEO, faq_schema(CARD_FAQ)], crumbs=[("/", T["home"]), ("/memory-card-recovery-software/", "Recovery for Memory Cards")],
    body=f"""
<section class="hero"><div class="wrap grid">
<div>
<p class="eyebrow">Software gratis para Windows · tarjetas SD y microSD</p>
<h1>Data Clinic Recovery for Memory Cards</h1>
<p class="lead">¿Has perdido fotos o videos de una tarjeta de memoria? Una herramienta gratuita de los ingenieros de Data Clinic para tarjetas SD y microSD de cámaras, drones y teléfonos. Sin registro y sin trampas.</p>
<div class="ctas">{dl_card(f"Descarga gratis — {CARD['size']}")}<a class="btn ghost" href="/guides/recover-deleted-photos-sd-card/">Cómo usarla</a></div>
<p class="fine">Windows 10/11, 64 bits · versión {CARD['version']} · firmado por Data Clinic Ltd</p>
{NOT_WINDOWS}
</div>
<div class="shot"><img src="/img/mc-device-picker.jpg" alt="Elige la tarjeta de memoria que quieres escanear: la herramienta solo muestra tarjetas extraíbles y nunca las modifica" width="980" height="380" fetchpriority="high"></div>
</div></section>
<div class="trust"><div class="wrap"><span>100 % gratis</span><span>Sin registro</span><span>Solo lectura</span><span>Cada foto revisada en busca de daños</span></div></div>

<section><div class="wrap">
<div class="center"><h2>Tres pasos sencillos</h2></div>
<div class="steps three">
<div class="step"><h3>Conecta la tarjeta</h3><p>Usa un lector de tarjetas en tu PC con Windows. Solo aparecen las tarjetas extraíbles: las unidades de tu PC nunca se tocan.</p></div>
<div class="step"><h3>Escanea</h3><p>El <b>escaneo rápido</b> encuentra archivos borrados recientemente con sus nombres; el <b>escaneo profundo</b> encuentra fotos y videos en una tarjeta formateada o con la tabla de archivos dañada.</p></div>
<div class="step"><h3>Guarda</h3><p>Previsualiza lo encontrado y guárdalo en otra unidad, nunca de vuelta en la tarjeta.</p></div>
</div>
{how_video("memory-card-recovery", "card-how-it-works", 6.1, "Míralo en un minuto")}
</div></section>

<section class="alt"><div class="wrap split">
<div>
<h2>Sincera con lo que encuentra</h2>
<ul class="ticks">
<li><b>Cada foto revisada de principio a fin.</b> Las fotos dañadas se marcan como dañadas y se muestran tal como se guardarán realmente, nunca como una miniatura limpia.</li>
<li><b>Te avisa si la tarjeta está fallando.</b> Si muchas fotos de una tarjeta están dañadas, la aplicación te dice que puede que la propia tarjeta esté fallando y que dejes de usarla.</li>
<li><b>Solo lectura.</b> Nunca escribe en la tarjeta que escanea, ni la repara ni la formatea.</li>
</ul>
<h3>El escaneo profundo reconoce 17 formatos</h3>
<p class="muted">Fotos: JPEG, PNG, GIF, TIFF, HEIC · RAW: Canon CR2 y CR3, Nikon NEF, Sony ARW, Adobe DNG · Video: MP4, MOV, AVI · Audio: MP3, WAV · Documentos: PDF, Word (.docx).</p>
</div>
<div>
<div class="limits one">
<div class="limit"><h3>Las fotos sobrescritas ya no existen</h3><p>Deja de usar la tarjeta de inmediato: cada foto nueva puede sobrescribir una de las que intentas recuperar.</p></div>
<div class="limit"><h3>El escaneo profundo no recupera nombres</h3><p>Los archivos encontrados con el escaneo profundo vuelven sin sus nombres ni carpetas originales, y los videos fragmentados pueden quedar incompletos.</p></div>
<div class="limit"><h3>Una avería física necesita un laboratorio</h3><p>Una tarjeta que muestra 0 MB, no se reconoce o da errores constantes tiene una avería de hardware: ningún software puede arreglarla.</p></div>
</div>
</div>
</div></section>

<section><div class="wrap center">
<h2>¿Archivos en un disco duro, un SSD o una memoria USB?</h2>
<p class="intro">Las memorias USB guardan muchos tipos de archivo que la herramienta para tarjetas no busca: hojas de cálculo, presentaciones, archivos comprimidos. Usa <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a>: escanear y previsualizar es gratis.</p>
<p class="intro">¿El video de la tarjeta no se reproduce después de que la cámara, la cámara de coche o el dron se quedara sin batería? <a href="/guides/repair-corrupted-mp4-video/">Cómo reparar un video MP4 o MOV dañado →</a></p>
<p class="intro">¿Las fotos recuperadas se ven medio grises o no se abren? <a href="/guides/jpeg-photo-wont-open/">Cómo reparar una foto JPEG →</a></p>
<p class="muted small">Novedades de la {CARD['version']} ({_rel(CARD['released'])}): solo tarjetas de memoria (las memorias USB las cubre Recovery for Hard Drives); el escaneo profundo revisa cada foto de principio a fin y marca con sinceridad las dañadas; nueva pantalla de resultados con filtros y consejos.</p>
</div></section>
{faq_block(CARD_FAQ, "Preguntas")}
{band("Recupera tus fotos, gratis", "Windows 10 y 11, 64 bits. Sin registro.", dl_card("Descarga gratis"))}
""")

# Core set complete 14-12-2026 (5 guides below). Next: /drive-health-check/, /photo-video-repair/, then more guides, /about/.

# ================================================================ LICENCE page (after payment)
# Swapped into the English /licence/ body (pages.LICENCE_BODY); build.py fails if an English string disappears.
LICENCE_TITLE = "Gracias por tu pedido — Data Clinic Recovery for Hard Drives"
LICENCE_DESC = "Tu clave de licencia de Data Clinic Recovery for Hard Drives."
LICENCE_REPL = [
    ("<h1>Thank you for your order</h1>", "<h1>Gracias por tu pedido</h1>"),
    ('<p class="intro">Your key is on its way…</p>', '<p class="intro">Tu clave está en camino…</p>'),
    ('<p class="intro">Your licence key:</p>', '<p class="intro">Tu clave de licencia:</p>'),
    ('id="ty-copy">Copy licence key</button>', 'id="ty-copy">Copiar la clave de licencia</button>'),
    ('<p id="ty-how">Open Data Clinic Recovery for Hard Drives, choose <b>Help → Licence…</b> (or enter it on the <b>Save files</b> step), paste the key and press <b>Apply key</b>. We\'ve also emailed it to you.</p>',
     '<p id="ty-how">Abre Data Clinic Recovery for Hard Drives, ve a la ventana de licencia (en el menú <b>Ayuda</b>, o en el paso de <b>guardar archivos</b>), pega la clave y aplícala. También te la hemos enviado por email.</p>'),
    ('<p class="intro">Your key is in your email.</p>', '<p class="intro">Tu clave está en tu email.</p>'),
    ("Your key will arrive by email within a few minutes. If it hasn't come in 30 minutes, contact",
     "Tu clave te llegará por email en unos minutos. Si no ha llegado en 30 minutos, escribe a"),
    ('Download Data Clinic Recovery for Hard Drives</a>', 'Descargar Data Clinic Recovery for Hard Drives</a>'),
    ("Bought a licence for Mac? Mac keys start DCHM- and work in the Mac programs only; your licence email has the Mac download link.",
     "¿Has comprado una licencia para Mac? Las claves de Mac empiezan por DCHM- y solo funcionan en los programas para Mac; el email de tu licencia incluye el enlace de descarga para Mac."),
    ("TYPES={personal_28d:'Personal licence (28 days)',personal_1y:'Personal licence (1 year)',business_1y:'Business licence (1 year)'}",
     "TYPES={personal_28d:'Licencia personal (28 días)',personal_1y:'Licencia personal (1 año)',business_1y:'Licencia de empresa (1 año)'}"),
    ("var mo=['January','February','March','April','May','June','July','August','September','October','November','December'];return (+m[3])+' '+mo[+m[2]-1]+' '+m[1]",
     "var mo=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];return (+m[3])+' de '+mo[+m[2]-1]+' de '+m[1]"),
    ("TYPES[t].replace('licence','licence for Mac'):'Licence for Mac'", "TYPES[t].replace('Licencia','Licencia para Mac'):'Licencia para Mac'"),
    ("'Open the Data Clinic program on your Mac and paste the key where it asks for your licence key. Mac keys work in the Mac programs only. We’ve also emailed it to you, with the Mac download link.'",
     "'Abre el programa de Data Clinic en tu Mac y pega la clave donde te pida la clave de licencia. Las claves de Mac solo funcionan en los programas para Mac. También te la hemos enviado por email, con el enlace de descarga para Mac.'"),
    ("'Renews automatically on '+fmt(j.renews)):'Renews automatically each year.'", "'Se renueva automáticamente el '+fmt(j.renews)):'Se renueva automáticamente cada año.'"),
    ("'Valid until '+fmt(j.expires)+' (does not renew)'", "'Válida hasta el '+fmt(j.expires)+' (no se renueva)'"),
    ("b.textContent='Copied ✓'", "b.textContent='Copiada ✓'"),
]

# ================================================================ GUIDES
# Translated from the English guides as they stood on 2026-12-14 ("src"). Same slugs as guides.py.
G_LAB = (f'El laboratorio propio de Data Clinic está en el Reino Unido (<a href="{CO_UK}/">dataclinic.co.uk</a>); '
         'en otros países, elige un laboratorio profesional de recuperación de datos cercano.')

G_STOP = ('<div class="callout warn"><b>Para si la unidad tiene una avería física.</b> Si hace clics, chirría o pita, si Windows '
          'no la detecta o la muestra con 0 MB, o si se desconecta una y otra vez, tiene un fallo de hardware. Usar cualquier '
          'software con ella puede empeorar las cosas: <a href="/guides/is-my-hard-drive-failing/">lee esto primero</a>.</div>')

G_STEPS = """<ol class="numbered">
<li><b>Descarga e instala</b> <a href="/hard-drive-recovery-software/">Data Clinic Recovery for Hard Drives</a> en una unidad <i>distinta</i> de la que quieres recuperar.</li>
<li><b>Elige la unidad.</b> Conéctala y selecciónala en la lista. El programa lee al momento el informe de salud de la unidad; si la unidad informa de un fallo, se detiene ahí.</li>
<li><b>Busca los archivos.</b> {scan}</li>
<li><b>Elige los archivos.</b> Revisa los resultados con vistas previas, carpetas y filtros, y marca lo que quieras. Cada archivo indica si de verdad se puede recuperar. Escanear y previsualizar es gratis.</li>
<li><b>Guarda los archivos</b> en otra unidad. Es el único paso que necesita licencia.</li>
</ol>"""

GUIDES = [
# ------------------------------------------------------------------ papelera de reciclaje
dict(slug="recover-deleted-files-recycle-bin", product="hdd", src="2026-12-14", published="2026-12-14",
 title="Cómo recuperar archivos borrados de la papelera de reciclaje (o con Mayús+Supr)",
 h1="Recupera archivos borrados de la papelera de reciclaje o con Mayús+Supr",
 desc="¿Vaciaste la papelera de reciclaje o usaste Mayús+Supr? Qué revisar primero, por qué dejar de usar la unidad y cómo recuperar archivos borrados en Windows, con los límites reales.",
 answer="Vaciar la papelera de reciclaje o pulsar Mayús+Supr no borra el archivo de inmediato en un disco duro: Windows marca ese espacio como libre, y el archivo sigue ahí hasta que algo nuevo se escribe encima. Deja de usar la unidad, revisa las copias que se indican abajo y luego escanea la unidad con un programa de recuperación desde otro ordenador u otra unidad. En un SSD la respuesta sincera es distinta: mira los límites.",
 body=f"""
<h2>Primero: revisa los sitios donde Windows guarda copias</h2>
<ul>
<li><b>La propia papelera de reciclaje</b>, si no la has vaciado: haz clic derecho en el archivo y elige <i>Restaurar</i>.</li>
<li><b>OneDrive, Google Drive o Dropbox</b>: cada uno tiene su propia papelera o vista de archivos eliminados en su web, y normalmente los guarda 30 días o más.</li>
<li><b>Historial de archivos o un disco de copia de seguridad</b>: haz clic derecho en la carpeta donde estaba el archivo y elige <i>Propiedades → Versiones anteriores</i>.</li>
</ul>

<h2>Después, deja de escribir en la unidad</h2>
<p>Cada archivo que guardas, descargas o instalas puede ir a parar al espacio que todavía ocupa el archivo borrado. No instales el programa de recuperación en esa unidad, y no guardes ahí los archivos recuperados.</p>
<div class="callout"><b>¿El archivo estaba en la unidad C:?</b> Recovery for Hard Drives nunca escanea la unidad desde la que funciona Windows: leer y escribir en ella constantemente pondría tus archivos en riesgo. Apaga el ordenador, saca la unidad y conéctala a otro PC con Windows mediante un adaptador USB, donde se puede escanear con seguridad. Si eso no es práctico, pide ayuda a alguien que sepa hacerlo o a un profesional.</div>

<h2>Recupera los archivos con Recovery for Hard Drives</h2>
{G_STEPS.format(scan="Haz un <b>escaneo rápido</b>. Lee las tablas de archivos de la unidad y muestra los archivos borrados con sus nombres y carpetas originales, incluidos los vaciados de la papelera de reciclaje en unidades NTFS, exFAT y FAT32. Si lo que necesitas no aparece, prueba un <b>escaneo profundo</b> (en las otras opciones), que también encuentra archivos por su contenido.")}
<p>¿No sabes dónde buscar? Activa <b>Ask Rex AI</b> y escribe lo que has perdido: <i>«la carpeta Cuentas 2025 que borré ayer»</i>. Rex propone un plan, y nada empieza hasta que dices Sí.</p>
<p>¿Ya probaste otro programa, como Recuva, y no encontró nada? <a href="/guides/recuva-not-finding-files/">Por qué un escaneo sale vacío y cuándo puede ayudar una segunda herramienta →</a></p>

<h2>Límites, con sinceridad</h2>
<ul>
<li><b>Los archivos sobrescritos ya no existen.</b> Si se han escrito datos nuevos encima de un archivo borrado, ningún software puede recuperarlo. El programa marca esos archivos en lugar de fingir.</li>
<li><b>Los SSD suelen borrar los archivos eliminados en cuestión de minutos.</b> La mayoría de los portátiles actuales usan SSD, que borran por sí mismos los datos eliminados (TRIM). El programa lo comprueba y marca esos archivos como «borrados por la unidad». <a href="/guides/ssd-deleted-files-trim/">Por qué los SSD son distintos →</a></li>
<li><b>Los archivos recuperados llevan la fecha de hoy</b>, no su fecha original.</li>
</ul>
""",
 faq=[("¿Mayús+Supr borra un archivo para siempre?", "Se salta la papelera de reciclaje, pero en un disco duro los datos siguen donde estaban hasta que se sobrescriben, así que a menudo se pueden recuperar. En un SSD, normalmente la propia unidad los borra en cuestión de minutos."),
      ("¿Cuánto tiempo tengo para recuperar un archivo borrado?", "En un disco duro, hasta que algo lo sobrescriba: pueden ser minutos en una unidad de sistema con mucha actividad, o meses en un disco externo que no usas. Deja de usar la unidad en cuanto te des cuenta."),
      ("¿Puedo recuperar archivos borrados sin software?", "Solo desde una copia: la papelera de reciclaje, la carpeta de eliminados de un servicio en la nube, el Historial de archivos u otra copia de seguridad. Si todo eso está vacío, necesitas un programa de recuperación."),
      ("¿El escaneo es gratis?", "Sí. Escanear y previsualizar es gratis; solo necesitas una licencia para guardar los archivos recuperados.")]),
# ------------------------------------------------------------------ RAW
dict(slug="drive-shows-raw", product="hdd", src="2026-12-14", published="2026-12-14",
 title="¿Tu unidad aparece como RAW? Cómo recuperar tus archivos sin formatear",
 h1="¿Unidad en RAW? Recupera tus archivos sin formatearla",
 desc="La Administración de discos dice que tu unidad es RAW y Windows quiere formatearla. Por qué pasa, qué no hacer y cómo copiar tus archivos a otro sitio con seguridad.",
 answer="Una unidad aparece como RAW cuando Windows no reconoce su sistema de archivos, normalmente porque el sistema de archivos está dañado, porque se desconectó mientras se escribía en ella o porque tiene un formato que Windows no lee (como un disco de Mac). Lo normal es que los archivos sigan ahí. No la formatees ni ejecutes CHKDSK: escanéala con un programa de recuperación y copia los archivos a otra unidad.",
 body=f"""
<h2>Por qué una unidad pasa a RAW</h2>
<ul>
<li><b>Sistema de archivos dañado</b>: a menudo después de desconectar la unidad sin «Quitar hardware de forma segura», o tras un corte de luz.</li>
<li><b>Un disco formateado en un Mac</b> (APFS o HFS+) conectado a Windows. Windows lo muestra como RAW o ilegible, pero la unidad está bien. <a href="/guides/read-mac-drive-on-windows/">Leer un disco de Mac en Windows →</a></li>
<li><b>Una unidad que está fallando</b> y no consigue leer su propia tabla de archivos. Si va lenta, hace clics o se desconecta, esa es la causa.</li>
</ul>
{G_STOP}

<h2>Qué no hacer</h2>
<ul>
<li><b>No pulses «Formatear disco»</b> cuando Windows te lo ofrezca.</li>
<li><b>No ejecutes CHKDSK.</b> Windows puede sugerirlo, y a veces «arregla» un sistema de archivos dañado descartando las partes que no entiende, incluidos tus archivos.</li>
<li><b>No inicialices ni vuelvas a particionar</b> la unidad en la Administración de discos.</li>
</ul>

<h2>Recupera los archivos</h2>
{G_STEPS.format(scan="Empieza por el escaneo recomendado. Un <b>escaneo rápido</b> puede leer tablas de archivos que Windows da por perdidas, también APFS, HFS+ y HFS de Mac, y muestra los archivos con sus nombres y carpetas. Si la tabla de archivos está demasiado dañada, un <b>escaneo profundo</b> lee la unidad entera y encuentra los archivos por su contenido.")}
<p>Cuando tus archivos estén copiados a salvo, puedes formatear la unidad y volver a usarla, si su informe de salud es bueno.</p>

<h2>Límites, con sinceridad</h2>
<ul><li>Si la unidad está en RAW porque está fallando, el software no es la herramienta adecuada: la unidad necesita un laboratorio. {G_LAB}</li>
<li>Las unidades cifradas con BitLocker también pueden aparecer como RAW; Recovery for Hard Drives no puede leer BitLocker.</li></ul>
""",
 faq=[("¿Puedo arreglar una unidad RAW sin perder datos?", "Primero copia los archivos con un programa de recuperación y después formatea la unidad. Intentar «arreglarla» tal como está pone en riesgo los archivos."),
      ("¿CHKDSK arregla una unidad RAW?", "Normalmente responde que no puede ejecutarse en unidades RAW. Cuando sí se ejecuta en una unidad dañada, puede eliminar lo que no logra entender, así que no lo uses hasta que tus archivos estén a salvo."),
      ("Mi disco externo aparece como RAW en Windows pero funciona en un Mac.", "Entonces está formateado para Mac. Windows no puede leer APFS ni HFS+, pero Recovery for Hard Drives sí, y puede copiar los archivos a una unidad de Windows.")]),
# ------------------------------------------------------------------ disco externo
dict(slug="recover-deleted-files-external-hard-drive", product="hdd", src="2026-12-14", published="2026-12-14",
 title="¿Borraste archivos de un disco duro externo? Cómo recuperarlos",
 h1="Recupera archivos borrados de un disco duro externo",
 desc="¿Borraste archivos de un disco duro externo o una unidad USB? Dónde pueden seguir, por qué dejar de usar la unidad y cómo recuperarlos en Windows.",
 answer="Los archivos borrados de un disco duro externo suelen seguir en él hasta que se sobrescriben, y los discos externos a menudo se pueden recuperar porque se usan menos que la unidad principal. Deja de copiar nada en él, revisa su papelera de reciclaje y luego escanéalo con un programa de recuperación.",
 body=f"""
<h2>Revisa primero la papelera de reciclaje (depende de la unidad)</h2>
<p>Windows trata los <b>discos duros</b> externos como los internos: los archivos que se borran normalmente van a la papelera de reciclaje, así que mira ahí primero. Los archivos borrados de una <b>memoria USB</b> se saltan la papelera y se eliminan al instante. En ambos casos, Mayús+Supr se salta la papelera.</p>

<h2>Deja de usar la unidad</h2>
<p>No guardes, copies ni descargues nada en ella. Déjala desconectada hasta que vayas a escanearla, y guarda los archivos recuperados en otra unidad.</p>
{G_STOP}

<h2>Recupera los archivos</h2>
{G_STEPS.format(scan="Haz un <b>escaneo rápido</b>: muestra los archivos borrados que la tabla de archivos de la unidad todavía registra, con sus nombres y carpetas. Si falta algo, un <b>escaneo profundo</b> busca además por contenido en toda la unidad. Si la unidad muestra alguna señal de alerta, el programa te propone <b>crear primero una imagen</b>, es decir, copiarla una sola vez a un archivo, para no leer una y otra vez una unidad débil.")}

<h2>Los SSD externos son distintos</h2>
<p>Los SSD portátiles suelen borrar por sí mismos los archivos eliminados en cuestión de minutos (TRIM). El programa comprueba cada archivo borrado y marca los que la unidad ya ha borrado. <a href="/guides/ssd-deleted-files-trim/">Más sobre los SSD →</a></p>

<h2>Límites, con sinceridad</h2>
<ul><li>Nadie puede recuperar archivos sobrescritos.</li>
<li>Una unidad que hace clics, no se detecta o se desconecta necesita un laboratorio. {G_LAB}</li></ul>
""",
 faq=[("¿Los archivos borrados de un disco externo van a la papelera de reciclaje?", "Desde un disco duro externo, normalmente sí. Desde una memoria USB, no: se eliminan al instante."),
      ("¿Puedo recuperar archivos de un disco externo que se ha caído?", "Si ahora hace clics, no se detecta o hace ruidos extraños, no uses ningún software: un disco que se ha caído suele tener los cabezales dañados. Eso es trabajo para un laboratorio."),
      ("¿Funciona con Seagate, WD, Toshiba y otras marcas?", "Sí: para archivos borrados la marca no importa. Lo que importa es que la unidad siga funcionando.")]),
# ------------------------------------------------------------------ disco de Mac en Windows
dict(slug="read-mac-drive-on-windows", product="hdd", src="2026-12-14", published="2026-12-14",
 title="Cómo leer un disco de Mac en Windows 10/11 (APFS y HFS+)",
 h1="Lee un disco de Mac en Windows y copia tus archivos",
 desc="¿Windows dice que hay que formatear tu disco de Mac? No lo hagas. Lee discos APFS y HFS+ (Mac OS Plus) en Windows 10/11 y copia tus archivos. Escaneo y vista previa gratis.",
 answer="Windows no puede leer unidades formateadas en un Mac (APFS, HFS+ o HFS), así que las muestra como ilegibles o te pide formatearlas: no lo hagas. La unidad está bien. Recovery for Hard Drives lee discos de Mac en Windows y copia los archivos a una unidad de Windows, incluidos archivos que el Mac había borrado cuando se conserva una copia antigua de la tabla de archivos.",
 body=f"""
<h2>Por qué Windows no puede abrirlo</h2>
<p>Los Mac usan sus propios sistemas de archivos: <b>APFS</b> en los Mac recientes y <b>HFS+</b> («Mac OS Plus», o «Mac OS Extended») en los más antiguos y en muchos discos de Time Machine. Windows no es compatible con ninguno de los dos, así que muestra la unidad como RAW o dice que hay que formatearla. <b>Pulsa Cancelar.</b></p>

<h2>Copia los archivos en Windows</h2>
{G_STEPS.format(scan="Haz un <b>escaneo rápido</b>. Lee directamente APFS, HFS+ y HFS y muestra todos los archivos que siguen en la unidad, con sus nombres y carpetas. Los archivos de Mac borrados vuelven con su nombre cuando se conserva una copia antigua de la tabla de archivos (APFS y HFS+).")}
<p>Los archivos recuperados se guardan en una unidad de Windows (NTFS o exFAT), listos para usar al momento.</p>

<h2>Límites</h2>
<ul>
<li>Los volúmenes <b>cifrados con FileVault</b> se identifican pero no se pueden leer.</li>
<li>Puede que algunos archivos que Apple guarda comprimidos no se recuperen; los <b>Fusion Drive</b> con APFS necesitan un laboratorio.</li>
<li>El programa solo funciona en Windows: todavía no hay una edición para Mac.</li>
</ul>
<p>Si en el futuro solo necesitas pasar archivos entre un Mac y un PC, formatea una unidad en <b>exFAT</b>: los dos sistemas pueden leerla y escribir en ella.</p>
""",
 faq=[("¿Windows puede leer un disco duro de Mac?", "No sin software adicional. Windows no es compatible con APFS ni con HFS+."),
      ("¿Puedo recuperar archivos borrados de un disco de Mac en Windows?", "A menudo, sí: los archivos de Mac borrados vuelven con su nombre cuando se conserva una copia antigua de la tabla de archivos (APFS y HFS+). Si el disco de Mac es un SSD interno, normalmente la propia unidad borra los archivos eliminados."),
      ("¿Cambiará algo en el disco de Mac?", "No. Lo lee en modo de solo lectura estricto y guarda los archivos en otra unidad.")]),
# ------------------------------------------------------------------ fotos de tarjeta SD
dict(slug="recover-deleted-photos-sd-card", product="card", src="2026-12-14", published="2026-12-14",
 title="Cómo recuperar fotos borradas de una tarjeta SD (herramienta gratis)",
 h1="Recupera fotos borradas o formateadas de una tarjeta SD",
 desc="¿Borraste fotos o formateaste una tarjeta SD o microSD? Deja de usar la tarjeta y recupera fotos y videos gratis en Windows. Qué funciona y qué no.",
 answer="Saca la tarjeta de la cámara o del teléfono enseguida: cada foto nueva puede sobrescribir una de las que intentas recuperar. Después conéctala a un PC con Windows con un lector de tarjetas y escanéala con el programa gratuito Data Clinic Recovery for Memory Cards: un escaneo rápido para fotos borradas y un escaneo profundo para una tarjeta formateada.",
 body=f"""
<h2>Haz esto primero</h2>
<ul>
<li><b>Deja de usar la tarjeta.</b> No hagas más fotos y no la formatees en la cámara.</li>
<li><b>Usa un lector de tarjetas</b> en un PC con Windows 10 u 11. Un teléfono o una cámara conectados por cable a menudo no se pueden escanear directamente.</li>
</ul>

<h2>Recupera las fotos, gratis</h2>
<ol class="numbered">
<li><b>Descarga</b> el programa gratuito <a href="/memory-card-recovery-software/">Data Clinic Recovery for Memory Cards</a> e instálalo en tu PC (no en la tarjeta).</li>
<li><b>Conecta la tarjeta.</b> Solo aparecen tarjetas extraíbles: las unidades de tu PC nunca se tocan.</li>
<li><b>Escaneo rápido</b> para archivos borrados hace poco. Encuentra cualquier tipo de archivo que la tabla de archivos de la tarjeta todavía registre, con sus nombres y carpetas originales.</li>
<li><b>Escaneo profundo</b> si la tarjeta se formateó o el escaneo rápido se queda corto. Reconoce 17 formatos: JPEG, PNG, GIF, TIFF, HEIC, Canon CR2/CR3, Nikon NEF, Sony ARW, DNG, MP4, MOV, AVI, MP3, WAV, PDF y Word.</li>
<li><b>Guarda</b> las fotos en tu PC, nunca de vuelta en la tarjeta.</li>
</ol>
<p>Cada foto que encuentra el escaneo profundo se comprueba de principio a fin. Las fotos dañadas se marcan como dañadas y se muestran tal como se van a guardar, para que sepas lo que vas a obtener.</p>

<h2>Límites, con sinceridad</h2>
<ul>
<li>Las fotos que se han sobrescrito no se pueden recuperar.</li>
<li>Los resultados del escaneo profundo vuelven sin sus nombres de archivo originales.</li>
<li>Los videos guardados en fragmentos pueden volver incompletos. Un video recuperado que no se reproduce quizá se pueda reparar: <a href="/guides/repair-corrupted-mp4-video/">reparar un MP4 o MOV dañado →</a></li>
<li>Una foto recuperada que se abre medio gris, o que no se abre, quizá también se pueda reparar: <a href="/guides/jpeg-photo-wont-open/">reparar un JPEG que no se abre →</a></li>
<li>Una tarjeta que muestra <b>0 MB</b>, no se reconoce o da errores constantes tiene una avería física: ningún software puede arreglar eso. Si muchas fotos recuperadas salen dañadas, puede que la propia tarjeta esté fallando; deja de usarla.</li>
</ul>
<p>¿Formatos RAW de cámara que no están en la lista, o una tarjeta en un lector USB con otros tipos de archivo? <a href="/hard-drive-recovery-software/">Recovery for Hard Drives</a> también puede escanear una tarjeta en un lector y reconoce muchos más formatos.</p>
""",
 faq=[("¿Puedo recuperar fotos después de formatear una tarjeta SD?", "A menudo, sí, si no has hecho fotos nuevas desde entonces. Haz un escaneo profundo."),
      ("¿El programa para tarjetas de memoria es gratis de verdad?", "Sí: sin periodo de prueba, sin registro y sin ofertas de pago dentro del programa."),
      ("¿Puedo recuperar fotos de la memoria interna de mi teléfono?", "No con este programa: funciona con tarjetas SD y microSD extraíbles. La memoria interna de los teléfonos está cifrada y necesita otros métodos."),
      ("¿Funciona en un Mac?", "Todavía no: funciona en Windows 10 y 11.")]),
]
GUIDES_INDEX = dict(title="Guías de recuperación de datos: archivos borrados, unidades formateadas y RAW | Data Clinic",
                    desc="Guías paso a paso de una empresa de recuperación de datos: archivos borrados, unidades formateadas y RAW, discos de Mac en Windows, SSD, tarjetas de memoria y unidades que fallan.",
                    h1="Guías de recuperación de datos",
                    intro="Escritas por personas que recuperan datos a diario, también cuando el software no es la solución.",
                    more=f'Más guías, por ahora en inglés: <a href="{SITE}/guides/" hreflang="en">todas las guías</a>.')
GUIDE_UI = {
    "repair": ("Repara tus fotos y videos", "Comprobación y vista previa gratis en Windows 10 y 11. Tus originales nunca se modifican.", "Descargar Photo &amp; Video Repair",
               '<aside class="side"><div class="sidebox"><h3>Photo &amp; Video Repair</h3><p>Repara archivos JPEG, RAW de cámara y MP4/MOV. Comprobación y vista previa gratis. Los originales nunca se modifican.</p>',
               "Descarga y prueba gratis", '<p class="small"><a href="/photo-video-repair/">Cómo funciona →</a></p></div></aside>'),
    "hdd": ("Mira qué se puede recuperar, gratis", "Escanea y previsualiza gratis en Windows 10 u 11. Paga solo para guardar los archivos.", "Descargar Recovery for Hard Drives",
            '<aside class="side"><div class="sidebox"><h3>Recovery for Hard Drives</h3><p>Escaneo y vista previa gratis. Solo lectura. Comprueba primero el estado de la unidad.</p>',
            "Descarga gratis", '<p class="small"><a href="/hard-drive-recovery-software/">Cómo funciona →</a></p></div></aside>'),
    "card": ("Recupera tus fotos, gratis", "Data Clinic Recovery for Memory Cards. Windows 10 u 11.", "Descarga gratis",
             '<aside class="side"><div class="sidebox"><h3>Recovery for Memory Cards</h3><p>Gratis para tarjetas SD y microSD. Sin registro.</p>',
             "Descarga gratis", '<p class="small"><a href="/memory-card-recovery-software/">Cómo funciona →</a></p></div></aside>'),
    "_eyebrow": "Guía", "_short": "Respuesta corta:", "_faq": "Preguntas",
}
