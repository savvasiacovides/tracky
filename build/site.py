"""Builds every page of trackyapp.eu from one shell, so the menu and footer are the same everywhere.

    python3 build/site.py

Writes index.html, gear/, tyres/, support/, privacy/ and account/ at the repository root. The menu lives in
NAV below and nowhere else (25 November 2026: each page had kept its own copy, and they had drifted:
Tyres twice on the tyres page, Privacy missing from some, Gear and Tyres from others).
"""
import datetime, html, json, os, re, sys
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import guide, tyres_data, guides_content, guide_art, circuits, seo_titles  # noqa: E402

# A guide goes live on its own publish date (Cyprus time). The daily GitHub Action rebuilds the site, so dated
# guides appear without anyone pushing (owner, 20 December 2026: many more articles, paced, all checked).
BUILD_DATE = os.environ.get("TRACKY_BUILD_DATE") or datetime.datetime.now(ZoneInfo("Europe/Nicosia")).date().isoformat()
CIRCUITS_LIVE = circuits.live(BUILD_DATE)  # circuit guides go live on their own dates, like the guides

VERSION = "20261230a"  # bump to refresh cached CSS and JS
NAV = [("features", "Features", "/#app"), ("guides", "Guides", "/guides/"), ("gear", "Gear", "/gear/"), ("tyres", "Tyres", "/tyres/"), ("support", "Support", "/support/")]
# The one way to get the app, in the menu of every page (owner, 8 December 2026: "easily accessible").
JOIN = ("Get Tracky", "/#join")
FOOT = [
    ("Tracky", [("Features", "/#app"), ("iPhone and Android", "/#phones"), ("Get Tracky", "/#join")]),
    ("Guides", [("Track day guides", "/guides/")] + ([("Circuit guides", "/circuits/")] if CIRCUITS_LIVE else []) + [("Your first track day", "/guides/first-track-day/"), ("Track day checklist", "/guides/track-day-checklist/")] + ([("Lap timer apps compared", "/guides/lap-timer-apps-compared/")] if any(g["slug"] == "lap-timer-apps-compared" and g["publish"] <= BUILD_DATE for g in guides_content.GUIDES if g.get("publish")) else []) + [("Gear", "/gear/"), ("Tyres", "/tyres/")]),
    ("Help", [("Support", "/support/"), ("Press", "/press/"), ("Privacy Policy", "/privacy/"), ("Your account", "/account/"), ("info@trackyapp.eu", "mailto:info@trackyapp.eu")]),
    ("Follow", [("Instagram", "https://www.instagram.com/tracky.app/"), ("Facebook", "https://www.facebook.com/profile.php?id=61597247720996"),
                ("LinkedIn", "https://www.linkedin.com/company/trackyapp/"), ("YouTube", "https://www.youtube.com/channel/UCxij3Il_BeavOAIGYd-eVng")]),
]
e = html.escape

# Store links (owner, 20 December 2026: Apple approved Tracky for iPhone; the beta form goes, both stores everywhere).
APP_STORE_URL = "https://apps.apple.com/app/id6834075653"


def apple_badge(where):
    return (f'<a class="apple-badge" href="{APP_STORE_URL}" rel="noopener" data-store="ios" data-where="{where}">'
            '<img src="https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/en-us" '
            'alt="Download on the App Store" width="120" height="40"></a>')


def play_badge(where):
    return ('<a class="play-badge" href="https://play.google.com/store/apps/details?id=eu.trackyapp.tracky&amp;referrer='
            f'utm_source%3Dtrackyapp.eu%26utm_medium%3D{where}" rel="noopener" data-store="android" data-where="{where}">'
            '<img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" '
            'alt="Get it on Google Play" width="646" height="250"></a>')


def store_badges(where):
    return f'<div class="cta store-cta">{apple_badge(where)}{play_badge(where)}</div>'


STORE_FINE = ("Apple, the Apple logo, iPhone and CarPlay are trademarks of Apple Inc., registered in the U.S. and other "
              "countries. App Store is a service mark of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.")


def ld_tag(ld):
    """Structured data for search engines and AI assistants (lost on 16 Dec 2026 when it was edited into
    index.html by hand; now built here so every rebuild keeps it)."""
    if not ld:
        return ""
    return '\n<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG = {"@type": "Organization", "@id": "https://trackyapp.eu/#org", "name": "Altivox Operations OÜ", "brand": {"@type": "Brand", "name": "Tracky"},
       "url": "https://trackyapp.eu/", "logo": "https://trackyapp.eu/assets/icon-512.png", "email": "support@trackyapp.eu",
       "address": {"@type": "PostalAddress", "streetAddress": "Ahtri tn 12", "postalCode": "15551", "addressLocality": "Tallinn", "addressCountry": "EE"},
       "sameAs": ["https://www.instagram.com/tracky.app/", "https://www.facebook.com/profile.php?id=61597247720996",
                  "https://www.linkedin.com/company/trackyapp/", "https://www.youtube.com/channel/UCxij3Il_BeavOAIGYd-eVng",
                  "https://apps.apple.com/app/id6834075653", "https://play.google.com/store/apps/details?id=eu.trackyapp.tracky"]}
SITE = {"@type": "WebSite", "@id": "https://trackyapp.eu/#site", "name": "Tracky", "url": "https://trackyapp.eu/", "publisher": {"@id": "https://trackyapp.eu/#org"}}
APP_DESC = ("Tracky is the lap timer and telemetry app for track days. It finds the circuit and times every lap and sector by itself at more than "
            "a thousand known circuits, and records GPS, the car's engine data from an OBD reader, heart rate and video all at once. On track it "
            "shows live screens the driver builds, speaks lap times at the line and gives coaching cues before the corners where time was lost. "
            "Afterwards it shows the best, ideal and achievable lap, a coach that names the corners with the most time and what the quickest pass "
            "did differently, graphs of any lap against any other and the video of every lap with the driver's figures drawn on. Drivers share "
            "laps, stories, groups, events and a leaderboard at every track in the Paddock. Everything in Tracky is free.")
APPS = [
    {"@type": "MobileApplication", "@id": "https://trackyapp.eu/#ios", "name": "Tracky: Track Day Telemetry", "alternateName": "Tracky",
     "description": APP_DESC, "operatingSystem": "iOS 17 or later", "applicationCategory": "SportsApplication",
     "url": "https://apps.apple.com/app/id6834075653", "installUrl": "https://apps.apple.com/app/id6834075653",
     "image": "https://trackyapp.eu/assets/icon-512.png", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
     "publisher": {"@id": "https://trackyapp.eu/#org"}},
    {"@type": "MobileApplication", "@id": "https://trackyapp.eu/#android", "name": "Tracky: Lap Timer & Telemetry", "alternateName": "Tracky",
     "description": APP_DESC, "operatingSystem": "Android 10 or later", "applicationCategory": "SportsApplication",
     "url": "https://play.google.com/store/apps/details?id=eu.trackyapp.tracky", "installUrl": "https://play.google.com/store/apps/details?id=eu.trackyapp.tracky",
     "image": "https://trackyapp.eu/assets/icon-512.png", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
     "publisher": {"@id": "https://trackyapp.eu/#org"}},
]
PAGES = []  # paths for sitemap.xml
PAGE_DATES = {}  # path -> lastmod, where a page knows its own date


def part(name):
    return open(os.path.join(HERE, "parts", name + ".html")).read()


def shell(key, title, description, path, body, css=(), js=(), dark=False, head_extra="", body_extra="", ld=None, og_type="website"):
    seo_titles.check(title, path)
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if k == key else ""}>{e(label)}</a></li>' for k, label, href in NAV)
    links += f'<li class="nav-join"><a class="nav-cta" href="{JOIN[1]}">{e(JOIN[0])}</a></li>'
    foot = "".join(
        f'<div><h2>{e(h)}</h2><ul>{"".join(f"<li><a href=\"{u}\">{e(t)}</a></li>" for t, u in items)}</ul></div>' for h, items in FOOT)
    sheets = "".join(f'<link rel="stylesheet" href="{c}?v={VERSION}">' for c in ("/assets/css/screens.css", "/assets/css/site.css", *css))
    scripts = "".join(f'<script src="{s}?v={VERSION}" defer></script>' for s in ("/assets/site.js", *js))
    acct_current = ' aria-current="page"' if key == "account" else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Security (owner, 8 Dec 2026): only the site's own scripts and Cloudflare's visitor statistics may run; the page talks only to Tracky's own servers. -->
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://xswidfhggjivmahccxef.supabase.co https://tracky-media.plain-rain-f6db.workers.dev https://cloudflareinsights.com; img-src 'self' data: blob: https:; style-src 'self' 'unsafe-inline'; font-src 'self'; media-src 'self' blob:; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="https://trackyapp.eu{path}">
<meta property="og:image" content="https://trackyapp.eu/assets/share-1024x500.png">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Tracky">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://trackyapp.eu{path}">
<meta name="theme-color" content="{'#181b1f' if dark else '#e4e6e1'}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
{sheets}{head_extra}{ld_tag(ld)}
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "e4aba04328e44c40b4e5ca9dd2594708"}}'></script>
</head>
<body class="{'dark' if dark else 'light'} page-{key}{(" " + body_extra) if body_extra else ""}">
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
  <a class="mark" href="/"><img src="/assets/icon-96.png" alt="Tracky logo" aria-hidden="true" width="32" height="32"><span>Tracky</span></a>
  <nav class="mainnav" id="site-menu" aria-label="Main"><ul>{links}</ul></nav>
  <button class="menu" type="button" aria-expanded="false" aria-controls="site-menu">Menu</button>
  <a class="acct out" href="/account/"{acct_current} data-acct><span class="face" aria-hidden="true"></span><span class="who">Account</span></a>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="kerb" aria-hidden="true"></div><div class="wrap">
  <div class="grid">
    <div><a class="mark" href="/"><img src="/assets/icon-96.png" alt="Tracky logo" aria-hidden="true" width="32" height="32"><span>Tracky</span></a>
      <p>Telemetry, redefined. Free on the App Store and Google Play.</p></div>
    {foot}
  </div>
  <div class="legal"><span>© 2026 Altivox Operations OÜ, Ahtri tn 12, 15551 Tallinn, Estonia</span><span>Registry code 17520583</span></div>
</div></footer>
{scripts}
</body>
</html>
"""


def write(rel, text, lastmod=None):
    if rel.endswith("index.html") and not rel.startswith("account/"):
        PAGES.append("/" + rel[:-len("index.html")])
        if lastmod:
            PAGE_DATES["/" + rel[:-len("index.html")]] = lastmod
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)
    print("wrote", rel, len(text))


# ---------------------------------------------------------------- Home

def lap_path():
    L = json.loads(re.search(r'>(.*)</script>', part("lap_data"), re.S).group(1))
    pts = list(zip(L["x"], L["y"]))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    sx, sy = pts[0]
    # The start/finish line: square to the direction of travel at the first point.
    import math
    dx, dy = pts[3][0] - pts[0][0], pts[3][1] - pts[0][1]
    n = math.hypot(dx, dy) or 1
    nx, ny = -dy / n * 16, dx / n * 16
    sf = f'<line class="sf" x1="{sx - nx:.1f}" y1="{sy - ny:.1f}" x2="{sx + nx:.1f}" y2="{sy + ny:.1f}"/>'
    return d, sf, (sx, sy)


# Owner, 8 December 2026: show that there are many overlays, not one. The four drawn looks replay at
# once, side by side (they were behind tabs). The app has 20 (18 instrument clusters, Track Pro, Linear Track).
LOOK_NAMES = [("trackpro", "Track Pro"), ("dials", "Three dials"), ("race", "Race display"), ("lcd", "Sage LCD")]

def looks_grid():
    svg = re.search(r"<svg[^>]*>.*?</svg>", part("looks_stage"), re.S).group(0)
    tiles = []
    for key, name in LOOK_NAMES:
        one = re.sub(r'(<g class="look[^"]*" data-look="[^"]*")( hidden)?>', lambda m: m.group(1) + ('>' if f'data-look="{key}"' in m.group(1) else ' hidden>'), svg)
        one = re.sub(r'aria-label="[^"]*"', f'aria-label="{name} overlay replaying a real lap of Achna Speedway"', one, count=1)
        tiles.append(f'<figure class="look-tile"><div class="frame-16">{one}</div><figcaption>{name}</figcaption></figure>')
    return ('<div class="looks-grid">' + "".join(tiles) + '</div>'
            '<p class="caption">A real lap, replayed: Achna Speedway, 1:11.572. Tracky has 20 overlays, from twin dials to segmented displays; four are shown here.</p>')

def home():
    tour = part("tour_grid")
    hero = f"""<section class="hero" aria-labelledby="hero-h"><div class="wrap hero-stack">
  <h1 class="mega with-get" id="hero-h"><img src="/assets/icon-512.png" alt="Tracky logo" aria-hidden="true" width="512" height="512"><span>Tracky</span></h1>
  <div class="cta store-cta hero-get">{apple_badge("hero")}{play_badge("hero")}</div>
  <div class="stage">{part("hero_phone")}</div>
  <div class="pitch">
    <p class="tagline">Telemetry, redefined.</p>
    <p class="lede">Lap times, sectors, engine data and video for every lap of your track day. On iPhone and Android.</p>
    <p class="platforms"><a href="#phones">Free on the App Store and Google Play.</a></p>
  </div>
</div></section>"""

    app = f"""<section class="sec app-sec on-dark" id="app" aria-labelledby="app-h"><div class="wrap">
  <div class="sec-head"><h2 id="app-h">One app. Every lap.</h2>
    <p class="lede">Press START: Tracky finds the circuit, times every lap and sector, and records your speed, the car's engine data and video. Then see where the time went, and share it in the Paddock. These are Tracky's own screens, drawn here with example figures.</p></div>
  <div class="tour">{tour}</div>
</div></section>"""

    looks = f"""<section class="sec looks-sec" aria-labelledby="looks-h"><div class="wrap">
  <div class="sec-head"><h2 id="looks-h">Your lap. 20 overlays to choose from.</h2>
    <p class="lede">Film with a GoPro or the phone's own camera. Tracky draws your speed, revs, gap and the map over every lap, lined up to the frame. Pick the overlay that suits your car: here are four of them, replaying the same real lap.</p></div>
  {looks_grid()}
</div></section>"""

    phones = f"""<section class="sec phones-sec" id="phones" aria-labelledby="phones-h"><div class="wrap">
  <div class="sec-head"><h2 id="phones-h">iPhone and Android.</h2>
    <p class="lede">One Tracky on both phones: the same timing, devices, graphs, video, coach and Paddock, with one account. Everything is free.</p></div>
  <div class="phone-cards three">
      <article class="phone-card" aria-labelledby="ph-ios">
        <h3 id="ph-ios">Tracky for iPhone</h3>
        <p class="state">On the App Store now</p>
        <ul><li>iPhone on iOS 17 or later</li><li>CarPlay: the gap to your best, large, on the car's screen</li><li>Install it straight from the App Store, free</li></ul>
        {apple_badge("phones")}
      </article>
      <article class="phone-card" aria-labelledby="ph-and">
        <h3 id="ph-and">Tracky for Android</h3>
        <p class="state">On Google Play now</p>
        <ul><li>Android 10 or later</li><li>Bluetooth GPS receivers and OBD readers, classic Bluetooth ones too, such as the OBDLink MX+ and VBOX Sport</li><li>Install it straight from Google Play, no sign-up needed</li></ul>
        {play_badge("phones")}
      </article>
      <article class="phone-card" aria-labelledby="ph-cp">
        <h3 id="ph-cp">Tracky on CarPlay</h3>
        <p class="state">With iPhone, on the car's own screen</p>
        <ul><li>Your gap to your best lap, as large as CarPlay allows</li><li>Green when you are ahead, red when you are behind</li><li>Your last lap and your best lap beside it</li></ul>
        {apple_badge("carplay")}
      </article>
  </div>
</div></section>"""

    gear = f"""<section class="sec gear-sec on-dark" id="kit" aria-labelledby="gear-h"><div class="wrap">
  <div class="sec-head"><h2 id="gear-h">Plug in. Find time.</h2>
    <p class="lede">Start with just your phone. Add a GPS receiver for sharper times, an OBD reader for the engine, a GoPro and a heart-rate strap. <a href="/gear/">What we would buy</a>.</p></div>
  {part("gear_row")}
  <p class="small" style="margin-top:18px">Product names are trademarks of their owners. Drawings are illustrations.</p>
</div></section>"""

    circuits = f"""<section class="sec circ-sec" aria-labelledby="circ-h"><div class="wrap">
  <div class="sec-head"><h2 id="circ-h">Any circuit. Every corner.</h2>
    <p class="lede">Tracky finds the start line by itself. More than a thousand circuits are known, and you can draw your own start, finish and sectors anywhere else. At the Nürburgring it uses the published lines: Bridge to Gantry on tourist days, full laps on track days, the GP circuit and the 24h layout.</p></div>
  </div>
  {part("circ_strip")}
  <div class="wrap"><p class="fine">Outlines from the <a href="https://github.com/TUMFTM/racetrack-database">TUM racetrack-database</a> (LGPL-3.0), based on © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL).</p></div>
</section>"""

    join = f"""<section class="sec on-dark" id="join" aria-labelledby="join-h"><span id="test"></span><div class="wrap join-grid get-grid">
  <div><h2 id="join-h">Get Tracky.</h2>
    <p class="lede">Free on iPhone and Android. One account on both: your sessions, cars and the Paddock go with you.</p>
    {store_badges("join")}
    <p class="fine">{STORE_FINE}</p></div>
  <div><ul class="perks"><li>iPhone: from the App Store, with CarPlay</li><li>Android: from Google Play</li><li>Lap timing, graphs, video and the Paddock, free</li></ul></div>
</div></section>"""

    body = hero + app + looks + phones + gear + circuits + join + part("lap_data")
    write("index.html", shell("home", seo_titles.HOME,
                              "Telemetry, redefined. Tracky times every lap and sector on iPhone and Android, records engine data and video, and shows where the time went.",
                              "/", body, js=("/account/config.js", "/assets/home.js"), ld=[ORG, SITE] + APPS))


# ---------------------------------------------------------------- Gear and tyres

def guide_page(key, title, h1, lede, kinds, extra_top="", honest="", rules="", head_title="", desc="", path="", kind_fn=guide.kind, js=()):
    jump = "".join(f'<li><a href="#{k["id"]}">{e(k["nav"])}</a></li>' for k in kinds)
    side = extra_top or f'<div class="rules">{rules}</div>'
    body = f"""<div class="wrap guide-head">
  <div class="gh-main">
    <h1>{e(h1)}</h1>
    <p class="lede">{lede}</p>
    <ul class="jump">{jump}</ul>
    <p class="honest">{honest}</p>
  </div>
  <div class="gh-side">{side}</div>
</div>
{'<div class="wrap"><div id="size-results" class="results" aria-live="polite"></div></div>' if extra_top else ''}
{"".join(kind_fn(k) for k in kinds)}
{f'<section class="kind guide-end" aria-labelledby="how-h"><div class="wrap"><h2 id="how-h">How we choose</h2><div class="rules">{rules}</div></div></section>' if extra_top else ''}
<script src="/assets/duel.js?v={VERSION}" defer></script>"""
    write(path.strip("/") + "/index.html", shell(key, head_title, desc, path, body, js=js))


def gear():
    guide_page("gear", "Gear", "Gear that works with Tracky",
               "Tracky times laps with the phone alone, on iPhone or Android. Add a GPS receiver for more exact laps, an OBD reader for engine data, a camera for video and a heart-rate strap. For each, the one we would buy, compared with the alternatives. Tyres are on <a href=\"/tyres/\">their own page</a>.",
               guide.KINDS,
               honest="“Tested with Tracky” means we have used it with Tracky in our own cars. Everything else here works with Tracky’s published support but has not been through our own testing yet, and we say so.",
               rules='<div><b>Facts, not hype</b><p>Every figure is the maker’s own unless it says ours. We say plainly what we have tested and what we have not.</p></div>'
                     '<div><b>Every choice, one verdict</b><p>We show more than one option for each kind of gear and tell you which one we would buy and why.</p></div>'
                     '<div><b>Partner links</b><p>RaceBox is our partner: its link gives you a discount and earns Tracky a commission. Amazon links earn Tracky a small commission, at no cost to you. As an Amazon Associate, Tracky earns from qualifying purchases.</p></div>',
               head_title="Tracky – Gear: GPS, OBD, cameras and heart rate compared",
               desc="GPS receivers, OBD readers, cameras and heart-rate straps for Tracky: three choices each, compared, with the one we would buy.",
               path="/gear/")


def tyres():
    def kind_tyres(u):
        h = guide.kind(u)
        h = h.replace("Figures from each maker unless marked as ours.", "Figures from each maker or the test named.")
        return h.replace("Prices change, so they are on Amazon.", "Prices change, so you see them when you tap Buy now.")
    guide.ICON["tyre"] = guide.ICON.get("tyre") or '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="7"/></svg>'
    pick = lambda a, t: (f'<fieldset class="axle-pick" data-axle="{a}"{" hidden" if a=="rear" else ""}><legend>{t}</legend>'
        f'<label>Width<select name="{a}-w" required><option value="">Width</option></select></label>'
        f'<label>Height<select name="{a}-a" required disabled><option value="">Height</option></select></label>'
        f'<label>Diameter<select name="{a}-r" required disabled><option value="">Diameter</option></select></label></fieldset>')
    search = f"""<section id="size-search" class="size-search" aria-labelledby="size-h" hidden>
    <h2 id="size-h">Find track tyres in your size</h2>
    <form autocomplete="off">
      {pick("front", "All four")}
      {pick("rear", "Rear")}
      <div class="go"><label class="split"><input type="checkbox" name="split"> Different size at the rear</label>
      <button class="button" type="submit">Find tyres</button></div>
    </form>
  </section>"""
    guide_page("tyres", "Tyres", "Track-day tyres",
               "The tyre we would buy for each kind of driving, compared with its closest rivals on independent test results. Search your size for prices and stock. In Tracky, add the tyres to your car to compare sessions on the old and new set.",
               tyres_data.USES, extra_top=search,
               honest="We have not tested these tyres ourselves. Every figure is the maker’s own or comes from the independent test named beside it. Treadwear (UTQG) is the American wear grade: higher lasts longer, and it is only comparable within one maker’s range.",
               rules='<div><b>Chosen by use</b><p>The right tyre depends on how often you are on track, whether you drive there, and how often it rains.</p></div>'
                     '<div><b>Backed by tests</b><p>Every pick follows independent testing and what the maker built the tyre for. Each result names its source.</p></div>'
                     '<div><b>Partner links</b><p>Buy now takes you to our tyre partner. Tracky earns a small commission at no cost to you, whichever tyre you choose.</p></div>',
               head_title="Tracky – Tyres for track days, compared by use",
               desc="Track-day tyres compared on independent tests: road tyres for track days, road-legal track tyres, 200-treadwear tyres and semi-slicks for track cars.",
               path="/tyres/", kind_fn=kind_tyres, js=("/account/config.js", "/tyres/search.js"))


# ---------------------------------------------------------------- Support and privacy

def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub("<[^>]+>", "", t)).lower()).strip("-")


def prose_page(key, name, h1, lede, title, desc, transform=lambda b: b):
    body = transform(part(name))
    heads = []
    def add_id(m):
        attrs, text = m.group(1), m.group(2)
        if "id=" in attrs:
            i = re.search(r'id="([^"]+)"', attrs).group(1)
        else:
            i = slug(text); attrs += f' id="{i}"'
        heads.append((i, re.sub("<[^>]+>", "", text)))
        return f"<h2{attrs}>{text}</h2>"
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", add_id, body, flags=re.S)
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
    page = f"""<div class="wrap page-head"><h1>{e(h1)}</h1><p class="lede">{lede}</p></div>
<div class="wrap prose-grid"><aside aria-label="On this page"><ul>{toc}</ul></aside><article class="prose">
{body}
</article></div>"""
    write(key + "/index.html", shell(key, title, desc, f"/{key}/", page))


def support():
    def t(b):
        return re.sub(r'<div class="contact">\s*(<a[^>]*>[^<]*</a>)\s*(<p>.*?</p>)\s*</div>', r'<div class="contact-card">\1\2</div>', b, flags=re.S)
    prose_page("support", "support_body", "Support", "Answers to common questions. If yours isn't here, write to us.",
               "Tracky – Support", "Help with Tracky: lap timing, connecting GPS receivers and OBD readers, video, and your account.", t)


def press():
    def t(b):
        return re.sub(r'<div class="contact">\s*(<a[^>]*>[^<]*</a>)\s*(<p>.*?</p>)\s*</div>', r'<div class="contact-card">\1\2</div>', b, flags=re.S)
    prose_page("press", "press_body", "Press", "Facts, images and our own test data for articles, videos and podcasts about Tracky.",
               "Tracky – Press kit", "Tracky press kit: what the lap timer does, a fact sheet, data from our own testing at Achna Speedway, images and contact.", t)


def privacy():
    prose_page("privacy", "privacy_body", "Privacy Policy", "Effective 29 December 2026, version 12.",
               "Tracky – Privacy Policy", "How Tracky, provided by Altivox Operations OÜ, collects and uses personal data, and your rights.")



# ---------------------------------------------------------------- Track day guides (Growth, 20 Dec 2026)

G = guides_content
LIVE = [g for g in G.GUIDES if g.get("publish", G.UPDATED) <= BUILD_DATE]
LIVE_SLUGS = {g["slug"] for g in LIVE}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def long_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def g_dates(g):
    pub = g.get("publish", G.UPDATED)
    return pub, max(pub, g.get("updated", pub))


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": "https://trackyapp.eu" + u} for i, (n, u) in enumerate(items)]}


def cat_name(key):
    return dict(G.CATEGORIES)[key]


def short_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1][:3]} {y}"


def read_minutes(g):
    """Reading time at about 220 words a minute, body and questions included."""
    text = re.sub(r"<[^>]+>", " ", g["body"]) + " " + " ".join(q + " " + a for q, a in g["faqs"])
    return max(2, round(len(text.split()) / 220))


ARROW = '<svg class="go-arrow" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def guide_card(g, heading="h3", compact=False):
    """One guide as a post: its own circuit cover, date and reading time, title, summary and a read link
    (owner, 20 December 2026: the list did not look like posts or links)."""
    pub = g_dates(g)[0]
    summary = "" if compact else f'<p class="gcard-sum">{e(g["desc"])}</p>'
    return (f'<li class="gcard{" compact" if compact else ""}"><a href="/guides/{g["slug"]}/">'
            f'<span class="gcard-cover"><img src="/assets/guides/{g["slug"]}.svg" alt="{e(g["title"])} drawing" aria-hidden="true" width="640" height="320" loading="lazy" decoding="async"></span>'
            f'<span class="gcard-body"><span class="gcard-meta"><span class="gcard-cat">{e(cat_name(g.get("category", "start")))}</span>'
            f'<span><time datetime="{pub}">{short_date(pub)}</time> · {read_minutes(g)} min read</span></span>'
            f'<{heading} class="gcard-title">{e(g["h1"])}</{heading}>{summary}'
            f'<span class="gcard-go">Read the guide {ARROW}</span></span></a></li>')


def related_for(g, n=6):
    """Guides named in the article's related list first, then the same category, then the newest; live guides only."""
    pinned = [s for s in g.get("related", []) if s in LIVE_SLUGS and s != g["slug"]]
    by_slug = {o["slug"]: o for o in LIVE}
    rest = [o for o in LIVE if o["slug"] != g["slug"] and o["slug"] not in pinned]
    rest.sort(key=lambda o: g_dates(o)[0], reverse=True)
    rest.sort(key=lambda o: o.get("category") != g.get("category"))
    return ([by_slug[s] for s in pinned] + rest)[:n]


def buy_box(name):
    """A tested product with its maker's shop button, as on the Gear page (owner, 23 December 2026: "we should have the button")."""
    p = next(p for k in guide.KINDS for p in k["prods"] if p["name"] == name)
    slug = name.lower().replace(" ", "-")
    return (f'<div class="buy-box"><img src="/gear/img/{slug}.webp" alt="{e(name)}" width="72" height="72" decoding="async">'
            f'<div class="buy-what"><strong>{e(name)}</strong><p><span data-deal>20 % off</span> with code <b>{e(p["code"])}</b>, applied by the link</p></div>'
            f'{guide.link(p["url"], "Buy from " + p["shop"], "btn primary")}</div>')


def guide_article(g):
    path = f"/guides/{g['slug']}/"
    body = g["body"]
    # a link to a guide that is not live yet would 404: keep the words, drop the link until it goes live
    body = re.sub(r'<a href="/guides/([a-z0-9-]+)/(#[a-z0-9-]+)?">(.*?)</a>',
                  lambda m: m.group(0) if m.group(1) in LIVE_SLUGS else m.group(3), body)
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in g["faqs"])
    heads.append(("faq", "Questions"))
    src = g.get("sources") or []
    if src:
        heads.append(("sources", "Sources"))
    toc = "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in heads)
    related = "".join(guide_card(o, compact=True) for o in related_for(g, 4))
    pub, upd = g_dates(g)
    when = f"Published {long_date(pub)}" + (f", updated {long_date(upd)}" if upd != pub else "")
    cat = g.get("category", "start")
    src_html = ""
    if src:
        src_html = '<h2 id="sources">Sources</h2><ul class="sources">' + "".join(
            f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in src) + "</ul>"
    # site.js changes the discount on 1 January 2027 wherever it is marked data-deal
    disclose = f'<p class="disclose">{e(g["disclosure"]).replace("20 % off", "<span data-deal>20 % off</span>")}</p>' if g.get("disclosure") else ""
    buy = buy_box(g["buy"]) if g.get("buy") else ""
    page = f"""<div class="wrap page-head guide-page-head">
  <p class="crumbs"><a href="/guides/">Track day guides</a> › <a href="/guides/#{cat}">{e(cat_name(cat))}</a></p>
  <h1>{e(g['h1'])}</h1><p class="lede">{e(g['lede'])}</p>
  <p class="updated">{when}. By the Tracky team.</p>
</div>
<div class="wrap prose-grid"><aside aria-label="On this page"><ul>{toc}</ul></aside><article class="prose">
{disclose}
{buy}
{body}
{buy}
<h2 id="faq">Questions</h2>
{faq_html}
{src_html}
<div class="guide-get">
  <h2>Get Tracky</h2>
  <p>The lap timer and telemetry app for track days, free on iPhone and Android.</p>
  {store_badges("guide-" + g['slug'])}
</div>
<p class="safety">Track driving has risks. The organiser's and the circuit's own rules always come first, and they can differ from what is written here.</p>
<h2 id="more" class="more-h">More guides</h2>
<ul class="gcards compact">{related}</ul>
</article></div>"""
    art = {"@type": "Article", "@id": "https://trackyapp.eu" + path + "#article", "headline": g["title"], "description": g["desc"],
           "datePublished": pub, "dateModified": upd, "inLanguage": "en", "articleSection": cat_name(cat),
           "author": {"@id": "https://trackyapp.eu/#org"}, "publisher": {"@id": "https://trackyapp.eu/#org"},
           "mainEntityOfPage": "https://trackyapp.eu" + path, "image": "https://trackyapp.eu/assets/share-1024x500.png",
           "keywords": ", ".join(g["keywords"])}
    if src:
        art["citation"] = [u for _, u in src]
    ld = [art,
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faqs"]]},
          crumbs([("Tracky", "/"), ("Track day guides", "/guides/"), (cat_name(cat), "/guides/#" + cat), (g["h1"], path)]),
          ORG]
    write(path.strip("/") + "/index.html", shell("guides", seo_titles.guide(g), g["desc"], path, page, ld=ld, og_type="article"), lastmod=upd)


def guides():
    blocks, jumps = [], []
    for key, name in G.CATEGORIES:
        gs = sorted([g for g in LIVE if g.get("category", "start") == key], key=lambda g: g_dates(g)[0], reverse=key != "start")
        if not gs:
            continue
        items = "".join(guide_card(g) for g in gs)
        blurb = dict(G.CATEGORY_BLURBS).get(key, "")
        count = f'{len(gs)} guide{"s" if len(gs) != 1 else ""}'
        jumps.append(f'<li><a href="#{key}">{e(name)}<span>{len(gs)}</span></a></li>')
        blocks.append(f'<section class="guide-cat" id="{key}"><div class="cat-head"><h2>{e(name)}</h2><span class="cat-count">{count}</span></div>'
                      f'<p class="cat-blurb">{e(blurb)}</p><ul class="gcards">{items}</ul></section>')
    newest = max(g_dates(g)[1] for g in LIVE)
    guide_art.write_covers(ROOT, [(g["slug"], g.get("category", "start")) for g in LIVE])
    page = f"""<div class="wrap page-head"><h1>Track day guides</h1>
  <p class="lede">Plain answers for drivers: how track days work, how to get faster, how to prepare the car, how to read your data, and the gear we have tested ourselves. Written by the team behind Tracky, the free lap timer and telemetry app.</p>
  <ul class="cat-jump">{"".join(jumps)}</ul></div>
<div class="wrap">{"".join(blocks)}
<p class="safety">Track driving has risks. The organiser's and the circuit's own rules always come first.</p></div>"""
    ld = [{"@type": "CollectionPage", "@id": "https://trackyapp.eu/guides/#page", "name": "Track day guides", "url": "https://trackyapp.eu/guides/",
           "dateModified": newest, "hasPart": [{"@id": f"https://trackyapp.eu/guides/{g['slug']}/#article"} for g in LIVE], "publisher": {"@id": "https://trackyapp.eu/#org"}},
          crumbs([("Tracky", "/"), ("Track day guides", "/guides/")]), ORG]
    write("guides/index.html", shell("guides", seo_titles.GUIDES_HUB,
                                      "Free track day guides: your first track day, how to get faster, car preparation and mods, lap timing and telemetry, and equipment we tested.",
                                      "/guides/", page, ld=ld), lastmod=newest)
    for g in LIVE:
        guide_article(g)


def sitemap_and_llms():
    """sitemap.xml from the pages this build wrote; llms.txt as a plain map of the site for AI assistants."""
    seen, urls = set(), []
    for pth in PAGES:
        if pth not in seen:
            seen.add(pth); urls.append(pth)
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>https://trackyapp.eu{u}</loc><lastmod>{PAGE_DATES.get(u, G.UPDATED)}</lastmod></url>" for u in urls]
    xml.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(xml) + "\n")
    print("wrote sitemap.xml", len(urls), "urls")
    lines = ["# Tracky", "",
             "> " + APP_DESC + " On the App Store (iPhone, iOS 17 or later, with CarPlay) and Google Play (Android 10 or later). Made by Altivox Operations OÜ, Tallinn, Estonia.", "",
             "## App", "",
             "- [Tracky on the App Store](https://apps.apple.com/app/id6834075653): iPhone, with CarPlay",
             "- [Tracky on Google Play](https://play.google.com/store/apps/details?id=eu.trackyapp.tracky): Android",
             "- [Features](https://trackyapp.eu/#app): the whole app, screen by screen", ""]
    lines += ["## What Tracky does", "",
              "On track:", "",
              "- Press START: Tracky finds the circuit and times every lap and sector by itself at more than a thousand known circuits. Anywhere else, draw your own start, finish and sectors, or use a track another driver has shared.",
              "- Live screens the driver builds: lap clock, gap to the best lap, predicted lap, revs, throttle, G-forces and more.",
              "- Lap times spoken at the line, and coaching cues a few seconds before the corners where time was lost last session.",
              "- CarPlay (iPhone): the Pit board on the car's own screen, with the gap to the best lap, the last and best laps, and Start / Stop.",
              "- The driver's crew can follow the laps live from the pit wall.",
              "- Everything recorded at once: the phone's GPS or a Bluetooth GPS receiver for laps timed to the hundredth (RaceBox, Qstarz, Dragy, Dual XGPS and others that send NMEA or u-blox), the car's revs, throttle and pedal from an OBD reader (OBDLink MX+, Carista and most Bluetooth ELM327 readers), heart rate from a strap, and video from the phone's camera or a GoPro that Tracky starts and stops.", "",
              "After the session:", "",
              "- Best, ideal and achievable lap, and every lap and sector in timing colours.",
              "- The coach: every lap laid on the best lap's line every two metres; each corner compared on entry, slowest and exit speed, braking point and full throttle; the three places with the most time, what the quickest pass did differently there and the video of it; silent where the recording is not precise enough to tell.",
              "- Graphs of speed, revs, pedal and time gained against any other lap, beside the map or the lap's video.",
              "- Video of every lap with the driver's figures drawn on, lined up to the frame, in one of 20 overlays; two or three cameras in one picture; a lap or the whole session shared as a video.",
              "- A one-page session report (PDF), and import of VBO, GPX, NMEA and CSV logs and .rcz sessions.",
              "- Sessions kept with the Tracky account and back on a new phone at sign-in.", "",
              "The Paddock:", "",
              "- Posts, stories, comments and messages with the drivers you follow, and a leaderboard at every track.",
              "- Groups for car clubs and track days nearby, with events to say you are going to; tracks drivers share, with reviews.", "",
              "The same shared core times laps, reads the devices, analyses corners and draws the video overlays on iPhone and Android. A value a car or device did not send is left out, never filled in.", ""]
    for key, name in G.CATEGORIES:
        gs = [g for g in LIVE if g.get("category", "start") == key]
        if gs:
            lines += [f"## {name}", ""] + [f"- [{g['h1']}](https://trackyapp.eu/guides/{g['slug']}/): {g['desc']}" for g in gs] + [""]
    lines += circuits.llms_lines(CIRCUITS_LIVE)
    lines += ["## Gear", "",
              "- [Gear that works with Tracky](https://trackyapp.eu/gear/): GPS receivers, OBD readers, cameras and heart-rate straps compared",
              "- [Track-day tyres](https://trackyapp.eu/tyres/): tyres for track days compared by use, on independent tests", "",
              "## Help", "",
              "- [Support](https://trackyapp.eu/support/)", "- [Privacy Policy](https://trackyapp.eu/privacy/)", "- Contact: info@trackyapp.eu", ""]
    open(os.path.join(ROOT, "llms.txt"), "w").write("\n".join(lines))
    print("wrote llms.txt")


# ---------------------------------------------------------------- Invite links

def raw_write(rel, text):
    """A page that is not listed in the sitemap (invite page, not-found page)."""
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)
    print("wrote", rel, len(text))


def invite():
    """trackyapp.eu/i/<username> (owner, 19 December 2026: Bring a driver; spec claude/referral-spec.md).
    GitHub Pages has no per-driver pages: /i/<username> is answered by 404.html, which sends the visitor
    here as /i/?u=<username>&src=invite; on an iPhone with Tracky, iOS opens the app instead (applinks /i/*).
    No reward is offered to the invited driver (App Store and Google Play rules); the inviter's name is
    not looked up, only the @username in the link is shown."""
    body = f"""<div class="wrap page-head invite">
  <img class="invite-mark" src="/assets/icon-96.png" alt="Tracky logo" aria-hidden="true" width="64" height="64">
  <h1 data-invite-title>You're invited to Tracky</h1>
  <p class="lede">Lap timing, telemetry and video for track days. Free on iPhone and Android.</p>
  {store_badges("invite")}
  <p class="invite-note" data-invite-note hidden>On iPhone: when you create your account, add <b data-invite-name></b> as who invited you. On Android it is filled in for you.</p>
</div>"""
    raw_write("i/index.html", shell("invite", "You're invited to Tracky", "Lap timing, telemetry and video for track days. Free on iPhone and Android.",
                                    "/i/", body, js=("/assets/invite.js", "/assets/get.js"), head_extra='<meta name="robots" content="noindex">'))


def get_app():
    """trackyapp.eu/get/ (owner, 26 December 2026): where the ads lead. A phone goes on to its own store by
    itself (assets/get.js); a computer sees both buttons."""
    body = f"""<div class="wrap page-head invite">
  <img class="invite-mark" src="/assets/icon-96.png" alt="Tracky logo" aria-hidden="true" width="64" height="64">
  <h1>Get Tracky</h1>
  <p class="lede">Lap timing, telemetry and video for track days. Free on iPhone and Android.</p>
  {store_badges("get")}
</div>"""
    raw_write("get/index.html", shell("get", "Get Tracky, free on iPhone and Android", "Lap timing, telemetry and video for track days. Free on iPhone and Android.",
                                      "/get/", body, js=("/assets/get.js",), head_extra='<meta name="robots" content="noindex">'))


def not_found():
    body = """<div class="wrap page-head">
  <h1>This page isn't here</h1>
  <p class="lede">It may have moved. <a href="/">Go to the home page</a> or <a href="/guides/">read the guides</a>.</p>
</div>"""
    raw_write("404.html", shell("notfound", "Tracky: lap timing, telemetry and video for track days",
                                "Lap timing, telemetry and video for track days. Free on iPhone and Android.", "/", body,
                                js=("/assets/notfound.js",), head_extra='<meta name="robots" content="noindex">'))


# ---------------------------------------------------------------- Account

def account():
    body = part("account_body")
    write("account/index.html", shell("account", "Tracky – Your account", "Your Tracky account on the web: your profile, sessions, best laps, what you share, your cars and your choices.",
                                      "/account/", body, css=("/account/account.css",), js=("/account/config.js", "/account/tracky-file.js", "/account/telemetry.js", "/account/account.js"), dark=True))


def account_delete():
    write("account/delete/index.html", shell("privacy", "Tracky – Delete your account", "How to delete your Tracky account and the data kept with it.",
                                             "/account/delete/", part("account_delete_body"), body_extra="page-delete"))


if __name__ == "__main__":
    home(); guides(); circuits.build(sys.modules[__name__], ROOT, BUILD_DATE); gear(); tyres(); support(); press(); privacy(); account(); account_delete(); invite(); get_app(); not_found(); sitemap_and_llms()
