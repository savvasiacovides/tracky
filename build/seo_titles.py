"""Search titles (the <title> tag) for pages whose on-page heading is longer.

Bing asks for titles of about 65 characters and Google shows about 60, so every
<title> stays at 65 characters or fewer, " | Tracky" included. The page's own
heading (h1) and the article headline in the structured data keep the full wording.
"""

LIMIT = 65
SUFFIX = " | Tracky"

HOME = "Tracky: the lap timer and telemetry app for track days"
GUIDES_HUB = "Track day guides: driving, car prep and telemetry" + SUFFIX
CIRCUITS_HUB = "Circuit guides: track days, layouts and noise limits" + SUFFIX

GUIDES = {
    "first-track-day": "Your first track day: a beginner's guide to HPDE",
    "track-day-checklist": "Track day checklist: car prep and what to bring",
    "racing-line": "The racing line: braking point, turn-in, apex, exit",
    "trail-braking": "Trail braking explained and how to learn it",
    "lap-timer": "Lap timer apps and GPS lap timers: how they work",
    "how-to-read-telemetry": "How to read telemetry: speed traces and braking",
    "underrated-track-day-mods": "Underrated track day mods (and ones to skip)",
    "how-we-test-equipment": "How we test track day GPS, OBD readers and cameras",
    "racebox-mini-tested": "RaceBox Mini tested: 25 Hz GPS on track and road",
    "track-day-flags": "Track day flags explained: what each flag means",
    "how-to-get-faster-on-track": "How to get faster on track: 10 habits",
    "obdlink-mx-plus-tested": "OBDLink\u00ae MX+\u2122 tested: how fast car data comes in",
    "brake-fluid-track-days": "Brake fluid for track days: DOT 4, DOT 5.1, bleeding",
    "track-day-tyre-pressures": "Track day tyre pressures: hot vs cold",
    "track-day-etiquette": "Track day etiquette and overtaking rules",
    "phone-lap-timer-mount-heat": "Your phone as a lap timer: mount, heat, battery",
    "track-day-helmets": "Track day helmets: Snell SA2025, FIA 8859, ECE 22.06",
    "understeer-oversteer": "Understeer and oversteer: causes and what to do",
    "how-to-choose-a-lap-timer-app": "How to choose a lap timer app for track days",
    "learn-a-new-track": "How to learn a new track fast",
}


def guide(g):
    """The <title> of a guide: its short search title, or its full title when that fits."""
    full = g["title"] + SUFFIX
    if len(full) <= LIMIT:
        return full
    return GUIDES.get(g["slug"], g["title"]) + SUFFIX


def circuit(c):
    """The <title> of a circuit page: the circuit's name, then its short name if the name is too long."""
    for name in (c["name"], c.get("short", c["name"])):
        for tail in (" track days: layouts and lap timing", " track days and lap timing", " track days"):
            title = name + tail + SUFFIX
            if len(title) <= LIMIT:
                return title
    return c.get("short", c["name"]) + SUFFIX


def check(title, where):
    if len(title) > LIMIT:
        raise SystemExit(f"<title> over {LIMIT} characters ({len(title)}) on {where}: {title}")
    return title
