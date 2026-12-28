# dataclinic.com — operations runbook

For Claude sessions and scheduled tasks. Read before changing the site. Owner: Chris Seeley (Data Clinic Ltd).

## Mandate (Chris, 21-11-2026)
- Sell Data Clinic's recovery software worldwide; become and stay the market leader.
- Claude has **standing permission to publish to dataclinic.com** (push to `main`) without asking each time, within the rules below.
- **Ask Chris first** for: prices, legal terms (licence, refund, privacy terms), anything mentioning the UK lab, anything that costs money (ads, paid listings, tools), new products or claims about unreleased features.
- **Exception (Chris, 24-11-2026):** wording Chris has already approved for the .co.uk (e.g. release-day privacy or FAQ text in a release note / Main-project reply marked approved) may be copied onto the matching .com page, including legal pages, without asking. New or changed terms still need Chris.

## Rules the site always follows
1. Software only. No lab service pages or lab sales copy. Never compete with dataclinic.co.uk for UK lab work.
2. UK searchers go to the .co.uk: every .com page with a .co.uk twin has hreflang (en, en-GB → .co.uk, x-default → .com), and the .co.uk side must match (see "UK twins").
3. Honest claims only: capabilities from the Software project's spec and release notes. No recovery percentages, no planned features, honest limits on every product page. Wherever a page says a failing drive is not scanned, also mention or link to the one NVMe SSD exception (full wording: /hard-drive-recovery-software/#failing-drive) (15-12-2026).
4. UK spelling, written for a worldwide reader.
5. Physical faults always route to "stop and use a lab" (link to the .co.uk), with no hard sell.
6. Refunds/legal contact stays customerservices@dataclinic.co.uk; general contact is support@dataclinic.com.

## Build and publish
- Repo `dataclinic-software/dataclinic-com`, branch `main`. Root = built site served by GitHub Pages (CNAME www.dataclinic.com). Source in `_build/`.
- Build: copy `/img` to `_build/img`, run `python3 build.py` in `_build/`, copy `../dist/.` to the repo root, delete `_build/img` and `dist`. Restore `_build/__pycache__` if git shows it deleted (it is tracked). Commit `_build/lastmod.json` with every build (it holds each page's real last-changed date for the sitemap; never hand-edit it to today).
- `config.py`: versions, installers, SHA-256s, payment links, `LAUNCHED` (True since 21-11-2026), `GA4_ID`, `SUPPORT_EMAIL`.
- `site.css` lives in `_build/` (the build copies it); the CSS link is cache-busted by content hash.
- GitHub Pages caches ~10 min; verify with `?v=<random>`.

## Analytics and search
- GA4 property **565403697** "dataclinic.com (software site)", measurement ID **G-6QEBHWDTVL**, in GA account 227257045 "DC (April 2022)" (Data Clinic owned; users: chris.seeley@, analytics@, reporting service account as Viewer).
- GA4 loads **only after the visitor clicks "Yes"** on the cookie bar (choice in localStorage `dcCk`). "Cookie settings" link in the footer reopens it.
- Events: `dc_com_download_click` (product, page), `dc_com_buy_click` (plan, page), `dc_com_licence_key_shown` (type), `dc_com_key_copied`. Consent-only, so counts are a lower bound; Stripe is the source of truth for sales.
- Search Console: Domain property **sc-domain:dataclinic.com** (owner chris.seeley@dataclinic.co.uk; reporting service account = Full). Sitemap https://www.dataclinic.com/sitemap.xml submitted 21-11-2026.
- API access: service account `dataclinic-reporter@api-project-1006475031190.iam.gserviceaccount.com`. Helper on the Mac: `Data Clinic - Online Diagnosis Tool/dataclinic-com/ops/gapi.py` (`gsc(path)`, `ga4(endpoint, body)`).
- Stripe: account "Data Clinic Software"; payment links carry `client_reference_id=web_com_<page>`. After-payment redirect → https://www.dataclinic.com/licence/?session={CHECKOUT_SESSION_ID} (rollback: the .co.uk product page with the same query).

### Download counts (cookieless) — added 26-11-2026
- All .com download buttons go through the counter on dataclinic.co.uk: `https://www.dataclinic.co.uk/wp-json/dc/v1/dl?f=<installer file name>&src=com` (WPCode snippet 18722 "dc-download-counter"). It counts the download (no cookies, no personal data, robots/curl skipped) and 302s to `/drive-rescue/<file>`. Built by `dl_link()` in layout.py, so new versions in config.py are picked up automatically. Schema `downloadUrl` stays the direct file.
- Read counts with the WP app password (Mac: wp-credentials.env, user `claude`): `GET https://www.dataclinic.co.uk/wp-json/dc/v1/dl-stats` → `{"yyyy-mm-dd|file|src": n}` (UTC days). Ignore src `claude-test`.
- GA4 still only sees visitors who accept cookies; report the counter as the true .com download figure, GA4 / Search Console for visits.

### Page views (cookieless) — added 03-12-2026 (Chris)
- Every page sends one cookieless `fetch` (POST, no-cors, keepalive, credentials omitted — sendBeacon was silently dropped in testing) to `https://www.dataclinic.co.uk/wp-json/dc/v1/pv?p=<path>&r=<referring host>` (script in layout.py, after the cookie code). Server side = the same WPCode snippet 18722 (route `dc/v1/pv`); it stores only `day|path|referrer host` counts in the option `dc_pv_counts` (no IP, no cookies, no user agent; bots skipped; ~90 days kept). Chris approved the privacy-note sentence about it.
- Read with the WP app password: `GET https://www.dataclinic.co.uk/wp-json/dc/v1/pv-stats` → `{"yyyy-mm-dd|/path/|host": n}` (UTC days). Referrer `direct` = none, `internal` = another dataclinic.com page. Ignore `claude-test`. Report these as the true .com visit figures; GA4 stays consent-only.

## Content priorities (Chris, 30-11-2026)
- Chris wants maximum exposure, downloads and licence sales for **Photo & Video Repair** (/photo-video-repair/, launched 30-11-2026). The Thursday content task's next NEW guides are PVR guides, then one PVR guide in every three new guides: "repair corrupted MP4 / MOV video" (camera, phone, dashcam or drone lost power while recording), "JPEG photo won't open / opens half grey", "repair corrupted camera RAW (CR2, NEF, ARW)", "photos recovered but won't open".
- Facts only as on /photo-video-repair/ (REPAIR in config.py, REPAIR_FAQ in pages.py): JPEG, camera RAW, MP4/MOV; a good file from the same camera helps for photos with no header and power-cut videos; originals never changed; free check and preview; saving needs a licence (one key works for both programs). Use the `pv_fig()` screenshots. Download button = `dl_repair()`. Link the guide from /photo-video-repair/, /memory-card-recovery-software/ and the most related existing guides.

- Before/after screenshots (Chris, 28-12-2026): never use one where "Now" and "After the repair" look the same. Use pvr-04 (won't open / picture back), or pvr-02-photo-cut-short-verdict (text only) for cut-short photos. The old pvr-02 before-and-after picture is off every page; don't bring it back.

## Low-CTR title/meta refresh (Chris, 01-12-2026)
- The Tuesday weekly run may, without asking, rewrite the `title` and `desc` (meta description) of a .com page that is on Google's first page (average position ≤10 over the last 28 days, at least 200 impressions) but has a click rate under about 2%.
- Title and description only: the h1, body, links, prices and legal pages stay as they are. Use the page's real Search Console queries; honest claims only (e.g. "free scan and preview", never "free recovery" for paid products). At most 2 pages per run, and don't touch a page again within 28 days of its last refresh.
- Log the baseline (impressions, clicks, CTR, position) in CONTENT-LOG.md as "REFRESH (title + meta only)". Two weeks later, compare: if CTR or clicks fell, put the old title/description back and log it.

## Languages (added 10-12-2026)
- Translations live under /es/, /de/, … with the same paths as English; design, rules and per-language status in `_build/I18N.md`. Content in `_build/lang/<code>.py`, interface strings in `_build/i18n.py`. Run by the scheduled "DC .com language wave" task.
- A language is noindex and unlinked until it is switched live in `i18n.LIVE`; English pages are unaffected until then.
- If you change an English page that has a translation, that's fine: the language task re-translates it (it compares dates). The build FAILS only if you change a string on `/licence/` that a translation swaps — then update the matching pair in `LICENCE_REPL` in `_build/lang/<code>.py`.
- Never translate the licence agreement, refund or privacy policy; translated pages link to the English ones.

## UK twins (hreflang on both sites)
- .com side: `uk_twin=` argument on `page()` in `pages.py`/`guides.py`.
- .co.uk side: WPCode PHP snippet **18648** "dc-hreflang-com-twins" (frontend only) holds the path → .com URL map. **Add a line there whenever a new .com page gets a .co.uk twin**, then check both pages show matching hreflang.
- How: WPCode snippets have no REST route. Open https://www.dataclinic.co.uk/wp-admin/admin.php?page=wpcode-snippet-manager&snippet_id=18648 in Claude in Chrome (signed in as Data Clinic Staff), insert the line with the page's CodeMirror (`document.querySelector('.CodeMirror').CodeMirror.replaceRange(...)` inside `$twins = array(`), click Update, then curl both pages for hreflang. If Chrome isn't available or wp-admin is signed out, put the line in NEEDS.

## Licence key endpoint
- https://www.dataclinic.co.uk/software-licence/key/?session=… (owned by the Software project). Sends `Access-Control-Allow-Origin: https://www.dataclinic.com` on all replies. Rate limit 60/IP/hour. Yearly licences: show `renews`, never `expires`.

## Release sync (each software release note)
Update `config.py` (version, installer URL, size, SHA-256, what's new) and screenshots, on the same day as the .co.uk.

## Scheduled runs: problems go to the daily brief (Chris, 26-11-2026)
- Chris doesn't always see push notifications from scheduled tasks. Fix a problem in the run if it's within the rules; otherwise write it in NEEDS on the run's `dc-activity-log.md` line, which the daily brief reads. A push notification is an extra, never the only report.
- Mac folder: if `$HOME/mnt/Data Clinic - Online Diagnosis Tool` isn't connected, call device_request_folder_access once for `~/Documents/Claude/Projects/Data Clinic - Online Diagnosis Tool`. If it's still unreachable, put the activity line at the end of `_build/CONTENT-LOG.md` marked `PENDING-ACTIVITY`; the next run that reaches the Mac copies every PENDING-ACTIVITY line into dc-activity-log.md and marks it `copied`.
