"""Pictures for the track day guides (owner, 20 December 2026: "the pictures need to be relevant to the subject").

Each guide has a drawing of what it is about, in Tracky's colours: the app icon's lime line on the night blue,
white for the second thing, timing and flag colours only where they mean something, and a chequered finish
strip along the bottom of every picture. Plain SVG files under /assets/guides/, no scripts; a guide without its
own drawing takes its category's.
"""
import math
import os

W, H = 640, 320
NIGHT, PANEL, HAIR, TEXT, MUTED, LIME = "#060d1a", "#0d1729", "#1d2a40", "#f2f5f8", "#93a0b4", "#d3fa6a"
PURPLE, GREEN, AMBER, RED, BLUE = "#a77bff", "#3fd17a", "#e0a800", "#d8463c", "#4a8bff"
FONT = "Arial, Helvetica, sans-serif"


def _p(d, stroke=LIME, w=6, fill="none", extra="", cap="round"):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" {extra}/>'


def _c(cx, cy, r, stroke=TEXT, w=4, fill="none", extra=""):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def _r(x, y, w, h, rx=0, stroke=TEXT, sw=4, fill="none", extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def _checks(x, y, cols, rows, s, light=TEXT, dark=NIGHT):
    out = [f'<rect x="{x}" y="{y}" width="{cols * s}" height="{rows * s}" fill="{dark}"/>']
    for r in range(rows):
        for c in range(cols):
            if (r + c) % 2 == 0:
                out.append(f'<rect x="{x + c * s}" y="{y + r * s}" width="{s}" height="{s}" fill="{light}"/>')
    return "".join(out)


def _flag(x, y, w, h, fill, uid, checkered=False):
    """A flag waving from a pole whose top is at (x, y)."""
    shape = (f"M{x + 2},{y + 2} C{x + w * .35},{y - 10} {x + w * .65},{y + 14} {x + w},{y + 2} L{x + w},{y + h} "
             f"C{x + w * .65},{y + h + 12} {x + w * .35},{y + h - 12} {x + 2},{y + h} Z")
    pole = _p(f"M{x},{y - 6} L{x},{y + h + 110}", TEXT, 4)
    if checkered:
        body = (f'<clipPath id="f{uid}"><path d="{shape}"/></clipPath>'
                f'<g clip-path="url(#f{uid})">{_checks(x, y - 12, int(w / 12) + 2, int((h + 24) / 12) + 1, 12)}</g>')
        return pole + body + _p(shape, LIME, 2)
    return pole + f'<path d="{shape}" fill="{fill}"/>'


def _helmet(dx=0, dy=0, k=1.0):
    def t(x, y):
        return f"{dx + x * k:.1f},{dy + y * k:.1f}"
    shell = (f"M{t(180, 200)} C{t(172, 130)} {t(210, 78)} {t(275, 74)} C{t(330, 70)} {t(372, 104)} {t(380, 150)} "
             f"L{t(384, 186)} C{t(385, 198)} {t(376, 206)} {t(364, 206)} L{t(300, 206)} C{t(292, 206)} {t(288, 200)} {t(286, 194)} "
             f"L{t(280, 182)} L{t(196, 206)} C{t(188, 208)} {t(181, 205)} {t(180, 200)} Z")
    visor = (f"M{t(262, 118)} C{t(300, 112)} {t(350, 114)} {t(372, 128)} L{t(376, 160)} C{t(340, 156)} {t(300, 158)} {t(262, 164)} "
             f"C{t(252, 160)} {t(250, 124)} {t(262, 118)} Z")
    stripe = f"M{t(196, 168)} C{t(214, 120)} {t(240, 96)} {t(282, 88)}"
    return _p(shell, TEXT, 5, PANEL) + _p(visor, LIME, 5, NIGHT) + _p(stripe, LIME, 4)


def _car(cx, cy, colour, angle=0):
    """A car seen from above, nose to the right."""
    body = _r(-46, -22, 92, 44, 14, colour, 4, PANEL)
    glass = _r(4, -15, 18, 30, 5, colour, 3)
    rear = _r(-30, -14, 12, 28, 4, colour, 2)
    return f'<g transform="translate({cx},{cy}) rotate({angle})">{body}{glass}{rear}</g>'


def _arrow_head(x, y, angle_deg, colour=LIME, size=14):
    a = math.radians(angle_deg)
    p1 = (x - size * math.cos(a - 0.5), y - size * math.sin(a - 0.5))
    p2 = (x - size * math.cos(a + 0.5), y - size * math.sin(a + 0.5))
    return _p(f"M{p1[0]:.1f},{p1[1]:.1f} L{x},{y} L{p2[0]:.1f},{p2[1]:.1f}", colour, 5)


def _corner_track():
    """A left-hand corner: a straight to the right, an arc of radius 150, a straight up. Track 76 wide."""
    d = "M30,245 L330,245 A150,150 0 0 0 480,95 L480,-10"
    return _p(d, TEXT, 84, cap="butt") + _p(d, HAIR, 76, cap="butt")


def _kerb(r, a0, a1, cx=330, cy=95):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    d = f"M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{TEXT}" stroke-width="10"/>'
            f'<path d="{d}" fill="none" stroke="{LIME}" stroke-width="10" stroke-dasharray="12 12"/>')


# ------------------------------------------------------------------ the drawings

def first_track_day():
    return _helmet(-40, 10) + _flag(450, 80, 120, 72, None, "a", checkered=True)


def checklist():
    out = [_r(200, 46, 190, 236, 14, TEXT, 4, PANEL), _r(255, 32, 80, 28, 8, LIME, 0, LIME)]
    for i, y in enumerate([104, 148, 192, 236]):
        out.append(_r(226, y - 13, 26, 26, 6, MUTED, 3))
        if i < 3:
            out.append(_p(f"M231,{y} L238,{y + 8} L250,{y - 9}", LIME, 5))
        out.append(_p(f"M268,{y} L{360 - (i % 2) * 30},{y}", TEXT, 4, extra='opacity="0.7"'))
    out += [_c(505, 160, 74, TEXT, 18), _c(505, 160, 40, LIME, 5)]
    for k in range(5):
        a = math.radians(k * 72 - 90)
        out.append(_p(f"M{505 + 12 * math.cos(a):.1f},{160 + 12 * math.sin(a):.1f} L{505 + 38 * math.cos(a):.1f},{160 + 38 * math.sin(a):.1f}", LIME, 4))
    return "".join(out)


def racing_line():
    line = "M40,280 L230,280 C320,280 385,212 412,178 C440,140 515,112 515,-10"
    marks = (_p("M220,232 L220,290", TEXT, 4) + _c(260, 280, 8, TEXT, 0, TEXT) +
             _c(412, 178, 12, NIGHT, 5, LIME) + _c(515, 60, 8, TEXT, 0, TEXT))
    return _corner_track() + _kerb(106, 65, 25) + _p(line, LIME, 6) + marks


def trail_braking():
    grid = "".join(_p(f"M70,{y} L590,{y}", HAIR, 2) for y in (90, 150, 210))
    brake = "M70,250 L118,250 C130,250 126,82 150,82 L230,82 C300,82 360,236 430,250 L590,250"
    steer = "M70,250 L250,250 C320,250 380,120 450,120 L590,120"
    shade = (f'<clipPath id="tb"><rect x="250" y="60" width="180" height="200"/></clipPath>'
             f'<path d="{brake} L590,250 L70,250 Z" fill="{LIME}" opacity="0.16" clip-path="url(#tb)"/>')
    return (grid + _p("M70,250 L590,250", MUTED, 3) + _p("M250,60 L250,250", MUTED, 2, extra='stroke-dasharray="6 8"') +
            shade + _p(steer, TEXT, 4) + _p(brake, LIME, 6))


def lap_timer():
    out = [_c(230, 165, 92, TEXT, 6, PANEL), _r(216, 54, 28, 22, 6, TEXT, 0, TEXT), _p("M300,96 L318,78", TEXT, 6)]
    for k in range(12):
        a = math.radians(k * 30)
        r0 = 72 if k % 3 else 64
        out.append(_p(f"M{230 + r0 * math.cos(a):.1f},{165 + r0 * math.sin(a):.1f} L{230 + 82 * math.cos(a):.1f},{165 + 82 * math.sin(a):.1f}", MUTED, 3))
    out += [_p("M230,165 L282,112", LIME, 6), _c(230, 165, 8, LIME, 0, LIME)]
    out.append(f'<g transform="translate(470,74) rotate(-30)">{_r(-14, -10, 28, 20, 4, TEXT, 4, PANEL)}'
               f'{_r(-58, -8, 38, 16, 2, LIME, 3)}{_r(20, -8, 38, 16, 2, LIME, 3)}</g>')
    for k, r in enumerate((26, 44, 62)):
        out.append(f'<path d="M{448 - r * 0.7:.1f},{104 + r * 0.2:.1f} A{r},{r} 0 0 0 {446 + r * 0.25:.1f},{100 + r * 0.75:.1f}" '
                   f'fill="none" stroke="{LIME}" stroke-width="4" stroke-linecap="round" opacity="{1 - k * 0.25}"/>')
    for k in range(9):
        t = k / 8
        out.append(_c(380 + 220 * t, 270 - 70 * math.sin(t * math.pi), 5, LIME, 0, LIME))
    out.append(_checks(470, 196, 2, 5, 8))
    return "".join(out)


def telemetry():
    grid = "".join(_p(f"M50,{y} L590,{y}", HAIR, 2) for y in (80, 140, 200, 260))
    lap_a = ("M50,92 C120,86 150,80 170,86 C190,160 205,200 230,200 C255,200 270,120 330,102 C380,92 400,94 420,102 "
             "C440,180 455,214 475,214 C495,214 510,140 590,112")
    lap_b = ("M50,95 C120,90 165,84 186,90 C204,172 214,214 240,214 C264,214 282,132 336,110 C380,98 400,98 425,106 "
             "C442,184 458,220 478,220 C498,220 515,150 590,118")
    return (grid + f'<rect x="160" y="64" width="100" height="200" fill="{LIME}" opacity="0.10"/>' +
            _p(lap_b, TEXT, 4, extra='stroke-dasharray="10 9" opacity="0.85"') + _p(lap_a, LIME, 6))


def mods():
    out = [_c(270, 158, 112, TEXT, 5, PANEL), _c(270, 158, 46, LIME, 5)]
    for k in range(5):
        a = math.radians(k * 72 - 90)
        out.append(_c(270 + 26 * math.cos(a), 158 + 26 * math.sin(a), 6, LIME, 3))
    for k in range(18):
        a = math.radians(k * 20)
        out.append(_c(270 + 80 * math.cos(a), 158 + 80 * math.sin(a), 4, MUTED, 0, MUTED))
    a0, a1 = math.radians(-70), math.radians(5)
    pts = [(270 + 98 * math.cos(a0), 158 + 98 * math.sin(a0)), (270 + 126 * math.cos(a0), 158 + 126 * math.sin(a0)),
           (270 + 126 * math.cos(a1), 158 + 126 * math.sin(a1)), (270 + 98 * math.cos(a1), 158 + 98 * math.sin(a1))]
    caliper = (f"M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f} A126,126 0 0 1 {pts[2][0]:.1f},{pts[2][1]:.1f} "
               f"L{pts[3][0]:.1f},{pts[3][1]:.1f} A98,98 0 0 0 {pts[0][0]:.1f},{pts[0][1]:.1f} Z")
    out.append(_p(caliper, LIME, 3, LIME))
    out.append(_p("M500,90 C470,140 456,166 456,190 C456,216 476,236 500,236 C524,236 544,216 544,190 C544,166 530,140 500,90 Z", TEXT, 5, PANEL))
    out.append(_p("M500,150 C486,174 480,186 480,196 C480,208 489,216 500,216 C511,216 520,208 520,196 C520,186 514,174 500,150 Z", LIME, 0, LIME))
    return "".join(out)


def _gps_puck(x, y, w=120, h=78):
    return _r(x, y, w, h, 22, TEXT, 5, PANEL) + _c(x + w - 24, y + 22, 6, LIME, 0, LIME) + _p(f"M{x + 22},{y + h - 22} L{x + w / 2},{y + h - 22}", MUTED, 4)


def _obd_dongle(x, y):
    plug = f"M{x},{y} L{x + 70},{y} L{x + 62},{y + 34} L{x + 8},{y + 34} Z"
    pins = "".join(_c(x + 14 + i * 7, y + 12, 2, MUTED, 0, MUTED) + _c(x + 18 + i * 6, y + 24, 2, MUTED, 0, MUTED) for i in range(7))
    return _p(plug, TEXT, 4, PANEL) + pins + _r(x + 6, y + 34, 58, 56, 12, TEXT, 4, PANEL) + _c(x + 35, y + 72, 6, LIME, 0, LIME)


def _camera(x, y):
    return (_r(x, y, 104, 74, 16, TEXT, 5, PANEL) + _c(x + 66, y + 37, 22, LIME, 5) + _c(x + 66, y + 37, 8, LIME, 0, LIME) +
            _r(x + 12, y - 8, 22, 8, 3, TEXT, 0, TEXT))


def _heart(cx, cy, s=1.0, colour=RED):
    d = (f"M{cx},{cy + 30 * s} C{cx - 50 * s},{cy - 4 * s} {cx - 36 * s},{cy - 44 * s} {cx},{cy - 22 * s} "
         f"C{cx + 36 * s},{cy - 44 * s} {cx + 50 * s},{cy - 4 * s} {cx},{cy + 30 * s} Z")
    return _p(d, colour, 5, PANEL)


def _phone(x, y, w=110, h=200):
    return _r(x, y, w, h, 18, TEXT, 5, NIGHT) + _r(x + w / 2 - 16, y + 10, 32, 6, 3, MUTED, 0, MUTED)


def equipment():
    out = [_phone(265, 60)]
    for i, (hh, c) in enumerate([(60, LIME), (90, LIME), (40, TEXT)]):
        out.append(_r(283 + i * 26, 230 - hh, 18, hh, 4, c, 0, c))
    links = [(160, 110, 265, 120), (160, 230, 265, 210), (480, 110, 375, 120), (480, 230, 375, 210)]
    out += [_p(f"M{a},{b} L{c},{d}", LIME, 3, extra='stroke-dasharray="4 10"') for a, b, c, d in links]
    out += [_gps_puck(40, 72), _obd_dongle(80, 170), _camera(490, 72), _heart(545, 222, 0.9, RED)]
    return "".join(out)


def gps_receiver_tested():
    out = [_gps_puck(70, 120, 170, 104)]
    for k, r in enumerate((34, 56, 78)):
        out.append(f'<path d="M{155 - r * 0.8:.1f},{110 - r * 0.25:.1f} A{r},{r} 0 0 1 {155 + r * 0.8:.1f},{110 - r * 0.25:.1f}" '
                   f'fill="none" stroke="{LIME}" stroke-width="5" stroke-linecap="round" opacity="{1 - k * 0.25}"/>')
    for k in range(26):
        t = k / 25
        out.append(_c(300 + 290 * t, 150 - 46 * math.sin(t * math.pi), 4.5, LIME, 0, LIME))
    for k in range(5):
        t = k / 4
        out.append(_c(300 + 290 * t, 236 - 46 * math.sin(t * math.pi), 7, TEXT, 0, TEXT))
    return "".join(out)


def flags():
    specs = [(GREEN, False), (AMBER, False), (RED, False), (BLUE, False), (None, True)]
    return "".join(_flag(64 + i * 112, 70 + (i % 2) * 16, 84, 58, colour, f"g{i}", checkered=chequered)
                   for i, (colour, chequered) in enumerate(specs))


def get_faster():
    out = []
    lengths = [300, 270, 252, 236, 226]
    for i, length in enumerate(lengths):
        y = 64 + i * 40
        colour = PURPLE if i == len(lengths) - 1 else (GREEN if i > 0 else MUTED)
        out.append(_r(80, y, length, 24, 6, colour, 0, colour, extra='opacity="0.9"'))
    out.append(_p("M392,76 C420,120 440,170 470,250", LIME, 5, extra='stroke-dasharray="2 12"'))
    out.append(_arrow_head(470, 250, 70))
    out += [_c(530, 120, 52, TEXT, 5, PANEL), _r(520, 56, 20, 14, 4, TEXT, 0, TEXT), _p("M530,120 L556,92", LIME, 5)]
    return "".join(out)


def obd_tested():
    out = [_obd_dongle(80, 90), _p("M150,140 L210,140", LIME, 4, extra='stroke-dasharray="3 9"')]
    for i in range(16):
        tall = i % 5 == 0
        h = 140 if tall else 30 + 90 * abs(math.sin(i * 0.9))
        colour = TEXT if tall else LIME
        out.append(_r(232 + i * 22, round(236 - h, 1), 12, round(h, 1), 4, colour, 0, colour))
    out.append(_p("M224,236 L590,236", MUTED, 3))
    return "".join(out)


def brake_fluid():
    out = [_p("M230,50 C180,130 150,178 150,214 C150,262 186,290 230,290 C274,290 310,262 310,214 C310,178 280,130 230,50 Z", LIME, 6, PANEL)]
    out += [_c(214, 230, 10, LIME, 3), _c(246, 206, 7, LIME, 3), _c(232, 254, 5, LIME, 3), _c(258, 240, 4, LIME, 3)]
    out += [_r(440, 50, 40, 190, 20, TEXT, 5, PANEL), _c(460, 254, 30, TEXT, 5, PANEL), _c(460, 254, 20, RED, 0, RED),
            _r(452, 92, 16, 160, 8, RED, 0, RED)]
    out += [_p(f"M410,{90 + k * 40} L426,{90 + k * 40}", MUTED, 3) for k in range(4)]
    for k in range(3):
        x = 528 + k * 24
        out.append(_p(f"M{x},230 C{x - 10},210 {x + 10},196 {x},176 C{x - 10},156 {x + 10},142 {x},122", AMBER, 4))
    return "".join(out)


def tyre_pressures():
    out = [_c(230, 160, 112, TEXT, 26, NIGHT), _c(230, 160, 72, LIME, 5, PANEL), _c(230, 160, 14, LIME, 0, LIME)]
    for k in range(5):
        a = math.radians(k * 72 - 90)
        out.append(_p(f"M{230 + 18 * math.cos(a):.1f},{160 + 18 * math.sin(a):.1f} L{230 + 66 * math.cos(a):.1f},{160 + 66 * math.sin(a):.1f}", LIME, 6))
    out += [_p("M290,214 L304,230", TEXT, 6), _p("M304,230 C360,272 400,250 430,214", MUTED, 5), _c(486, 150, 72, TEXT, 6, PANEL)]
    for k in range(9):
        a = math.radians(150 + k * 30)
        out.append(_p(f"M{486 + 54 * math.cos(a):.1f},{150 + 54 * math.sin(a):.1f} L{486 + 64 * math.cos(a):.1f},{150 + 64 * math.sin(a):.1f}", MUTED, 3))
    out += [_p("M486,150 L530,112", LIME, 6), _c(486, 150, 8, LIME, 0, LIME)]
    return "".join(out)


def etiquette():
    band = _p("M-10,160 L650,160", TEXT, 150, cap="butt") + _p("M-10,160 L650,160", HAIR, 142, cap="butt")
    lanes = _p("M20,160 L620,160", MUTED, 3, extra='stroke-dasharray="20 22"')
    return (band + lanes + _car(220, 196, TEXT) + _car(390, 124, LIME) +
            _p("M120,124 L330,124", LIME, 4, extra='stroke-dasharray="4 10"') +
            _p("M240,172 L262,140", TEXT, 5) + _arrow_head(262, 140, -55, TEXT, 12))


def phone_mount():
    out = [_p("M40,60 C200,30 440,30 600,60", MUTED, 4), _r(250, 68, 140, 76, 18, TEXT, 5, PANEL),
           _r(270, 86, 100, 40, 6, LIME, 0, LIME, extra='opacity="0.85"'), _r(300, 52, 40, 20, 6, TEXT, 4, PANEL),
           _p("M320,52 L320,44", TEXT, 6), _c(530, 200, 36, AMBER, 0, AMBER)]
    for k in range(8):
        a = math.radians(k * 45)
        out.append(_p(f"M{530 + 48 * math.cos(a):.1f},{200 + 48 * math.sin(a):.1f} L{530 + 64 * math.cos(a):.1f},{200 + 64 * math.sin(a):.1f}", AMBER, 5))
    for k in range(3):
        x = 260 + k * 50
        out.append(_p(f"M{x},270 C{x - 12},248 {x + 12},232 {x},208 C{x - 12},186 {x + 12},172 {x},160", AMBER, 4, extra='opacity="0.8"'))
    return "".join(out)


def helmets():
    return _helmet(-60, 10, 1.05) + _c(500, 150, 62, LIME, 6, PANEL) + _p("M472,150 L492,172 L530,128", LIME, 8)


def understeer_oversteer():
    neutral = "M40,280 L230,280 C320,280 385,212 412,178 C440,140 515,112 515,-10"
    under = "M230,280 C320,280 400,240 470,200 C520,170 540,150 545,120"
    over = "M230,280 C320,280 370,220 390,190 C400,170 400,150 398,120"
    return (_corner_track() + _kerb(106, 65, 25) + _p(neutral, LIME, 6) +
            _p(under, TEXT, 4, extra='stroke-dasharray="10 9"') + _p(over, AMBER, 4, extra='stroke-dasharray="10 9"') +
            _car(545, 112, TEXT, -40) + _car(398, 112, AMBER, -140))


def learn_a_track():
    track = "M110,230 L330,230 C380,230 400,200 380,170 C360,140 400,110 450,110 L520,110 C560,110 570,70 530,60 L180,60 C130,60 110,90 110,130 Z"
    out = [_p(track, TEXT, 18, NIGHT), _p(track, HAIR, 10)]
    for i, (x, y) in enumerate([(372, 216), (392, 150), (548, 90), (300, 60), (118, 110)], 1):
        out.append(_c(x, y, 16, LIME, 4, NIGHT))
        out.append(f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="17" fill="{LIME}">{i}</text>')
    out.append(_checks(200, 216, 2, 4, 7))
    for x, y in ((300, 262), (420, 262)):
        out.append(_p(f"M{x - 10},{y + 12} L{x},{y - 12} L{x + 10},{y + 12} Z", AMBER, 3, AMBER))
    out.append(_p("M560,190 C560,170 584,170 584,190 C584,206 572,214 572,230 C572,214 560,206 560,190 Z", LIME, 4, PANEL))
    out.append(_c(572, 189, 5, LIME, 0, LIME))
    return "".join(out)


def compared():
    """Two phones side by side, each with its lap on the screen."""
    out = [_phone(150, 60), _phone(380, 60)]
    for x, c in ((150, LIME), (380, TEXT)):
        out += [_p(f"M{x + 22},{150} C{x + 26},{104} {x + 62},{96} {x + 84},{118} C{x + 100},{136} {x + 70},{150} {x + 78},{172} C{x + 82},{196} {x + 30},{200} {x + 22},{150} Z", c, 4),
                _p(f"M{x + 24},{222} L{x + 86},{222}", c, 5)]
    out.append(_p("M296,130 L344,130 M330,116 L344,130 L330,144 M344,178 L296,178 M310,164 L296,178 L310,192", MUTED, 5))
    return "".join(out)


ART = {
    "how-to-choose-a-lap-timer-app": lap_timer,
    "first-track-day": first_track_day,
    "track-day-checklist": checklist,
    "racing-line": racing_line,
    "trail-braking": trail_braking,
    "lap-timer": lap_timer,
    "how-to-read-telemetry": telemetry,
    "underrated-track-day-mods": mods,
    "how-we-test-equipment": equipment,
    "racebox-mini-tested": gps_receiver_tested,
    "track-day-flags": flags,
    "how-to-get-faster-on-track": get_faster,
    "obdlink-mx-plus-tested": obd_tested,
    "brake-fluid-track-days": brake_fluid,
    "track-day-tyre-pressures": tyre_pressures,
    "track-day-etiquette": etiquette,
    "phone-lap-timer-mount-heat": phone_mount,
    "track-day-helmets": helmets,
    "understeer-oversteer": understeer_oversteer,
    "learn-a-new-track": learn_a_track,
}
BY_CATEGORY = {"start": first_track_day, "driving": racing_line, "prep": checklist, "data": telemetry, "tested": equipment, "compare": compared}


def cover_svg(slug, category="start"):
    draw = ART.get(slug) or BY_CATEGORY.get(category, first_track_day)
    strip = _checks(0, H - 20, W // 10, 2, 10)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><pattern id="d" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="10" cy="10" r="1.3" fill="{HAIR}"/></pattern>
<clipPath id="pic"><rect width="{W}" height="{H - 20}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="{PANEL}"/>
<rect width="{W}" height="{H - 20}" fill="url(#d)"/>
<g clip-path="url(#pic)">{draw()}</g>
{strip}
</svg>
"""


def write_covers(root, guides):
    """`guides`: (slug, category) for each live guide."""
    folder = os.path.join(root, "assets", "guides")
    os.makedirs(folder, exist_ok=True)
    for slug, category in guides:
        with open(os.path.join(folder, slug + ".svg"), "w") as f:
            f.write(cover_svg(slug, category))
