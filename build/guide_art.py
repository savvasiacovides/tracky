"""Cover art for the track day guides (owner, 20 December 2026: guides must read as posts and look like Tracky).

Each guide gets its own circuit, drawn from its slug so it never changes between builds: the app icon's lime
track line on the night blue, a chequered start/finish line across it and a chequered finish strip along the
bottom. Plain SVG files under /assets/guides/, no text, no fonts, no scripts.
"""
import hashlib
import math
import os
import random

W, H = 640, 320
NIGHT, PANEL, HAIR, TEXT, LIME = "#060d1a", "#0d1729", "#1d2a40", "#f2f5f8", "#d3fa6a"


def _points(slug):
    """A circuit-like closed loop: points around a centre at varying distances, so it never crosses itself."""
    rnd = random.Random(int(hashlib.sha256(slug.encode()).hexdigest()[:12], 16))
    n = rnd.randint(9, 12)
    cx, cy, rx, ry = W * 0.5, H * 0.45, W * 0.40, H * 0.36
    pts = []
    for i in range(n):
        a = 2 * math.pi * (i + rnd.uniform(-0.22, 0.22)) / n
        r = rnd.uniform(0.45, 1.0) if i % 2 else rnd.uniform(0.84, 1.0)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    pts.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    return pts


def _path(pts):
    """Closed Catmull-Rom spline through the points, as cubic Béziers."""
    n = len(pts)
    d = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return " ".join(d) + "Z"


def _start_line(pts):
    """A small chequered block across the track at the first point, square to the direction of travel."""
    (x0, y0), (x1, y1) = pts[-1], pts[1]
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    x, y = pts[0]
    cells = []
    s = 6
    for row in range(2):
        for col in range(6):
            fill = TEXT if (row + col) % 2 == 0 else NIGHT
            cells.append(f'<rect x="{-s + row * s}" y="{-3 * s + col * s}" width="{s}" height="{s}" fill="{fill}"/>')
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})">{"".join(cells)}</g>'


def cover_svg(slug):
    pts = _points(slug)
    d = _path(pts)
    strip = []
    s = 10
    for col in range(W // s):
        for row in range(2):
            if (row + col) % 2 == 0:
                strip.append(f'<rect x="{col * s}" y="{H - 2 * s + row * s}" width="{s}" height="{s}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><pattern id="d" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1.3" fill="{HAIR}"/></pattern></defs>
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect width="{W}" height="{H - 20}" fill="url(#d)"/>
<path d="{d}" fill="none" stroke="{NIGHT}" stroke-width="22" stroke-linejoin="round"/>
<path d="{d}" fill="none" stroke="{HAIR}" stroke-width="18" stroke-linejoin="round"/>
<path d="{d}" fill="none" stroke="{LIME}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
{_start_line(pts)}
<rect y="{H - 2 * s}" width="{W}" height="{2 * s}" fill="{NIGHT}"/>
<g fill="{TEXT}">{"".join(strip)}</g>
</svg>
"""


def write_covers(root, slugs):
    folder = os.path.join(root, "assets", "guides")
    os.makedirs(folder, exist_ok=True)
    for slug in slugs:
        with open(os.path.join(folder, slug + ".svg"), "w") as f:
            f.write(cover_svg(slug))
