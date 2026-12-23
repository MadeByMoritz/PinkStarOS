#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-MOL-1.0
"""PinkStarOS – fünfzehn Hintergründe im Stil alter Hersteller-Hintergründe der Nullerjahre.

Moritz hat fünfzehn Vorlagen geschickt (Toshiba, Lenovo, Dell, Windows 7, Sony, Acer). Die Bilder hier sind
KEINE Kopien: Jedes ist neu berechnet oder neu gezeichnet – gleiche Machart und Farbwelt, eigene Formen und
eigener Aufbau. Markenzeichen und Fotos der Vorlagen (Pfeile, Schriftzüge, Geräte, Vogel und Zweig) kommen nicht vor.

Ausgabe: 08-hintergruende/retro/<format>/pinkstaros-retro-<name>-<breite>x<höhe>.jpg
Formate: 16:9 (3840 × 2160), 16:10 (3840 × 2400), 4:3 (2880 × 2160)

Aufruf:  python3 build_retro.py                      alle Bilder, alle Formate
         python3 build_retro.py ring perlen          nur diese Bilder
         SKALA=0.25 FORMAT=4-3 python3 build_retro.py ring     schnelle Vorschau
         python3 build_retro.py uebersicht           Übersichtsbild für die README neu bauen
         python3 build_retro.py social               Banner und Link-Vorschauen in 07-social aus graphit und welle schneiden
Braucht numpy, Pillow und rsvg-convert, dazu build_logos.py aus diesem Ordner (und damit die Glyphen-SVGs der Moritz Fonts).
"""
import io
import math
import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_logos as L  # noqa: E402

SKALA = float(os.environ.get("SKALA", "1"))
# Name, Breite, Höhe, sichtbarer Ausschnitt der SVG-Zeichenfläche (x, y, Breite, Höhe). Die Zeichenfläche ist für
# 16:9 = 0…3840 × 0…2160 angelegt; 16:10 zeigt oben und unten je 120 mehr, 4:3 zusätzlich links und rechts je 320 weniger.
FORMATE = [("16-9", 3840, 2160, (0, 0, 3840, 2160)), ("16-10", 3840, 2400, (0, -120, 3840, 2400)), ("4-3", 2880, 2160, (320, -120, 3200, 2400))]
W = H = 0
A = 1.0
VB = (0, 0, 3840, 2160)
FMT = ""

PINK, PINK_HELL, PINK_DUNKEL, WEIN = L.PINK, L.PINK_HELL, L.PINK_DUNKEL, L.WEIN
LOGO = "03-logo/svg/pinkstaros-logo-%s.svg"
STERN = "01-stern/svg/pinkstaros-stern-%s.svg"


# ---------------------------------------------------------------- Helfer
def grid():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return (x + .5) / H, (y + .5) / H


def col(h):
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (1, 3, 5)], dtype=np.float32)


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    return a + (b - a) * (t[..., None] if np.ndim(t) == 2 else t)


def ramp(t, st):
    pos = [p for p, _ in st]
    cs = np.array([col(c) for _, c in st])
    return np.stack([np.interp(t, pos, cs[:, k]) for k in range(3)], axis=-1).astype(np.float32)


def fbm(seed, okt=5, start=6, falloff=.5):
    rng = np.random.default_rng(seed)
    out, amp, tot = np.zeros((H, W), np.float32), 1.0, 0.0
    for o in range(okt):
        n = start * 2 ** o
        small = rng.random((max(2, int(n)), max(2, int(n * A)))).astype(np.float32)
        out += amp * np.asarray(Image.fromarray(small, "F").resize((W, H), Image.BICUBIC))
        tot += amp
        amp *= falloff
    return out / tot


def bild(arr):
    arr = np.clip(arr, 0, 1) * 255.0
    arr += np.random.default_rng(7).random(arr.shape, dtype=np.float32) - .5  # gegen Stufen in Verläufen
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")


_lc = {}


def logo_png(rel, breite):
    key = (rel, int(breite))
    if key not in _lc:
        raw = subprocess.run(["rsvg-convert", "-w", str(int(breite)), os.path.join(HERE, rel)], check=True, capture_output=True).stdout
        _lc[key] = Image.open(io.BytesIO(raw)).convert("RGBA")
    return _lc[key]


def lege(img, was, x, y):
    """alpha_composite, auch wenn das Teil über den Rand ragt."""
    x, y = int(round(x)), int(round(y))
    sx, sy = max(0, -x), max(0, -y)
    ex, ey = min(was.width, img.width - x), min(was.height, img.height - y)
    if ex > sx and ey > sy:
        img.alpha_composite(was.crop((sx, sy, ex, ey)), (x + sx, y + sy))


def setze(img, logo, cx, cy, alpha=1.0):
    """Logo einsetzen; cx, cy in Bildanteilen (0–1)."""
    lg = logo
    if alpha < 1:
        lg = logo.copy()
        lg.putalpha(lg.getchannel("A").point(lambda v: int(v * alpha)))
    lege(img, lg, cx * W - lg.width / 2, cy * H - lg.height / 2)


def schatten(img, logo, cx, cy, farbe, weich, alpha, dx=0.0, dy=0.004):
    pad = int(weich * H * 4) + 4
    big = Image.new("RGBA", (logo.width + 2 * pad, logo.height + 2 * pad), farbe + (0,))
    big.paste(farbe + (255,), (pad, pad), logo.getchannel("A").point(lambda v: int(v * alpha)))
    big = big.filter(ImageFilter.GaussianBlur(weich * H))
    lege(img, big, cx * W - big.width / 2 + dx * H, cy * H - big.height / 2 + dy * H)


def speichere(img, name):
    ordner = os.path.join(HERE, "08-hintergruende", "retro", FMT)
    os.makedirs(ordner, exist_ok=True)
    out = os.path.join(ordner, "pinkstaros-retro-%s-%dx%d.jpg" % (name, W, H))
    img.convert("RGB").save(out, "JPEG", quality=93, subsampling=0, optimize=True, progressive=True)
    print(FMT, name, "%.1f MB" % (os.path.getsize(out) / 1e6), flush=True)


def vx(t):
    return VB[0] + VB[2] * t


def vy(t):
    return VB[1] + VB[3] * t


def m2p(x, y):
    """Zeichenflächen-Koordinaten → Pixel."""
    return (x - VB[0]) / VB[2] * W, (y - VB[1]) / VB[3] * H


def voll(fill, extra=""):
    return '<rect x="-300" y="-500" width="4440" height="3160" fill="%s"%s/>' % (fill, extra)


def aus_svg(inhalt, defs=""):
    doc = (L.HEAD % ("%s %s %s %s" % VB, W, H)) + "<defs>%s</defs>%s</svg>" % (defs, inhalt)
    raw = subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-"], input=doc.encode(), check=True, capture_output=True).stdout
    return Image.open(io.BytesIO(raw)).convert("RGBA")


def schraeg(xo, xu, fill, extra=""):
    """Fläche rechts von der Geraden durch (xo, 0) und (xu, 2160), über den Rand hinaus verlängert."""
    k = (xu - xo) / 2160.0
    return '<path d="M%s,-400 H4300 V2700 H%s Z" fill="%s"%s/>' % (L.f(xo - 400 * k), L.f(xu + 540 * k), fill, extra)


def kugel(d, art, dreh=0.0):
    """Glänzende Kugel als RGBA-Bild mit Durchmesser d."""
    n = max(6, int(d))
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    u, v = (xx + .5) / n * 2 - 1, (yy + .5) / n * 2 - 1
    r = np.sqrt(u * u + v * v)
    z = np.sqrt(np.clip(1 - r * r, 0, 1))
    al = ss(1.0, 1.0 - 3.0 / n, r)
    lx, ly, lz = -.42, -.58, .70
    diff = np.clip(u * lx + v * ly + z * lz, 0, 1)
    hn = math.sqrt(lx * lx + ly * ly + (lz + 1) ** 2)
    spec = np.clip((u * lx + v * ly + z * (lz + 1)) / hn, 0, 1) ** 70
    rand = (1 - z) ** 2.6
    fenster = np.exp(-((u + .36) ** 2 / .10 + (v + .46) ** 2 / .045)) * .45
    weiss = col("#ffffff")
    if art == "gruen":
        c = ramp(diff * .92 + .04, [(0, "#2c5f05"), (.45, "#78c31a"), (.8, "#a6e838"), (1, "#e2ffa0")])
    elif art == "schwarz":
        c = ramp(diff, [(0, "#020203"), (.6, "#17171a"), (1, "#4c4c52")]) + (rand * .30)[..., None] * weiss
    elif art == "chrom":
        c = ramp(np.clip(.5 - v * .5 + z * .08, 0, 1), [(0, "#3a3a3d"), (.40, "#9a9a9f"), (.47, "#232326"), (.55, "#c4c4c9"), (1, "#ffffff")])
        c = c * (.75 + .25 * diff[..., None])
    elif art == "glas":
        c = np.broadcast_to(weiss, u.shape + (3,)) * (.82 + .18 * diff[..., None])
        al = al * np.clip(.22 + .62 * rand + .5 * spec + fenster * .8, 0, 1)
    elif art == "blau":
        c = ramp(diff * .9 + .05, [(0, "#06064a"), (.45, "#2334c4"), (.8, "#6f8cf2"), (1, "#d2deff")])
    else:  # gemusterte Kugeln: Normale drehen, dann Breite/Länge
        ca, sa = math.cos(dreh), math.sin(dreh)
        nx, ny = u * ca - v * sa, u * sa + v * ca
        ny2, nz2 = ny * .82 - z * .57, ny * .57 + z * .82
        lat, lon = np.arcsin(np.clip(ny2, -1, 1)), np.arctan2(nx, nz2)
        if art == "streifen":
            m = ss(-.15, .15, np.sin(lat * 9.0))
            hell, dunkel = col("#f4f6ff"), col("#0a0a3c")
        else:  # karo
            m = ss(-.12, .12, np.sin(lat * 8.0) * np.sin(lon * 8.0))
            hell, dunkel = col("#ffffff"), col("#2a44c8")
        c = (dunkel + (hell - dunkel) * m[..., None]) * (.42 + .68 * diff[..., None])
    c = c + ((spec * .9 + fenster)[..., None]) * weiss
    return Image.fromarray(np.dstack([np.clip(c, 0, 1) * 255, al * 255]).astype(np.uint8), "RGBA")


# ---------------------------------------------------------------- 1 Ring
def ring():
    """Seidig glänzender Ring in Blau, Türkis und Weiß, das Logo steht im dunklen Loch."""
    x, y = grid()
    k = min(1.0, A / 1.7778) ** .6
    bg = ramp(x / A * .55 + y * .45, [(0, "#1230c8"), (.35, "#0a4fe0"), (.7, "#1aa8f0"), (1, "#18c9c0")])
    bg = mix(bg, col("#16b48c"), ss(.35, 1.0, x / A) * ss(.45, 0.0, y) * .85)
    bg = mix(bg, col("#7a5cf0"), np.exp(-(((x - .02) / .22) ** 2 + ((y - .58) / .42) ** 2)) * .55)

    def ringkoord(cx, cy, ang, fy):
        dx, dy = x - cx, y - cy
        u = dx * math.cos(ang) + dy * math.sin(ang)
        w = -dx * math.sin(ang) + dy * math.cos(ang)
        return np.sqrt(u * u + (w / fy) ** 2), np.arctan2(w / fy, u)

    r2, th2 = ringkoord(.92 * A, .60, -.22, .66)
    t2 = (r2 - .86 * k) / (.30 * k)
    b2 = ss(0, .08, t2) * ss(1, .85, t2)
    c2 = ramp(.5 + .5 * np.sin(t2 * 7 + th2), [(0, "#2a5cf0"), (.5, "#7ab8ff"), (1, "#c8a8ff")])
    img = mix(bg, c2, b2 * (.30 + .18 * np.sin(t2 * 19 + th2 * 2)))  # ganzzahlige Vielfache von th: keine Naht

    r, th = ringkoord(.80 * A, .57, -.30, .60)
    rin, rout = .345 * k, .80 * k
    tt = (r - rin) / (rout - rin)
    band = ss(0, .035, tt) * ss(1.0, .88, tt)
    s1 = .5 + .5 * np.sin(tt * 27 + 1.6 * np.sin(th + .5) + th)
    s2 = .5 + .5 * np.sin(tt * 9 - th + .8)
    s3 = .5 + .5 * np.sin(tt * 61 + th * 2)
    lum = np.clip(np.sin(np.pi * np.clip(tt, 0, 1)), 0, 1) ** .55 * (.50 + .30 * s1 + .14 * s2 + .06 * s3)
    hue = ramp(th / np.pi * .5 + .5, [(0, "#5fd0ff"), (.22, "#a8ee9a"), (.40, "#f4fff0"), (.58, "#ffffff"), (.72, "#9ccfff"), (.88, "#c4a4ff"), (1, "#5fd0ff")])
    rc = mix(np.broadcast_to(col("#1858e6"), hue.shape), hue, np.clip(lum * 1.3, 0, 1))
    rc = mix(rc, np.broadcast_to(col("#ffffff"), hue.shape), np.clip(lum - .72, 0, 1) * 2.2)
    fein = (.5 + .5 * np.sin(tt * 58 + th * 3 + 2 * np.sin(th * 2))) ** 6 * np.clip(lum * 1.4, 0, 1)
    rc = rc + (fein * .22)[..., None] * col("#ffffff")
    rc = rc * (1 - (ss(.16, 0, tt) * .45)[..., None]) + (ss(.16, 0, tt) * .45)[..., None] * col("#0a34c8")
    img = mix(img, rc, band * .96)
    hole = ss(.012, -.012, tt)
    hc = ramp(np.clip(1 - r / rin, 0, 1), [(0, "#0c2fd6"), (.35, "#0612a6"), (1, "#02027a")])
    hc = hc + (np.exp(-((r / rin - .72) / .05) ** 2) * (.5 + .5 * np.sin(th * 2 + 1)) * .10)[..., None] * col("#4060ff")
    img = mix(img, hc, hole)
    img = img + (np.exp(-((tt + .012) / .022) ** 2) * .55)[..., None] * col("#38d4ff")
    out = bild(img)

    geist = logo_png(LOGO % "mono-weiss", W * .40).filter(ImageFilter.GaussianBlur(H * .006))
    setze(out, geist, .25, .22, alpha=.16)
    lx = (.80 * A - .075 * k) / A
    lg = logo_png(LOGO % "farbig-fuer-dunkel", H * .44 * k)
    schatten(out, lg, lx, .565, (0, 0, 60), .008, .7)
    setze(out, lg, lx, .565)
    speichere(out, "ring")


# ---------------------------------------------------------------- 2 Graphit
def graphit():
    """Dunkle Glasflächen mit schrägen Kanten, darauf pinke Sterne in loser Reihe."""
    rnd = random.Random(4)
    d = (L.lin("p1", [(0, "#2c2c2f"), (1, "#111113")], 1700, 0, 3300, 1500) + L.lin("p2", [(0, "#4a4a4e"), (1, "#1c1c1e")], 2300, 0, 3840, 1300)
         + L.lin("p3", [(0, "#1a1a1c"), (1, "#050506")], 0, 600, 1800, 2160)
         + L.lin("kante", [(0, "#fff", 0), (.5, "#fff", .85), (1, "#fff", .1)], 2700, 0, 3840, 1300)
         + '<filter id="k" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .035 0"/></filter>')
    b = voll("#0a0a0b")
    b += schraeg(900, 3300, "url(#p1)") + schraeg(1500, 4388, "url(#p2)", ' opacity=".75"') + schraeg(2050, 4979, "#2a2a2d", ' opacity=".55"')
    b += schraeg(2820, 4597, "#060607")
    b += '<path d="M2443,-200 L4000,1383" stroke="url(#kante)" stroke-width="5" fill="none"/><path d="M2490,-200 L4000,1308" stroke="#fff" stroke-width="1.6" opacity=".35" fill="none"/>'
    b += '<path d="M200,660 H880 L1820,1600 L1100,2560 H-300 V900 Z" fill="url(#p3)" opacity=".8"/><path d="M-300,1900 H900 L1560,2560 H-300 Z" fill="#070304" opacity=".8"/>'

    def stern(cx, cy, r, fill, op, rot=0):
        return '<path d="%s" fill="%s" opacity="%s" transform="rotate(%s %s %s)"/>' % (L.P(L.stern_punkte(cx, cy, r, .42)), fill, L.f(op), L.f(rot), L.f(cx), L.f(cy))

    for cx, cy, r, op in ((1460, 1500, 150, 1), (1120, 1720, 96, .95), (620, 1690, 54, .9), (960, 1650, 46, .45), (1560, 1660, 60, 1),
                          (440, 2100, 80, .9), (2900, 1880, 92, .95), (1850, 1790, 84, .28), (1790, 1870, 50, .35), (2380, 1370, 46, .16)):
        d += L.lin("r%d%d" % (cx, cy), [(0, "#ff8fb4"), (.5, PINK), (1, "#8e1c45")], cx - r, cy - r, cx + r, cy + r)
        b += stern(cx, cy, r, "url(#r%d%d)" % (cx, cy), op, rnd.uniform(-6, 6))
    for cx, cy, r in ((480, 1590, 50), (3060, 1700, 46), (3140, 1840, 34), (2700, 1960, 36), (820, 1700, 60)):
        b += stern(cx, cy, r, "#1c1c1e", .9, rnd.uniform(-6, 6))
    b += voll("#000", ' filter="url(#k)"')
    b += L.einbetten(L.logo("farbig-fuer-dunkel"), 1470, 890, 900, 430)
    speichere(aus_svg(b, d), "graphit")


# ---------------------------------------------------------------- 3 Bahnen
def bahnen():
    """Schwarz nach Tiefblau, dünne Lichtbahnen kreuzen sich in einem hellen Punkt."""
    d = (L.lin("bg", [(0, "#000000"), (.38, "#01060b"), (.62, "#02304a"), (1, "#0069a4")], 0, -120, 0, 2280)
         + '<filter id="w" x="-.2" y="-.6" width="1.4" height="2.2"><feGaussianBlur stdDeviation="9"/></filter><filter id="w2" x="-.2" y="-.6" width="1.4" height="2.2"><feGaussianBlur stdDeviation="34"/></filter>'
         + L.lin("l1", [(0, "#fff", 0), (.45, "#fff", .55), (.8, "#fff", .9), (1, "#fff", .25)], 0, 0, 3840, 0)
         + L.rad("pt", [(0, "#fff", .95), (.2, "#bfe6ff", .5), (1, "#bfe6ff", 0)], 2460, 1356, 420))
    b = voll("url(#bg)")
    kurven = [("M-300,560 C1500,460 3350,720 3560,1100 C3700,1380 3000,1420 2460,1356 C1500,1250 300,1210 -300,1150", 5, .75),
              ("M-300,-60 C1400,40 3400,520 3600,1010 C3720,1330 3100,1400 2460,1356 C1700,1300 500,1420 -300,1640", 7, .55),
              ("M-300,1900 C900,1560 1800,1380 2460,1356 C3000,1340 3560,1500 3540,1760 C3500,2100 2900,2400 2400,2700", 9, .40),
              ("M-300,2060 C1000,1640 1900,1400 2460,1356 C3050,1310 3450,1480 3400,1900 C3380,2200 3260,2440 3100,2700", 3, .55)]
    for p, sw, op in kurven:
        b += '<path d="%s" fill="none" stroke="#9fd4ff" stroke-width="%d" opacity="%s" filter="url(#w2)"/>' % (p, sw * 5, L.f(op * .5))
        b += '<path d="%s" fill="none" stroke="url(#l1)" stroke-width="%d" opacity="%s" filter="url(#w)"/>' % (p, sw * 2, L.f(op * .7))
        b += '<path d="%s" fill="none" stroke="url(#l1)" stroke-width="%s" opacity="%s"/>' % (p, L.f(sw * .55), L.f(op))
    b += '<ellipse cx="2460" cy="1356" rx="420" ry="26" fill="url(#pt)"/>'
    b += L.einbetten(L.logo("farbig-fuer-dunkel"), 2260, 1440, 840, 400)
    speichere(aus_svg(b, d), "bahnen")


# ---------------------------------------------------------------- 4 Spiegelboden
def spiegelboden():
    """Schwarze Bühne mit grauem Boden, das Logo steht rechts unten und spiegelt sich."""
    lg = L.logo("farbig-fuer-dunkel", pid="a")
    lr = L.logo("farbig-fuer-dunkel", pid="b")
    bw, x0, boden = 900.0, 2300.0, 1650.0
    bh = bw * lg[2][3] / lg[2][2]
    d = (L.lin("bg", [(0, "#000"), (.66, "#000"), (.80, "#141415"), (1, "#4b4c4e")], 0, -120, 0, 2280)
         + L.lin("fd", [(0, "#fff", .34), (.75, "#fff", 0)], 0, boden, 0, boden + bh * .8)
         + '<mask id="m" maskUnits="userSpaceOnUse" x="0" y="%s" width="3840" height="%s"><rect x="0" y="%s" width="3840" height="%s" fill="url(#fd)"/></mask>' % (
             L.f(boden), L.f(bh), L.f(boden), L.f(bh)))
    b = voll("url(#bg)")
    b += L.einbetten(lg, x0, boden - bh + 20, bw, bh)
    b += '<g mask="url(#m)"><g transform="translate(0,%s) scale(1,-1)">%s</g></g>' % (L.f(2 * boden - 4), L.einbetten(lr, x0, boden - bh + 20, bw, bh))
    speichere(aus_svg(b, d), "spiegelboden")


# ---------------------------------------------------------------- 5 Welle
def welle():
    """Pinke, genarbte Fläche schwingt als Welle über Weiß; auf dem Kamm sitzt eine Metallplakette mit Stern."""
    x, y = grid()
    xa = x / A
    kante = .215 + .60 * ss(.16, 1.04, xa) - .040 * np.sin(xa * 7.0 + .4) * ss(.9, .1, xa)
    narbe = fbm(11, okt=6, start=24, falloff=.62)
    falte = 1 - np.abs(2 * fbm(5, okt=4, start=60, falloff=.6) - 1)
    hoehe = narbe * .7 + falte * .3
    gy, gx = np.gradient(hoehe)
    relief = np.clip(.5 - (gx * .9 + gy * .7) * H * .010, 0, 1)
    licht = np.exp(-((xa - .30 - (y - .5) * .25) / .16) ** 2) * .55 + np.exp(-((xa - .78) / .22) ** 2) * .22
    leder = ramp(np.clip(.38 + licht + (relief - .5) * .55 + (narbe - .5) * .25, 0, 1), [(0, "#6a1030"), (.35, "#c22c60"), (.65, "#f25a90"), (1, "#ffd0de")])
    weiss = ramp(np.clip(y, 0, 1), [(0, "#ffffff"), (1, "#f6f1f3")])
    dist = y - kante
    weiss = weiss * (1 - (np.exp(-np.clip(-dist, 0, 1) / .012) * .20)[..., None] * np.array([.8, 1, .95], np.float32))
    out = bild(mix(weiss, leder, ss(-.0012, .0012, dist)))

    pr = int(H * .105)
    n = pr * 2 + 8
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    dx, dy = (xx - n / 2) / pr, (yy - n / 2) / pr
    rr = np.sqrt(dx * dx + dy * dy)
    rng = np.random.default_rng(3)
    buerste = np.asarray(Image.fromarray(rng.random((n, 6)).astype(np.float32), "F").resize((n, n), Image.BICUBIC))
    buerste = np.asarray(Image.fromarray((np.clip(buerste, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32) / 255
    met = .62 + (buerste - .5) * .30 + .22 * np.cos(np.arctan2(dy, dx) * 2 - .6)
    met = np.where(rr > .86, .55 + .40 * (-dy * .7 - dx * .3), met)
    rgb = np.clip(met, 0, 1)[..., None] * np.array([1, 1.0, 1.01], np.float32)
    pl = Image.fromarray(np.dstack([np.clip(rgb, 0, 1) * 255, ss(1.0, .985, rr) * 255]).astype(np.uint8), "RGBA")
    px, py = .245, .215 - .040 * math.sin(.245 * 7.0 + .4) * float(ss(.9, .1, np.float32(.245))) + .012
    sh = Image.new("RGBA", (n + 80, n + 80), (60, 10, 30, 0))
    sh.paste((60, 10, 30, 110), (40, 40), pl.getchannel("A"))
    lege(out, sh.filter(ImageFilter.GaussianBlur(H * .008)), px * W - n / 2 - 40, py * H - n / 2 - 28)
    lege(out, pl, px * W - n / 2, py * H - n / 2)
    setze(out, logo_png(STERN % "farbig", pr * 1.34), px, py - .002)
    setze(out, logo_png(LOGO % "farbig-fuer-hell", W * .30), .70, .215 + .02 * (A < 1.5))
    speichere(out, "welle")


# ---------------------------------------------------------------- 6 Plakette
def plakette():
    """Dunkle, gewölbte Flächen, ein Rillenfeld läuft auf eine Chromplakette mit dem Logo zu."""
    cx, cy, r = 2240.0, 1070.0, 400.0
    d = (L.lin("a", [(0, "#58585a"), (.5, "#2a2a2b"), (1, "#070707")], 0, 100, 0, 2160) + L.lin("b", [(0, "#3c3c3e"), (1, "#101011")], 1400, 0, 3600, 900)
         + L.lin("chrom", [(0, "#ffffff"), (.3, "#9a9a9e"), (.5, "#2c2c2e"), (.7, "#d8d8dc"), (1, "#4a4a4c")], cx - r, cy - r, cx + r, cy + r)
         + L.lin("glas", [(0, "#2c2c2e"), (.5, "#060606"), (1, "#000")], 0, cy - r, 0, cy + r) + L.lin("gl", [(0, "#fff", .30), (1, "#fff", .04)], 0, cy - r, 0, cy)
         + L.lin("ril", [(0, "#8a8a8e", .0), (.25, "#8a8a8e", .85), (1, "#8a8a8e", .95)], 0, 0, cx - r, 0)
         + '<clipPath id="sc"><circle cx="%s" cy="%s" r="%s"/></clipPath>' % (L.f(cx), L.f(cy), L.f(r - 42)))
    b = voll("#343436")
    b += '<circle cx="1500" cy="3300" r="3250" fill="url(#a)"/><path d="M-300,-500 H2160 L1700,0 Q700,280 0,640 L-300,760 Z" fill="#000"/>'
    b += '<path d="M1300,110 Q2600,330 3300,860 L3616,-500 H3518 L1700,0 Z" fill="url(#b)"/>'
    b += '<path d="M1380,96 Q2500,330 3290,836" stroke="#000" stroke-width="12" fill="none"/><path d="M1380,112 Q2500,346 3290,852" stroke="#fff" stroke-width="2.4" opacity=".28" fill="none"/>'
    b += '<path d="M-300,2146 Q1700,2100 2700,1200 Q3300,640 3500,0 L3616,-500" stroke="#000" stroke-width="8" fill="none" opacity=".8"/>'
    for k in range(17):
        yy = 806 + k * 33
        b += '<rect x="-300" y="%d" width="%s" height="9" fill="#000" opacity=".75"/><rect x="-300" y="%d" width="%s" height="3.2" fill="url(#ril)"/>' % (yy, L.f(cx - r + 330), yy + 9, L.f(cx - r + 330))
    b += '<circle cx="%s" cy="%s" r="%s" fill="#000" opacity=".55"/>' % (L.f(cx + 6), L.f(cy + 14), L.f(r + 26))
    b += '<circle cx="%s" cy="%s" r="%s" fill="#1c1c1d"/><circle cx="%s" cy="%s" r="%s" fill="url(#chrom)"/>' % (L.f(cx), L.f(cy), L.f(r + 16), L.f(cx), L.f(cy), L.f(r))
    b += '<circle cx="%s" cy="%s" r="%s" fill="#0c0c0d"/><circle cx="%s" cy="%s" r="%s" fill="url(#glas)"/>' % (L.f(cx), L.f(cy), L.f(r - 30), L.f(cx), L.f(cy), L.f(r - 42))
    b += L.einbetten(L.logo("farbig-fuer-dunkel", unterzeile=False), cx - 300, cy - 190, 600, 380)
    b += '<path d="M%s,%s A%s,%s 0 0 1 %s,%s Q%s,%s %s,%s Z" fill="url(#gl)" clip-path="url(#sc)"/>' % (
        L.f(cx - r), L.f(cy), L.f(r), L.f(r), L.f(cx + r), L.f(cy - 60), L.f(cx + 60), L.f(cy - 330), L.f(cx - r), L.f(cy + 120))
    speichere(aus_svg(b, d), "plakette")


# ---------------------------------------------------------------- 7 Lichtfäden
def lichtfaeden():
    """Sattes Blau mit hauchdünnen Lichtfäden und einem hellen Schein unten rechts."""
    rnd = random.Random(21)
    gx, gy = vx(1) - 280, vy(1) - 100
    d = (L.lin("bg", [(0, "#0d2a72"), (.45, "#1848a8"), (1, "#1774d6")], 400, -120, 2200, 2280)
         + L.rad("g1", [(0, "#eaffff", .95), (.25, "#7fdcff", .75), (.6, "#3aa8f0", .35), (1, "#3aa8f0", 0)], gx, gy, 1500)
         + L.rad("g2", [(0, "#9cc4ff", .42), (1, "#9cc4ff", 0)], 1860, 700, 560)
         + '<filter id="w" x="-.2" y="-.6" width="1.4" height="2.2"><feGaussianBlur stdDeviation="3"/></filter><filter id="w2" x="-.5" y="-.5" width="2" height="2"><feGaussianBlur stdDeviation="60"/></filter>'
         + L.lin("f1", [(0, "#fff", 0), (.3, "#fff", .9), (.75, "#fff", .5), (1, "#fff", 0)], 0, 0, 3840, 0)
         + L.lin("f2", [(0, "#7dffb0", 0), (.4, "#7dffb0", .8), (1, "#7dffb0", .15)], 0, 0, 3840, 2160))
    b = voll("url(#bg)") + voll("url(#g1)")
    b += '<ellipse cx="1860" cy="700" rx="560" ry="170" fill="url(#g2)" transform="rotate(24 1860 700)" filter="url(#w2)"/>'
    for k in range(24):
        y0 = rnd.uniform(60, 2140)
        y1 = y0 + rnd.uniform(-500, 700)
        p = "M-300,%d C%d,%d %d,%d %d,%d S%d,%d %d,%d" % (y0, rnd.randint(500, 1100), y0 + rnd.randint(-260, 260), rnd.randint(1300, 1900), y1 + rnd.randint(-420, 420),
                                                            rnd.randint(2200, 2700), y1, rnd.randint(3300, 3700), y1 + rnd.randint(-300, 500), 4140, min(2400, y1 + rnd.randint(-200, 900)))
        b += '<path d="%s" fill="none" stroke="url(#%s)" stroke-width="%s" opacity="%s"/>' % (p, "f2" if k % 5 == 0 else "f1", L.f(rnd.choice((1.2, 1.6, 2.2, 3.4))), L.f(rnd.uniform(.10, .42)))
    faden = "M-300,360 C700,640 1300,700 1500,780 C1740,900 1500,1100 1380,1100 C1500,1250 1900,1330 2200,1440"
    b += '<path d="%s" fill="none" stroke="#fff" stroke-width="3.6" opacity=".8" filter="url(#w)"/><path d="%s" fill="none" stroke="url(#f1)" stroke-width="2.4"/>' % (faden, faden)
    for k in range(90):
        a, rr = rnd.uniform(math.pi, 1.5 * math.pi), rnd.uniform(120, 1250)
        b += '<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity="%s"/>' % (L.f(gx + 140 + rr * math.cos(a)), L.f(gy + 40 + rr * math.sin(a)),
                                                                           L.f(rnd.uniform(1.5, 7) if k % 9 else rnd.uniform(14, 30)), L.f(rnd.uniform(.12, .8) if k % 9 else .10))
    for dx, dy, sr in ((-310, -500, 70), (-160, -420, 34), (-420, -370, 24)):
        b += L.einbetten(L.stern_symbol("mono-weiss", "s%d" % sr), gx + dx - sr, gy + dy - sr, 2 * sr, 2 * sr)
    b += L.einbetten(L.logo("mono-weiss"), vx(1) - 770, vy(0) + 110, 620, 300)
    speichere(aus_svg(b, d), "lichtfaeden")


# ---------------------------------------------------------------- 8 Blasen
def blasen():
    """Drei pralle, glänzende Blasenformen in Violett, Hellgrün und Nachtblau vor Türkisblau."""
    x, y = grid()
    k = (A / 1.7778) ** .55
    r0 = np.sqrt((x - A * .55) ** 2 + (y - .62) ** 2)
    img = ramp(np.clip(r0 / 1.1, 0, 1), [(0, "#34a4d6"), (.5, "#1f7fb2"), (1, "#0a4a72")])

    def blase(kugeln, stops, glanz, licht=(-.38, -.55, .74)):
        fld = np.zeros_like(x)
        for bx, by, br in kugeln:
            fld += (br * k) ** 2 / ((x - bx * A) ** 2 + (y - by) ** 2 + 1e-6)
        s = np.clip(1 - 1 / np.maximum(fld, 1e-6), 0, 1)
        z = np.sqrt(s) * .42
        gy, gx = np.gradient(z)
        gx, gy = gx * H, gy * H
        nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
        nx, ny = -gx * nz, -gy * nz
        lx, ly, lz = licht
        diff = np.clip(nx * lx + ny * ly + nz * lz, 0, 1)
        hx, hy, hz = lx, ly, lz + 1
        hn = math.sqrt(hx * hx + hy * hy + hz * hz)
        nh = np.clip((nx * hx + ny * hy + nz * hz) / hn, 0, 1)
        spec2 = np.clip(nx * .50 + ny * .22 + nz * .84, 0, 1) ** 90 * .55
        c = ramp(np.clip(.06 + diff * .74 + (nz - .5) * .10, 0, 1), stops)
        c = c + (((nh ** 220 + spec2 + nh ** 14 * .22) * glanz)[..., None]) * col("#ffffff")
        return c, ss(1.0, 1.012, fld)

    for kugeln, stops, glanz in (
            ([(.56, .86, .200), (.68, .98, .160), (.50, 1.06, .150), (.78, .88, .110)], [(0, "#02041c"), (.45, "#0a1450"), (.8, "#1a2c9a"), (1, "#4c66f0")], .85),
            ([(.84, .26, .270), (.97, .62, .300), (.76, .04, .160), (1.02, .10, .220)], [(0, "#5a7a12"), (.4, "#a8c838"), (.75, "#d2ee5c"), (1, "#f2ffb0")], .55),
            ([(.15, .18, .330), (.36, .24, .290), (.12, .72, .380), (.02, .44, .260), (.50, .10, .200)], [(0, "#1a0a66"), (.4, "#4a1fc8"), (.72, "#7a4cf0"), (1, "#cdb4ff")], 1.0)):
        c, al = blase(kugeln, stops, glanz)
        img = mix(img, c, al)
    out = bild(img)
    lg = logo_png(LOGO % "mono-weiss", W * .24)
    schatten(out, lg, .5, .535, (0, 10, 60), .006, .55)
    setze(out, lg, .5, .535)
    speichere(out, "blasen")


# ---------------------------------------------------------------- 9 Wellenringe
def wellenringe():
    """Dicht gestaffelte Ringe wie Wellen auf Wasser, von Flieder über Blau nach Türkis."""
    x, y = grid()
    xa = x / A
    base = ramp(np.clip(y * .62 + xa * .38, 0, 1), [(0, "#e9c9ff"), (.22, "#b98cf2"), (.42, "#6a54e2"), (.60, "#2f49d8"), (.80, "#35a6ea"), (1, "#bdf3ff")])
    base = mix(base, np.broadcast_to(col("#ffffff"), base.shape), np.exp(-((xa + .02) / .13) ** 2 - ((y - .30) / .55) ** 2) * .95)
    base = mix(base, np.broadcast_to(col("#2433c8"), base.shape), np.exp(-((xa - .98) / .30) ** 2 - ((y - .22) / .30) ** 2) * .6)
    r = np.sqrt(((x - 1.06 * A) / 1.22) ** 2 + (y - 1.16) ** 2)
    p = r * 23.0 + 1.1 * np.sin(r * 3.4) + .35 * np.sin(r * 11.0)
    linie = (.5 + .5 * np.cos(2 * np.pi * p)) ** 5
    weich = .5 + .5 * np.cos(2 * np.pi * p + 1.1)
    r2 = np.sqrt((x + .30 * A) ** 2 + ((y - 1.9) / 1.05) ** 2)
    band = ss(.35, .65, .5 + .5 * np.cos(2 * np.pi * r2 * 6.3))
    fern = ss(.15, 1.3, r)
    img = base * (.80 + .20 * weich[..., None]) + (linie * (.25 + .45 * fern))[..., None] * col("#ffffff") + (band * .10 * fern)[..., None] * col("#ffffff")
    img = img - (np.roll(linie, int(H * .006), axis=0) * .10)[..., None]
    out = bild(img)
    lg = logo_png(LOGO % "mono-weiss", W * .46)
    schatten(out, lg, .5, .485, (24, 20, 150), .004, .85, dx=.004, dy=.010)
    setze(out, lg, .5, .485, alpha=.90)
    speichere(out, "wellenringe")


# ---------------------------------------------------------------- 10 Linie
def linie():
    """Grauer Verlauf, eine leuchtende Strichlinie läuft auf das weiß leuchtende Logo zu."""
    rnd = random.Random(8)
    lg = L.logo("mono-weiss", unterzeile=False)
    bw = 1050.0
    bh = bw * lg[2][3] / lg[2][2]
    lx, my = vx(1) - bw - 150, 1080.0
    ly = my + bh * .18  # Linie auf Höhe der Schriftmitte
    d = (L.lin("bg", [(0, "#757575"), (.36, "#797979"), (.66, "#b4b4b4"), (.95, "#ffffff")], 0, -120, 0, 2280)
         + '<filter id="gl" x="-.3" y="-.6" width="1.6" height="2.2"><feGaussianBlur stdDeviation="22"/></filter>'
         + '<filter id="gs" x="-.1" y="-4" width="1.2" height="9"><feGaussianBlur stdDeviation="9"/></filter>'
         + L.lin("aus", [(0, "#fff", 1), (.80, "#fff", 1), (1, "#fff", 0)], vx(0), 0, lx - 60, 0))
    b = voll("url(#bg)")
    striche = '<rect x="%s" y="%s" width="170" height="15" rx="7.5"/>' % (L.f(vx(0) + 90), L.f(ly - 7.5))
    x = vx(0) + 370
    while x < lx - 70:
        w = rnd.choice((10, 10, 14, 22, 34, 60, 96, 130))
        striche += '<rect x="%s" y="%s" width="%s" height="15" rx="3"/>' % (L.f(x), L.f(ly - 7.5), L.f(min(w, lx - 70 - x)))
        x += w + rnd.choice((7, 9, 12))
    b += '<g fill="url(#aus)" filter="url(#gs)" opacity=".9">%s</g><g fill="url(#aus)">%s</g>' % (striche, striche)
    b += '<g filter="url(#gl)" opacity=".85">%s</g>' % L.einbetten(L.logo("mono-weiss", unterzeile=False, pid="g"), lx, my - bh / 2, bw, bh)
    b += L.einbetten(lg, lx, my - bh / 2, bw, bh)
    speichere(aus_svg(b, d), "linie")


# ---------------------------------------------------------------- 11 Karten
def karten():
    """Durchscheinende, schräg liegende Glaskarten vor Schwarz, jede mit einem kleinen Stern; daneben das Logo mit Lichtreflex."""
    rnd = random.Random(31)
    d = (L.rad("bg", [(0, "#1c1c1c"), (.6, "#0a0a0a"), (1, "#000")], 2100, 1100, 2300)
         + L.rad("fl", [(0, "#fff", 1), (.12, "#fff", .55), (1, "#fff", 0)], 0, 0, 1)
         + '<filter id="w" x="-.5" y="-.5" width="2" height="2"><feGaussianBlur stdDeviation="5"/></filter>')
    b = voll("url(#bg)")
    toene = ["#8a8a80", "#6f7040", "#5c2c34", "#2c3868", "#3a3a3a", "#4a4a44", "#77705a", "#1c1c1c"]
    plan = [(-250, 380, 1500, 1020, 0), (760, -150, 980, 660, 3), (1840, -60, 980, 640, 0), (2760, 60, 520, 350, 4), (1330, 690, 560, 390, 1),
            (2150, 560, 560, 380, 2), (1900, 800, 430, 290, 4), (2400, 900, 420, 280, 4), (2820, 1110, 400, 260, 2), (3290, 1080, 520, 330, 5),
            (3040, 180, 800, 620, 7), (1420, 1370, 420, 280, 6), (1850, 1500, 360, 240, 3), (2250, 1640, 1040, 700, 6), (2960, 1560, 760, 500, 4),
            (640, 1840, 720, 480, 7), (2010, 1190, 380, 250, 4), (300, -80, 520, 360, 3), (1560, 1820, 330, 220, 3)]
    for k, (x, y, w, h, t) in enumerate(plan):
        op = rnd.uniform(.20, .42) if w < 900 else rnd.uniform(.16, .26)
        d += L.lin("c%d" % k, [(0, toene[t], op * 1.25), (1, toene[t], op * .45)], x, y, x + w, y + h)
        g = '<rect x="%d" y="%d" width="%d" height="%d" rx="%s" fill="url(#c%d)" stroke="#fff" stroke-opacity="%s" stroke-width="2.2"/>' % (x, y, w, h, L.f(w * .055), k, L.f(op * .55))
        g += '<rect x="%s" y="%s" width="%s" height="%s" fill="#fff" opacity="%s"/>' % (L.f(x + w * .05), L.f(y + h * .09), L.f(w * .9), L.f(h * .012), L.f(op * .35))
        sr = w * .034
        g += '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#000" opacity=".35"/>' % (L.f(x + w * .78), L.f(y + h * .70), L.f(sr * 3.6), L.f(sr * 2.1), L.f(sr * .6))
        g += '<path d="%s" fill="#fff" opacity="%s"/>' % (L.P(L.stern_punkte(x + w * .78 + sr * 1.8, y + h * .70 + sr * 1.1, sr * .8, .42)), L.f(op * 1.6))
        b += '<g transform="rotate(30 %s %s) skewX(-12)">%s</g>' % (L.f(x + w / 2), L.f(y + h / 2), g)
    b += L.rad("vg", [(.55, "#000", 0), (1, "#000", .8)], 1920, 1080, 2500).join(("<defs>", "</defs>")) + voll("url(#vg)")
    bw = 760.0
    lg = L.logo("farbig-fuer-dunkel")
    bh = bw * lg[2][3] / lg[2][2]
    lx, ly = 2330.0, 1010.0
    b += L.einbetten(lg, lx, ly, bw, bh)
    fx, fy = lx + bw * .965, ly + bh * .40
    b += '<g transform="translate(%s,%s)"><circle r="170" fill="url(#fl)" transform="scale(170)" opacity=".0"/>' % (L.f(fx), L.f(fy))
    b += '<ellipse rx="210" ry="210" fill="#fff" opacity=".10" filter="url(#w)"/><ellipse rx="56" ry="56" fill="#fff" opacity=".35" filter="url(#w)"/>'
    for ang, ln in ((0, 330), (90, 210), (38, 120), (-38, 120)):
        b += '<path d="M%s,0 L0,-5 L%s,0 L0,5 Z" fill="#fff" opacity=".9" transform="rotate(%d)"/>' % (L.f(-ln), L.f(ln), ang)
    b += '<circle r="15" fill="#fff"/></g>'
    speichere(aus_svg(b, d), "karten")


# ---------------------------------------------------------------- 12 Perlen
def perlen():
    """Hellgraue Seide mit weichen Wellen, darüber ein Schwarm glänzender Kugeln in Weiß, Chrom, Schwarz und Hellgrün."""
    x, y = grid()
    xa = x / A
    v = .66 + .26 * xa - .20 * y + .30 * np.exp(-((xa - .92) / .40) ** 2 - ((y - .08) / .34) ** 2)
    ph = y * 5.2 - xa * 1.7 + .32 * np.sin(xa * 3.4 + .6)
    w1 = np.sin(ph * np.pi) * ss(.42, .95, y)
    w2 = np.sin((ph * 1.9 + .7 * np.sin(xa * 2.2)) * np.pi) * ss(.55, 1.0, y)
    w3 = np.sin((y * 2.2 + xa * 1.3) * np.pi) * ss(.9, .1, y) * .5
    grau = np.clip(v + .085 * w1 + .045 * w2 + .03 * w3, 0, 1)
    out = bild(ramp(grau, [(0, "#4c4c4f"), (.35, "#8d8d90"), (.7, "#c9c9cc"), (1, "#ffffff")]))
    rnd = random.Random(12)
    teile = []
    for k in range(120):
        t = rnd.random() ** .8
        streu = (1 - t) * .20 + .05
        px = (.04 + t * .93) * A + rnd.gauss(0, .03)
        py = .22 + .40 * t + .07 * math.sin(t * 5.2) + rnd.gauss(0, streu * .55)
        rad_ = rnd.uniform(.010, .034) * (1.25 if rnd.random() < .12 else 1)
        art = rnd.choices(["glas", "chrom", "schwarz", "gruen"], [.36, .24, .18, .22])[0]
        teile.append((rad_, px, py, art, rnd.random() < .25))
    for rad_, px, py, art, fern in sorted(teile, key=lambda q: (not q[4], q[0])):
        sp = kugel(rad_ * 2 * H, art)
        if fern:
            sp = sp.filter(ImageFilter.GaussianBlur(rad_ * H * .16))
            sp.putalpha(sp.getchannel("A").point(lambda q: int(q * .55)))
        else:
            sh = Image.new("RGBA", (sp.width * 2, sp.height * 2), (0, 0, 0, 0))
            sh.paste((30, 30, 34, 70), (sp.width // 2, sp.height // 2), sp.getchannel("A"))
            lege(out, sh.filter(ImageFilter.GaussianBlur(rad_ * H * .25)), px * H - sp.width + rad_ * H * .2, py * H - sp.height + rad_ * H * .55)
        lege(out, sp, px * H - sp.width / 2, py * H - sp.height / 2)
    setze(out, logo_png(LOGO % "farbig-fuer-hell", W * .21), .79, .30)
    speichere(out, "perlen")


# ---------------------------------------------------------------- 13 Leiterbahn
def leiterbahn():
    """Tiefes Blau mit grünem Schein, darüber leuchtende Leiterbahnen mit Lichtpunkten an den Knoten."""
    ax, ay, bx, by = .883, .469, .616, -.788  # die beiden Laufrichtungen der Bahnen

    def bahn(start, schritte, radius=70):
        pts = [start]
        for richtung, lang in schritte:
            dx, dy = (ax, ay) if richtung == "a" else (bx, by)
            pts.append((pts[-1][0] + dx * lang, pts[-1][1] + dy * lang))
        dd = "M%s,%s" % (L.f(pts[0][0]), L.f(pts[0][1]))
        for i in range(1, len(pts) - 1):
            p, q, n = pts[i - 1], pts[i], pts[i + 1]
            l1, l2 = math.hypot(q[0] - p[0], q[1] - p[1]), math.hypot(n[0] - q[0], n[1] - q[1])
            r1, r2 = min(radius, l1 / 2), min(radius, l2 / 2)
            a = (q[0] + (p[0] - q[0]) * r1 / l1, q[1] + (p[1] - q[1]) * r1 / l1)
            c = (q[0] + (n[0] - q[0]) * r2 / l2, q[1] + (n[1] - q[1]) * r2 / l2)
            dd += " L%s,%s Q%s,%s %s,%s" % (L.f(a[0]), L.f(a[1]), L.f(q[0]), L.f(q[1]), L.f(c[0]), L.f(c[1]))
        return dd + " L%s,%s" % (L.f(pts[-1][0]), L.f(pts[-1][1])), pts

    d = (L.lin("bg", [(0, "#0a0a7c"), (.45, "#1616c4"), (1, "#0c2c94")], 600, -120, 2600, 2280)
         + L.rad("gr", [(0, "#44f03a", .95), (.45, "#1fb84a", .55), (1, "#1fb84a", 0)], vx(1) + 60, vy(1) - 380, 1250)
         + L.rad("tl", [(0, "#18a890", .55), (1, "#18a890", 0)], vx(0) - 100, vy(1) + 100, 1300)
         + L.lin("deckel", [(0, "#0a0a55"), (.6, "#12128a"), (1, "#3030b8")], 1800, -300, 2900, 900)
         + L.lin("kante", [(0, "#fff", 0), (.5, "#e8f4ff", .95), (1, "#7fe0ff", .3)], 1400, 500, 3900, 1100)
         + L.rad("kn", [(0, "#fff", 1), (.25, "#bff4ff", .8), (1, "#40d0ff", 0)], 0, 0, 90)
         + '<filter id="w1" x="-.2" y="-.2" width="1.4" height="1.4"><feGaussianBlur stdDeviation="26"/></filter>'
         + '<filter id="w2" x="-.2" y="-.2" width="1.4" height="1.4"><feGaussianBlur stdDeviation="7"/></filter>')
    b = voll("url(#bg)") + voll("url(#tl)") + voll("url(#gr)")
    # ruhige Flächen im Hintergrund, in derselben Schräglage wie die Bahnen
    for (sx, sy), wa, wb in (((380, 560), 900, 520), ((1500, 1500), 1100, 640), ((60, 1560), 620, 420)):
        p = [(sx, sy), (sx + ax * wa, sy + ay * wa), (sx + ax * wa + bx * wb, sy + ay * wa + by * wb), (sx + bx * wb, sy + by * wb)]
        b += '<path d="%s" fill="#06064e" opacity=".30" stroke="#06064e" stroke-width="90" stroke-linejoin="round"/>' % L.P(p)
    b += '<path d="M700,-500 L4300,-500 L4300,930 L3320,1010 Q3000,1020 2760,900 Z" fill="url(#deckel)"/>'
    b += '<path d="M690,-500 L2760,900 Q3000,1020 3320,1010 L4300,930" fill="none" stroke="#7fe0ff" stroke-width="26" opacity=".55" filter="url(#w1)"/>'
    b += '<path d="M690,-500 L2760,900 Q3000,1020 3320,1010 L4300,930" fill="none" stroke="url(#kante)" stroke-width="7"/>'
    bahnen_ = [((-300, 190), [("a", 900), ("b", -520), ("a", 760), ("b", 500), ("a", -520)], "#40ffa8"),
               ((-300, 1380), [("a", 520), ("b", 1040), ("a", 1500), ("b", -620), ("a", 1500)], "#38dcff"),
               ((760, 2700), [("b", 1420), ("a", 520), ("b", 760), ("a", 420), ("b", 600)], "#38dcff"),
               ((1380, 1480), [("a", 1180), ("b", 500), ("a", 620), ("b", 900)], "#40ffa8"),
               ((-300, 760), [("a", 2500), ("b", -700), ("a", 900)], "#38dcff")]
    knoten = []
    for start, schritte, farbe in bahnen_:
        dd, pts = bahn(start, schritte)
        b += '<path d="%s" fill="none" stroke="%s" stroke-width="34" opacity=".45" filter="url(#w1)" stroke-linecap="round"/>' % (dd, farbe)
        b += '<path d="%s" fill="none" stroke="%s" stroke-width="12" opacity=".85" filter="url(#w2)"/>' % (dd, farbe)
        b += '<path d="%s" fill="none" stroke="#eaffff" stroke-width="4.5" opacity=".95"/>' % dd
        knoten += pts[1:-1:2]
    for k, (kx, ky) in enumerate(knoten):
        s = 1.6 if k == 3 else 1.0
        b += '<g transform="translate(%s,%s) scale(%s)"><circle r="90" fill="url(#kn)"/>' % (L.f(kx), L.f(ky), L.f(s))
        if k % 2 == 1:
            for ang, ln in ((20, 200), (110, 120), (65, 80), (-25, 80)):
                b += '<path d="M%d,0 L0,-4 L%d,0 L0,4 Z" fill="#fff" opacity=".85" transform="rotate(%d)"/>' % (-ln, ln, ang)
        b += '<circle r="13" fill="#fff"/></g>'
    bw = 760.0
    lg = L.logo("farbig-fuer-dunkel")
    bh = bw * lg[2][3] / lg[2][2]
    b += L.einbetten(lg, 2440, 1240, bw, bh)
    speichere(aus_svg(b, d), "leiterbahn")


# ---------------------------------------------------------------- 14 Punktband
def punktband():
    """Violettblauer Verlauf, ein geschwungenes Band aus Rasterpunkten und Kugeln mit Streifen und Karos."""
    x, y = grid()
    xa = x / A
    base = ramp(np.clip(y * .70 + (1 - xa) * .30, 0, 1), [(0, "#b4bfec"), (.30, "#8c98dc"), (.55, "#5a5cc8"), (.80, "#3c2aa6"), (1, "#2a1484")])
    base = mix(base, np.broadcast_to(col("#1c1c96"), base.shape), np.exp(-((xa + .05) / .32) ** 2 - ((y + .05) / .45) ** 2) * .85)
    base = mix(base, np.broadcast_to(col("#8fa4ff"), base.shape), np.exp(-((xa - .66) / .16) ** 2 - ((y - .56) / .20) ** 2) * .45)
    out = bild(base)

    # Band aus Punkten entlang einer weichen Kurve (Catmull-Rom durch Stützpunkte)
    st = [(-400, 2300), (150, 1960), (700, 1700), (1220, 1900), (1720, 1560), (1480, 860), (1880, 500), (2360, 780), (2100, 1520),
          (2560, 1960), (3120, 1700), (3260, 900), (2900, 330), (3330, -40), (3800, -420)]
    kurve = []
    for i in range(1, len(st) - 2):
        p0, p1, p2, p3 = st[i - 1], st[i], st[i + 1], st[i + 2]
        for s in range(60):
            t = s / 60.0
            kurve.append(tuple(.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                     + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    punkte, weg, ab = "", 0.0, 21.0
    letzter = kurve[0]
    naechster = 0.0
    for i in range(1, len(kurve) - 1):
        p = kurve[i]
        weg += math.hypot(p[0] - letzter[0], p[1] - letzter[1])
        letzter = p
        if weg < naechster:
            continue
        naechster += ab
        tx, ty = kurve[i + 1][0] - kurve[i - 1][0], kurve[i + 1][1] - kurve[i - 1][1]
        ln = math.hypot(tx, ty) or 1
        nx, ny = -ty / ln, tx / ln
        fort = i / len(kurve)
        for q in range(-8, 9):
            rr = 8.2 * (1 - (abs(q) / 8.5) ** 1.6) * (.55 + .45 * math.sin(fort * 9 + q * .25) ** 2)
            if rr > 1.2:
                punkte += '<circle cx="%s" cy="%s" r="%s"/>' % (L.f(p[0] + nx * q * ab), L.f(p[1] + ny * q * ab), L.f(rr))
    d = L.lin("pk", [(0, "#2a1a8c", .55), (.45, "#9fb0ff", .55), (1, "#dfe6ff", .75)], 0, 2300, 3600, 0)
    band = aus_svg('<g fill="url(#pk)">%s</g>' % punkte, d)
    out.alpha_composite(band)

    rnd = random.Random(5)
    plan = [(3520, 1900, 430, "streifen", .5), (3700, 250, 150, "karo", .3), (3330, 430, 190, "blau", 0), (3640, 520, 210, "glas", 0), (3440, 140, 96, "streifen", 1.2),
            (3030, 410, 74, "glas", 0), (3170, 640, 118, "streifen", -.4), (2900, 760, 120, "streifen", .2), (3640, 950, 120, "karo", 1.0), (3300, 520, 54, "glas", 0),
            (2070, 440, 78, "streifen", .9), (1680, 760, 82, "streifen", -.7), (1080, 720, 64, "streifen", .4), (2700, 640, 70, "blau", 0), (2760, 690, 40, "blau", 0),
            (700, 700, 46, "blau", 0), (1180, 760, 40, "glas", 0), (1470, 690, 52, "blau", 0), (1400, 560, 44, "glas", 0), (2140, 580, 42, "blau", 0),
            (2500, 700, 58, "blau", 0), (1940, 800, 46, "blau", 0), (2280, 800, 76, "schwarz", 0), (2000, 880, 50, "glas", 0), (460, 870, 30, "blau", 0)]
    for mx, my, rad_, art, dreh in sorted(plan, key=lambda q: q[2]):
        px, py = m2p(mx, my + (1080 - my) * 0 + 540 * (art != "x") * 0)
        sp = kugel(rad_ * 2 * W / VB[2], art, dreh)
        sh = Image.new("RGBA", (sp.width * 2, sp.height * 2), (0, 0, 0, 0))
        sh.paste((20, 10, 80, 80), (sp.width // 2, sp.height // 2), sp.getchannel("A"))
        lege(out, sh.filter(ImageFilter.GaussianBlur(sp.width * .10)), px - sp.width + sp.width * .06, py - sp.height + sp.width * .16)
        lege(out, sp, px - sp.width / 2, py - sp.height / 2)
    lg = logo_png(LOGO % "mono-weiss", W * .21)
    cx, cy = m2p(2560, 1010)
    setze(out, lg, cx / W, cy / H)
    speichere(out, "punktband")


# ---------------------------------------------------------------- 15 Band
def band():
    """Pinker Lichtschweif über feinem Raster, quer durch die Mitte ein dunkles weinrotes Band, unten links das Logo."""
    x, y = grid()
    xa = x / A
    rng = np.random.default_rng(9)

    def schlieren(neigung, n, seed):
        ys = np.linspace(-.2, 1.3, n)
        vals = np.random.default_rng(seed).random(n).astype(np.float32)
        return np.interp((y + neigung * xa).ravel(), ys, vals).reshape(y.shape).astype(np.float32)

    # oben: Lichtschweif von links nach rechts oben, rechts läuft er ins Weiße aus
    mitte = .08 + .27 * xa
    schweif = np.exp(-((y - mitte) / (.07 + .13 * xa)) ** 2)
    oben = ramp(np.clip(.20 + .55 * schweif + .25 * xa * schweif, 0, 1), [(0, "#8a7582"), (.30, "#b0356a"), (.55, "#ff3d81"), (.80, "#ff9dbb"), (1, "#ffe6ee")])
    oben = mix(oben, np.broadcast_to(col("#a01e58"), oben.shape), np.exp(-((y + .02) / .10) ** 2) * (1 - xa * .5) * .8)
    oben = mix(oben, np.broadcast_to(col("#ffffff"), oben.shape), np.exp(-((xa - 1.03) / .16) ** 2 - ((y - .36) / .15) ** 2) * .95)
    unten = ramp(np.clip(xa * .85 + (y - .7) * .3, 0, 1), [(0, "#6d6470"), (.5, "#8f8492"), (.8, "#c9bfcc"), (1, "#d9cfdb")])
    raster = np.maximum(ss(.90, .97, np.abs((x * 58.0) % 1.0 - .5) * 2), ss(.90, .97, np.abs((y * 58.0) % 1.0 - .5) * 2))
    img = np.where((y < .47)[..., None], oben, unten)
    img = img + (raster * (.045 + .045 * xa))[..., None] * col("#ffffff")
    # Mitte: dunkles Band mit schrägen Schlieren
    s1 = schlieren(-.10, 46, 1) * .6 + schlieren(-.05, 120, 2) * .4
    licht = np.exp(-((xa - .42) / .30) ** 2 - ((y - .575 + .05 * (xa - .5)) / .07) ** 2)
    mitteband = ramp(np.clip(.10 + .50 * licht + (s1 - .5) * .45 * (.4 + licht), 0, 1), [(0, "#1c030d"), (.30, "#6e1034"), (.62, "#c4266a"), (1, "#ff5a96")])
    mitteband = mitteband * (1 - (ss(.72, 1.0, xa) * .75)[..., None])
    inband = ss(.470, .4712, y) * ss(.682, .6808, y)
    img = mix(img, mitteband, inband)
    img = img * (1 - (np.exp(-np.clip(.470 - y, 0, 1) / .006) * .35 * (y < .470))[..., None])
    out = bild(img)
    setze(out, logo_png(LOGO % "mono-weiss", H * .40), (.045 * A + .20) / A, .855)
    speichere(out, "band")


BILDER = {"ring": ring, "graphit": graphit, "bahnen": bahnen, "spiegelboden": spiegelboden, "welle": welle, "plakette": plakette,
          "lichtfaeden": lichtfaeden, "blasen": blasen, "wellenringe": wellenringe, "linie": linie, "karten": karten, "perlen": perlen,
          "leiterbahn": leiterbahn, "punktband": punktband, "band": band}

def uebersicht():
    """Übersichtsbild für die README: alle Hintergründe im Format 16:9 als Raster."""
    ordner = os.path.join(HERE, "08-hintergruende", "retro")
    namen = list(BILDER)
    tw, th, sp, rand = 760, 428, 5, 14
    zeilen = -(-len(namen) // sp)
    blatt = Image.new("RGB", (sp * tw + (sp + 1) * rand, zeilen * th + (zeilen + 1) * rand), (15, 15, 20))
    for k, name in enumerate(namen):
        im = Image.open(os.path.join(ordner, "16-9", "pinkstaros-retro-%s-3840x2160.jpg" % name)).convert("RGB").resize((tw, th), Image.LANCZOS)
        blatt.paste(im, (rand + (k % sp) * (tw + rand), rand + (k // sp) * (th + rand)))
    blatt.save(os.path.join(ordner, "uebersicht.jpg"), quality=88, optimize=True)
    print("uebersicht.jpg", blatt.size)


def social():
    """Banner und Link-Vorschauen für 07-social: Ausschnitte aus zwei Retro-Hintergründen rund um das Logo.
    dunkel = graphit, hell = welle (beide in den Farben von PinkStarOS)."""
    quelle = {"dunkel": ("graphit", 1920, 1105, 900), "hell": ("welle", 2688, 464, 1152)}  # Bild, Logomitte x/y, Logobreite (bei 3840 × 2160)
    ziele = [("og-image", 1200, 630, .50), ("github-social-preview", 1280, 640, .48), ("readme-banner", 1600, 400, .36), ("x-header", 1500, 500, .38),
             ("linkedin-banner", 1584, 396, .36), ("discord-banner", 960, 540, .50), ("email-signatur", 600, 200, .44)]
    for stil, (name, cx, cy, lw) in quelle.items():
        im = Image.open(os.path.join(HERE, "08-hintergruende", "retro", "16-9", "pinkstaros-retro-%s-3840x2160.jpg" % name)).convert("RGB")
        lh = lw / 2.2
        for ziel, zw, zh, anteil in ziele:
            w = min(3840.0, max(lw / anteil, lh * 1.35 * zw / zh))
            h = w * zh / zw
            x0 = min(max(cx - w / 2, 0), 3840 - w)
            y0 = min(max(cy - h / 2, 0), 2160 - h)
            aus = im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((zw, zh), Image.LANCZOS)
            aus.save(os.path.join(HERE, "07-social", "%s-%s.png" % (ziel, stil)), optimize=True)
    print("07-social: %d Bilder" % (2 * len(ziele)))


if __name__ == "__main__":
    if sys.argv[1:] == ["uebersicht"]:
        uebersicht()
        sys.exit(0)
    if sys.argv[1:] == ["social"]:
        social()
        sys.exit(0)
    nur = os.environ.get("FORMAT")
    for FMT, w, h, VB in FORMATE:
        if nur and nur != FMT:
            continue
        W, H = int(w * SKALA), int(h * SKALA)
        A = W / H
        _lc.clear()
        for name in (sys.argv[1:] or list(BILDER)):
            BILDER[name]()
