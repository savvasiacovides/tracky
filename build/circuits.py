"""Circuit guides: trackyapp.eu/circuits/ and one page per circuit (Growth, 21 December 2026).

Built by site.py with the same shell, dated publishing, sitemap and llms.txt as the guides. Data and sources live in
circuits_data.py. A circuit goes live on its publish date (Cyprus time); the hub appears with the first live circuit.
"""
import html
import os
import re

import circuits_data as D
import guide_art as A

e = html.escape


def live(build_date):
    return [c for c in D.CIRCUITS if c["publish"] <= build_date]


def km_line(c):
    """The longest published layout, for cards and covers."""
    return c["layouts"][0][1]


def cover_svg(c):
    """Tracky look: night panel, dotted ground, lime start line and chequered flag, the circuit's name, and the
    chequered strip every guide picture has. Text only, no outline (outlines need OpenStreetMap's attribution)."""
    W, H = A.W, A.H
    name = c["short"]
    size = 44 if len(name) <= 16 else 36 if len(name) <= 22 else 30
    flag = A._flag(500, 64, 92, 58, "", "c", checkered=True)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><pattern id="d" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1.3" fill="{A.HAIR}"/></pattern>
</defs>
<rect width="{W}" height="{H}" fill="{A.PANEL}"/>
<rect width="{W}" height="{H - 20}" fill="url(#d)"/>
{A._p("M40,232 C150,170 250,262 360,196 S560,150 600,214", w=8)}
<line x1="150" y1="176" x2="150" y2="252" stroke="{A.TEXT}" stroke-width="6" stroke-linecap="round"/>
{flag}
<text x="40" y="78" font-family="{A.FONT}" font-size="{size}" font-weight="700" fill="{A.TEXT}">{e(name)}</text>
<text x="40" y="114" font-family="{A.FONT}" font-size="22" fill="{A.LIME}">{e(c["country"])} · {e(km_line(c))}</text>
{A._checks(0, H - 20, W // 10, 2, 10)}
</svg>
"""


def write_covers(root, cs):
    folder = os.path.join(root, "assets", "circuits")
    os.makedirs(folder, exist_ok=True)
    for c in cs:
        with open(os.path.join(folder, c["slug"] + ".svg"), "w") as f:
            f.write(cover_svg(c))


def card(c, x, heading="h3", compact=False):
    """One circuit as a card, the same look as a guide card."""
    pub = c["publish"]
    summary = "" if compact else f'<p class="gcard-sum">{e(c["lede"])}</p>'
    return (f'<li class="gcard{" compact" if compact else ""}"><a href="/circuits/{c["slug"]}/">'
            f'<span class="gcard-cover"><img src="/assets/circuits/{c["slug"]}.svg" alt="" width="640" height="320" loading="lazy" decoding="async"></span>'
            f'<span class="gcard-body"><span class="gcard-meta"><span class="gcard-cat">{e(c["country"])}</span>'
            f'<span><time datetime="{pub}">{x.short_date(pub)}</time></span></span>'
            f'<{heading} class="gcard-title">{e(c["name"])}</{heading}>{summary}'
            f'<span class="gcard-go">Read the circuit guide {x.ARROW}</span></span></a></li>')


def timing_html(c):
    return (f"<p>Mount the phone where it can see the sky, open Tracky and press START before you go out. Tracky knows {e(c['short'])} "
            "and finds the start line by itself, then times every lap and sector and shows your gap to your best lap as you drive. "
            "On a layout it doesn't know, draw your own start, finish and sectors on the map.</p>"
            "<p>The phone's own GPS is enough to start. For timing to the hundredth, pair a Bluetooth GPS receiver such as RaceBox, "
            "and add an OBD reader to record the car's revs, throttle and speed. On iPhone, CarPlay shows your gap to your best lap on the car's own screen. "
            "After the session, Tracky shows your best lap, your ideal lap and the corner where you lose the most time.</p>"
            "<p>The organiser's rules on cameras, phones and devices in the car always come first.</p>")


def layouts_table(c):
    has_turns = any(t for _, _, t, _ in c["layouts"])
    has_note = any(n for _, _, _, n in c["layouts"])
    head = "<tr><th>Layout</th><th>Length</th>" + ("<th>Turns</th>" if has_turns else "") + ("<th>Note</th>" if has_note else "") + "</tr>"
    rows = "".join(f"<tr><td>{e(n)}</td><td>{e(l)}</td>" + (f"<td>{e(t)}</td>" if has_turns else "") + (f"<td>{e(no)}</td>" if has_note else "") + "</tr>"
                   for n, l, t, no in c["layouts"])
    note = f'<p>{e(c["layouts_note"])}</p>' if c.get("layouts_note") else ""
    return f"<table><thead>{head}</thead><tbody>{rows}</tbody></table>{note}<p class=\"fine\">Lengths and turns as the circuit publishes them.</p>"


def nearby_html(c, live_slugs):
    items = []
    for name, km, slug in c["nearby"]:
        label = f'<a href="/circuits/{slug}/">{e(name)}</a>' if slug and slug in live_slugs else e(name)
        items.append(f"<li>{label}: about {km} km away in a straight line</li>")
    return "<ul>" + "".join(items) + "</ul><p class=\"fine\">From the positions in Tracky's circuit catalogue (Wikidata).</p>"


def page(c, x, cs):
    live_slugs = {o["slug"] for o in cs}
    path = f"/circuits/{c['slug']}/"
    sections = [("layouts", "Layouts and lengths", layouts_table(c))]
    if c.get("ours"):
        sections.append(("our-laps", "Our own laps here", c["ours"]))
    sections += [("track-days", f"Track days at {c['short']}", c["trackdays"]),
                 ("noise", "Noise limit", c["noise"]),
                 ("lap-timing", "How to time your laps here with Tracky", timing_html(c)),
                 ("nearby", "Circuits nearby", nearby_html(c, live_slugs))]
    body = "".join(f'<h2 id="{i}">{e(t)}</h2>{h}' for i, t, h in sections)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in c["faqs"])
    src_html = '<ul class="sources">' + "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in c["sources"]) + "</ul>"
    heads = [(i, t) for i, t, _ in sections] + [("faq", "Questions"), ("sources", "Sources")]
    toc = "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in heads)
    others = [o for o in cs if o["slug"] != c["slug"]]
    others.sort(key=lambda o: (o["country"] != c["country"], o["publish"]), reverse=False)
    more = "".join(card(o, x, compact=True) for o in others[:4])
    more_html = f'<h2 id="more" class="more-h">More circuit guides</h2><ul class="gcards compact">{more}</ul>' if more else ""
    when = f"Published {x.long_date(c['publish'])}"
    html_page = f"""<div class="wrap page-head guide-page-head">
  <p class="crumbs"><a href="/circuits/">Circuit guides</a> › <a href="/circuits/#{_cc(c)}">{e(c['country'])}</a></p>
  <h1>{e(c['name'])}</h1><p class="lede">{e(c['lede'])}</p>
  <p class="updated">{when}. By the Tracky team. Circuit's own site: <a href="{e(c['official'])}" rel="noopener" target="_blank">{e(_host(c['official']))}</a></p>
</div>
<div class="wrap prose-grid"><aside aria-label="On this page"><ul>{toc}</ul></aside><article class="prose">
<p class="disclose">Where: {e(c['place'])}, {e(c['country'])}. The circuit's figures and rules come from its own website (see Sources); the circuit's and the organiser's rules on the day come first.</p>
{body}
<h2 id="faq">Questions</h2>
{faq_html}
<h2 id="sources">Sources</h2>{src_html}
<div class="guide-get">
  <h2>Get Tracky</h2>
  <p>A free lap timer and telemetry app for track days, on iPhone and Android.</p>
  {x.store_badges("circuit-" + c['slug'])}
</div>
<p class="safety">Track driving has risks. The organiser's and the circuit's own rules always come first, and they can change after this page was written.</p>
{more_html}
</article></div>"""
    place = {"@type": "SportsActivityLocation", "@id": "https://trackyapp.eu" + path + "#circuit", "name": c["name"],
             "url": c["official"], "sameAs": [c["official"]], "address": {"@type": "PostalAddress", "addressCountry": c["country"]},
             "geo": {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lon"]}}
    art = {"@type": "Article", "@id": "https://trackyapp.eu" + path + "#article", "headline": f"{c['name']}: layouts, track days and lap timing",
           "description": c["desc"], "datePublished": c["publish"], "dateModified": c.get("updated", c["publish"]), "inLanguage": "en",
           "about": {"@id": place["@id"]}, "author": {"@id": "https://trackyapp.eu/#org"}, "publisher": {"@id": "https://trackyapp.eu/#org"},
           "mainEntityOfPage": "https://trackyapp.eu" + path, "image": f"https://trackyapp.eu/assets/circuits/{c['slug']}.svg",
           "keywords": ", ".join(c["keywords"]), "citation": [u for _, u in c["sources"]]}
    ld = [art, place,
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faqs"]]},
          x.crumbs([("Tracky", "/"), ("Circuit guides", "/circuits/"), (c["name"], path)]), x.ORG]
    title = f"{c['name']} track days: layouts, lengths, noise and lap timing | Tracky"
    if len(title) > 95:
        title = f"{c['short']} track days: layouts, lengths, noise and lap timing | Tracky"
    x.write(path.strip("/") + "/index.html", x.shell("circuits", title, c["desc"], path, html_page, ld=ld, og_type="article"),
            lastmod=c.get("updated", c["publish"]))


def _cc(c):
    return dict(D.COUNTRIES).get(c["country"], "all")


def _host(u):
    return re.sub(r"^https?://(www\.)?", "", u).strip("/")


def hub(x, cs):
    blocks, jumps = [], []
    for country, code in D.COUNTRIES:
        here = sorted([c for c in cs if c["country"] == country], key=lambda c: c["name"])
        if not here:
            continue
        jumps.append(f'<li><a href="#{code}">{e(country)}<span>{len(here)}</span></a></li>')
        items = "".join(card(c, x) for c in here)
        blocks.append(f'<section class="guide-cat" id="{code}"><div class="cat-head"><h2>{e(country)}</h2>'
                      f'<span class="cat-count">{len(here)} circuit{"s" if len(here) != 1 else ""}</span></div><ul class="gcards">{items}</ul></section>')
    newest = max(c.get("updated", c["publish"]) for c in cs)
    page_html = f"""<div class="wrap page-head"><h1>Circuit guides</h1>
  <p class="lede">Layouts and lengths, how track days work, noise limits and how to time your laps, circuit by circuit. Every figure comes from the circuit's own website, with the sources on each page. New circuits are added every week.</p>
  <ul class="cat-jump">{"".join(jumps)}</ul></div>
<div class="wrap">{"".join(blocks)}
<p class="safety">Track driving has risks. The organiser's and the circuit's own rules always come first.</p></div>"""
    ld = [{"@type": "CollectionPage", "@id": "https://trackyapp.eu/circuits/#page", "name": "Circuit guides", "url": "https://trackyapp.eu/circuits/",
           "dateModified": newest, "hasPart": [{"@id": f"https://trackyapp.eu/circuits/{c['slug']}/#article"} for c in cs],
           "publisher": {"@id": "https://trackyapp.eu/#org"}},
          x.crumbs([("Tracky", "/"), ("Circuit guides", "/circuits/")]), x.ORG]
    x.write("circuits/index.html", x.shell("circuits", "Circuit guides: track days, layouts, lengths and noise limits | Tracky",
                                          "Circuit guides for track days: layouts and lengths, how track days work, noise limits and lap timing, from each circuit's own website.",
                                          "/circuits/", page_html, ld=ld), lastmod=newest)


def build(x, root, build_date):
    cs = live(build_date)
    if not cs:
        return []
    write_covers(root, cs)
    hub(x, cs)
    for c in cs:
        page(c, x, cs)
    return cs


def llms_lines(cs):
    if not cs:
        return []
    return (["## Circuit guides", "", "- [All circuit guides](https://trackyapp.eu/circuits/): layouts, track days, noise limits and lap timing"]
            + [f"- [{c['name']}](https://trackyapp.eu/circuits/{c['slug']}/): {c['desc']}" for c in cs] + [""])
