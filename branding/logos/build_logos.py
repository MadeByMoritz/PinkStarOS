#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-MOL-1.0
"""Baut das komplette PinkStarOS-Logo-Paket.

Das Logo (Stand 14.12.2026, von Moritz ausgewählt):
  * Schriftzug  "PinkStar" in einer selbst gezeichneten, fetten Pinselschrift. Jeder Buchstabe ist ein
                Skelett aus Linien und Bögen, an dem eine breite Feder entlanggezogen wird. Keine Schriftdatei.
  * Stern       großer, gerade stehender Fünfzack mit Verlauf, Glanz und dunkler Kontur. Er steht hinter dem
                Wortende, ragt weit über die Schrift und ist unten an der Schriftkante gerade abgeschnitten.
                Links vom Stamm des r schaut nichts von ihm unter der Schrift hervor.
  * Unterzeile  OPERATING SYSTEM in Moritz Code Medium, gesperrt über die ganze Breite.

Alles in 01–07 und 10 wird hier erzeugt; diese Dateien nicht von Hand ändern.
Die Hintergründe in 08 und die Banner in 07-social baut build_retro.py aus den Retro-Hintergründen.

Voraussetzungen:
  * rsvg-convert          (Debian: apt install librsvg2-bin)
  * Python: pillow        (pip install pillow)
  * die Glyphen-SVGs der Moritz Fonts (Repo MadeByMoritz/fonts, Ordner svg/). Gesucht wird in MORITZ_FONTS_SVG,
    dann in fonts/svg im selben Repo, dann in /root/fonts/svg. Von dort wird nur gelesen.

Aufruf:  python3 build_logos.py            (alles)
         python3 build_logos.py brand      (Schritte: logos favicons app-icons social brand)
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
# Glyphen-SVGs: erst die Umgebungsvariable, dann fonts/svg im selben Repo (so liegt es im PinkStarOS-Repo),
# sonst das Fonts-Repo an seinem üblichen Ort.
_IM_REPO = ROOT.parent.parent / "fonts" / "svg"
FONTS_SVG = Path(os.environ.get("MORITZ_FONTS_SVG") or (_IM_REPO if _IM_REPO.is_dir() else "/root/fonts/svg"))
TMP = ROOT / ".tmp"

# --- Farben ---------------------------------------------------------------------------------
PINK = "#FF3D81"         # Hauptton: Stern, Unterzeile
PINK_HELL = "#FFC4D3"    # Lichtseite des Sterns
PINK_DUNKEL = "#C13A5C"  # Schattenseite des Sterns, Ende der Unterzeile
WEIN = "#7A1535"         # Kontur des Sterns
NACHT = "#3A0818"        # Schatten in Kacheln und Hintergründen
TINTE = "#0B0B0F"        # Schrift auf Hell, dunkler Grund
GRAU = "#6E6E7E"         # Lichtseite der Schrift auf Hell
HELLGRAU = "#C4C4D2"     # Schattenseite der Schrift auf Dunkel
WEISS = "#FFFFFF"
FARBEN = [
    ("pink", PINK, "Hauptton: Stern und Unterzeile"),
    ("pink-hell", PINK_HELL, "Lichtseite des Sterns"),
    ("pink-dunkel", PINK_DUNKEL, "Schattenseite des Sterns, Ende der Unterzeile"),
    ("wein", WEIN, "Kontur des Sterns"),
    ("nacht", NACHT, "Schatten in Kacheln und Hintergründen"),
    ("tinte", TINTE, "Schrift auf Hell, dunkler Grund"),
    ("grau", GRAU, "Lichtseite der Schrift auf Hell"),
    ("hellgrau", HELLGRAU, "Schattenseite der Schrift auf Dunkel"),
    ("weiss", WEISS, "Schrift auf Dunkel, heller Grund"),
]

# --- Maße des Logos -------------------------------------------------------------------------
SIZE = 78.0                      # Versalhöhe des Schriftzugs
SLANT = 0.22                     # Neigung
TRACK = 0.38                     # Abstand zwischen den Buchstaben (in Versalhöhen)
NIB = (0.135 * SIZE, -0.095 * SIZE)   # halbe Federkante
BG = 0.06 * SIZE / 2             # Mindeststärke des Strichs (halbe Linienbreite)
LUECKE = 3.5                     # freie Zone zwischen Schrift und Stern
X0 = 44.0
R = 104.0                        # Radius des Sterns
STERN_HOCH = 52.0                # Sternmitte über der Grundlinie
Y = STERN_HOCH + R * 1.085 + 12  # Grundlinie
XH = 0.66                        # x-Höhe


def f(x):
    s = "%.2f" % x
    return s.rstrip("0").rstrip(".") if "." in s else s


def P(pts, close=True):
    return "M" + " L".join("%s,%s" % (f(x), f(y)) for x, y in pts) + ("Z" if close else "")


def stops(st):
    return "".join('<stop offset="%s" stop-color="%s"%s/>' % (f(s[0]), s[1], ' stop-opacity="%s"' % f(s[2]) if len(s) > 2 else "") for s in st)


def lin(i, st, x1, y1, x2, y2):
    return ('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'
            % (i, f(x1), f(y1), f(x2), f(y2), stops(st)))


def rad(i, st, cx, cy, r):
    return ('<radialGradient id="%s" gradientUnits="userSpaceOnUse" cx="%s" cy="%s" r="%s">%s</radialGradient>'
            % (i, f(cx), f(cy), f(r), stops(st)))


# --- Buchstaben: eigene Skelette ------------------------------------------------------------
def arc(cx, cy, rx, ry, a0, a1, q=12):
    n = max(1, int(round(abs(a1 - a0) / 90.0 * q)))
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def glyph(ch):
    """Skelett eines Buchstabens: x nach rechts, y nach oben, Versalhöhe 1. Liefert (Breite, Striche)."""
    if ch == "P":
        return .52, [([(0, 0), (0, 1)], 0), ([(0, 1)] + arc(.22, .72, .30, .28, 90, -90) + [(0, .44)], 0)]
    if ch == "i":
        return 0.0, [([(0, 0), (0, XH)], 0), ([(0, .87), (0, .93)], 0)]
    if ch == "n":
        return .46, [([(0, 0), (0, XH)], 0), (arc(.23, .43, .23, .23, 180, 0) + [(.46, 0)], 0)]
    if ch == "k":
        return .43, [([(0, 0), (0, 1)], 0), ([(.40, XH), (0, .25)], 0), ([(.14, .39), (.43, 0)], 0)]
    if ch == "S":
        return .54, [(arc(.27, .75, .27, .25, 25, 270) + arc(.27, .25, .27, .25, 90, -155)[1:], 0)]
    if ch == "t":
        return .38, [([(.13, .94), (.13, .18)] + arc(.31, .18, .18, .18, 180, 290)[1:], 0), ([(0, XH), (.36, XH)], 0)]
    if ch == "a":
        return .46, [(arc(.23, .33, .23, .33, 0, 360)[:-1], 1), ([(.46, XH), (.46, 0)], 0)]
    if ch == "r":
        return .40, [([(0, 0), (0, XH)], 0), (arc(.23, .43, .23, .23, 180, 38), 0)]
    raise KeyError(ch)


def pinselwort(text, x, y):
    """Zieht die Breitfeder an den Skeletten entlang: jede Teilstrecke wird ein Parallelogramm."""
    d, cx = [], x
    nx, ny = NIB
    for ch in text:
        w, st = glyph(ch)
        for pts, closed in st:
            q = [(cx + px * SIZE + SLANT * py * SIZE, y - py * SIZE) for px, py in pts]
            seq = q + [q[0]] if closed else q
            for a, b in zip(seq, seq[1:]):
                poly = [(a[0] - nx, a[1] - ny), (a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny)]
                if sum(poly[i][0] * poly[(i + 1) % 4][1] - poly[(i + 1) % 4][0] * poly[i][1] for i in range(4)) < 0:
                    poly.reverse()
                d.append(P(poly))
        cx += w * SIZE + TRACK * SIZE
    return " ".join(d), cx - TRACK * SIZE


# --- Moritz Fonts: Glyphen aus dem Fonts-Repo -----------------------------------------------
_cache = {}


def repo_glyph(art, schnitt, ch):
    key = (art, schnitt, ch)
    if key not in _cache:
        t = (FONTS_SVG / art / schnitt / ("uni%04X.svg" % ord(ch))).read_text()
        adv = float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([-\d.]+)', t).group(1))
        ops, cur = [], (0.0, 0.0)
        for cmd, arg in re.findall(r"([MLHVQZ])([^MLHVQZ]*)", re.search(r' d="([^"]*)"', t).group(1)):
            n = [float(v) for v in re.findall(r"-?\d+\.?\d*", arg)]
            if cmd == "H":
                cmd, n = "L", [n[0], cur[1]]
            elif cmd == "V":
                cmd, n = "L", [cur[0], n[0]]
            if n:
                cur = (n[-2], n[-1])
            ops.append((cmd, n))
        _cache[key] = (adv, ops)
    return _cache[key]


def satz(text, x, base, cap, art="mono", schnitt="Medium", sperren=0.0, breite=None, anker="start"):
    """Text als Pfad. cap = Versalhöhe in px. breite: Text wird gleichmäßig auf diese Breite gesperrt.
    Liefert (Pfad, Breite)."""
    gl = [repo_glyph(art, schnitt, ch) for ch in text]
    s = cap / 700.0
    xs0 = [v for _, n in gl[0][1] for v in n[0::2]] or [0]
    xs1 = [v for _, n in gl[-1][1] for v in n[0::2]] or [gl[-1][0]]
    lsb, rsb = min(xs0), gl[-1][0] - max(xs1)
    ink = (sum(a for a, _ in gl) - lsb - rsb) * s
    gap = sperren * cap
    if breite is not None and len(gl) > 1:
        gap = (breite - ink) / (len(gl) - 1)
    total = ink + gap * (len(gl) - 1)
    cx = x - lsb * s - (total / 2 if anker == "middle" else total if anker == "end" else 0)
    d = ""
    for adv, ops in gl:
        for cmd, n in ops:
            d += cmd + " ".join("%s,%s" % (f(cx + n[i] * s), f(base - n[i + 1] * s)) for i in range(0, len(n), 2))
        cx += adv * s + gap
    return d, total


def text(t, x, base, cap, farbe, art="text", schnitt="Regular", **kw):
    return '<path d="%s" fill="%s"/>' % (satz(t, x, base, cap, art, schnitt, **kw)[0], farbe)


# --- Stern ----------------------------------------------------------------------------------
def stern_punkte(cx, cy, r, ratio=0.4):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36.0)
        rr = r if i % 2 == 0 else r * ratio
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def stern_lagen(pid, cx, cy, r, farbe):
    """Der Stern: Kontur, helle Innenlinie, Verlauf, Glanz. farbe=None → farbig, sonst einfarbig."""
    d = P(stern_punkte(cx, cy, r))
    defs = '<path id="%ss" d="%s"/>' % (pid, d)
    use = '<use xlink:href="#%ss"' % pid
    if farbe:
        return defs, '%s fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (use, farbe, farbe, f(2 * r * .085))
    defs += lin(pid + "sf", [(0, PINK_HELL), (.45, PINK), (1, PINK_DUNKEL)], cx, cy - r, cx, cy + r)
    defs += lin(pid + "sg", [(0, "#fff", .75), (1, "#fff", .09)], cx, cy - r, cx, cy + r * .05)
    defs += '<mask id="%ssm" maskUnits="userSpaceOnUse" x="-500" y="-500" width="4000" height="3000">%s fill="#fff"/></mask>' % (pid, use)
    x, y0, w, h = cx - r, cy - r, 2 * r, r * 1.05
    glanz = "M%s,%s H%s V%s Q%s,%s %s,%s Z" % (f(x), f(y0), f(x + w), f(y0 + h * .78), f(x + w / 2), f(y0 + h * 1.22), f(x), f(y0 + h * .78))
    body = '%s fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (use, WEIN, WEIN, f(2 * r * .085))
    body += '%s fill="#fff" stroke="#fff" stroke-width="%s" stroke-linejoin="round"/>' % (use, f(2 * r * .04))
    body += '%s fill="url(#%ssf)"/>' % (use, pid)
    body += '<path d="%s" fill="url(#%ssg)" mask="url(#%ssm)"/>' % (glanz, pid, pid)
    return defs, body


# --- Logo -----------------------------------------------------------------------------------
VARIANTEN = ["farbig-fuer-hell", "farbig-fuer-dunkel", "mono-schwarz", "mono-weiss", "mono-pink"]
MONO = {"mono-schwarz": TINTE, "mono-weiss": WEISS, "mono-pink": PINK}


def logo(variante, stern=True, unterzeile=True, pid="l"):
    """Liefert (defs, body, viewBox) – viewBox als (x, y, w, h)."""
    mono = MONO.get(variante)
    wd, xe = pinselwort("PinkStar", X0, Y)
    edge = NIB[0]
    sx, cy, floor = xe + 10, Y - STERN_HOCH, Y + 6
    t_l, t_r = X0 - edge - BG - 1, xe + SLANT * SIZE * .7 + edge + BG
    t_t, t_b = Y - SIZE + NIB[1] - BG - 1, Y - NIB[1] + BG + 1
    box = [t_l, t_t, t_r, t_b]
    defs = '<path id="%sw" d="%s"/>' % (pid, wd)
    wuse = '<use xlink:href="#%sw"' % pid
    body = ""
    if stern:
        sd, sb = stern_lagen(pid, sx, cy, R, mono)
        stem, top = xe - .40 * SIZE, Y - .46 * SIZE
        clip = [(-500, -500), (4000, -500), (4000, floor), (stem - SLANT * (floor - Y), floor), (stem + SLANT * (Y - top), top), (-500, top)]
        defs += sd + '<clipPath id="%sc"><path d="%s"/></clipPath>' % (pid, P(clip))
        defs += ('<mask id="%sk" maskUnits="userSpaceOnUse" x="-500" y="-500" width="4500" height="3000"><rect x="-500" y="-500" width="4500" '
                 'height="3000" fill="#fff"/>%s fill="#000" stroke="#000" stroke-width="%s" stroke-linejoin="round"/></mask>'
                 % (pid, wuse, f(2 * (BG + LUECKE))))
        body += '<g clip-path="url(#%sc)"><g mask="url(#%sk)">%s</g></g>' % (pid, pid, sb)
        box = [min(box[0], sx - .951 * R - .085 * R - 1), min(box[1], cy - R - .085 * R - 2), max(box[2], sx + .951 * R + .085 * R + 1), max(box[3], floor)]
    if mono:
        paint = mono
    else:
        st = [(0, GRAU), (1, TINTE)] if variante == "farbig-fuer-hell" else [(0, WEISS), (1, HELLGRAU)]
        defs += lin(pid + "wf", st, 0, Y - SIZE, 0, Y + 6)
        paint = "url(#%swf)" % pid
    body += '%s fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (wuse, paint, paint, f(2 * BG))
    if unterzeile:
        left = X0 - edge
        right = sx + R * .96 if stern else t_r - BG
        ud, _ = satz("OPERATING SYSTEM", left, Y + 46, 22, "mono", "Medium", breite=right - left)
        if mono:
            up = mono
        else:
            defs += lin(pid + "uf", [(0, PINK), (1, PINK_DUNKEL)], 0, Y + 24, 0, Y + 46)
            up = "url(#%suf)" % pid
        body += '<path d="%s" fill="%s"/>' % (ud, up)
        box = [min(box[0], left), box[1], max(box[2], right), Y + 46]
    pad = 14
    return defs, body, (box[0] - pad, box[1] - pad, box[2] - box[0] + 2 * pad, box[3] - box[1] + 2 * pad)


def stern_symbol(variante="farbig", pid="s"):
    """Der ganze Stern allein, Feld 256 × 256."""
    return stern_lagen(pid, 128, 135, 112, MONO.get(variante)) + ((0, 0, 256, 256),)


# --- Ausgabe --------------------------------------------------------------------------------
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="%s" width="%s" height="%s">'


def svg_doc(teil, hintergrund=None):
    defs, body, vb = teil
    bg = '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (f(vb[0]), f(vb[1]), f(vb[2]), f(vb[3]), hintergrund) if hintergrund else ""
    return (HEAD % (" ".join(f(v) for v in vb), f(vb[2]), f(vb[3]))) + "<defs>%s</defs>%s%s</svg>" % (defs, bg, body)


def einbetten(teil, x, y, w, h):
    """Ein Teil (Logo, Stern) als verschachteltes SVG in eine größere Fläche setzen, mittig eingepasst."""
    defs, body, vb = teil
    return ('<svg x="%s" y="%s" width="%s" height="%s" viewBox="%s" preserveAspectRatio="xMidYMid meet"><defs>%s</defs>%s</svg>'
            % (f(x), f(y), f(w), f(h), " ".join(f(v) for v in vb), defs, body))


def flaeche(w, h, inhalt, defs=""):
    return (HEAD % ("0 0 %d %d" % (w, h), w, h)) + "<defs>%s</defs>%s</svg>" % (defs, inhalt)


def schreibe(path, inhalt):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(inhalt)
    return path


def png(svg_path, out, w=None, h=None):
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["rsvg-convert", str(svg_path), "-o", str(out)]
    if w:
        cmd += ["-w", str(int(w))]
    if h:
        cmd += ["-h", str(int(h))]
    subprocess.run(cmd, check=True)
    return out


def pdf(svg_path, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rsvg-convert", "-f", "pdf", str(svg_path), "-o", str(out)], check=True)


def satz_dateien(ordner, name, doc, vb, groessen=(256, 512, 1024, 2048), webp=(512, 1024)):
    """SVG + PNG (längste Seite) + WebP + PDF für ein Zeichen."""
    s = schreibe(ROOT / ordner / "svg" / (name + ".svg"), doc)
    quer = vb[2] >= vb[3]
    for g in groessen:
        o = ROOT / ordner / "png" / ("%s-%dpx.png" % (name, g))
        png(s, o, w=g) if quer else png(s, o, h=g)
        if g in webp:
            (ROOT / ordner / "webp").mkdir(parents=True, exist_ok=True)
            Image.open(o).save(ROOT / ordner / "webp" / ("%s-%dpx.webp" % (name, g)), quality=92, method=6)
    pdf(s, ROOT / ordner / "pdf" / (name + ".pdf"))


def schritt_logos():
    for v in VARIANTEN:
        t = logo(v)
        satz_dateien("03-logo", "pinkstaros-logo-" + v, svg_doc(t), t[2], groessen=(256, 512, 1024, 2048, 4096))
        t = logo(v, unterzeile=False)
        satz_dateien("04-logo-ohne-unterzeile", "pinkstaros-logo-ohne-unterzeile-" + v, svg_doc(t), t[2])
        t = logo(v, stern=False, unterzeile=False)
        satz_dateien("02-schriftzug", "pinkstaros-schriftzug-" + v, svg_doc(t), t[2])
        t = logo(v, stern=False)
        satz_dateien("02-schriftzug", "pinkstaros-schriftzug-mit-unterzeile-" + v, svg_doc(t), t[2])
    for v in ["farbig", "mono-schwarz", "mono-weiss", "mono-pink"]:
        t = stern_symbol(v)
        satz_dateien("01-stern", "pinkstaros-stern-" + v, svg_doc(t), t[2], groessen=(64, 128, 256, 512, 1024, 2048))


# --- Kacheln, Favicons, App-Icons -----------------------------------------------------------
def kachel(form, farbe, n=1024, anteil=.74, pid="k"):
    """Stern auf einer Kachel. form: quadrat | abgerundet | kreis. farbe: dunkel | hell | pink."""
    rx = {"quadrat": 0, "abgerundet": n * .22, "kreis": n / 2}[form]
    defs = ""
    if farbe == "dunkel":
        defs += rad("kg", [(0, "#3A1424"), (.6, "#15090F"), (1, TINTE)], n / 2, n * .46, n * .72)
        fill, sv = "url(#kg)", "farbig"
    elif farbe == "hell":
        defs += rad("kg", [(0, WEISS), (1, "#FFE9EF")], n / 2, n * .46, n * .75)
        fill, sv = "url(#kg)", "farbig"
    else:
        defs += lin("kg", [(0, "#FF8FB0"), (.5, PINK), (1, PINK_DUNKEL)], 0, 0, 0, n)
        defs += lin("kh", [(0, "#fff", .55), (1, "#fff", .05)], 0, 0, 0, n * .5)
        fill, sv = "url(#kg)", "mono-weiss"
    body = '<rect width="%d" height="%d" rx="%s" fill="%s"/>' % (n, n, f(rx), fill)
    g = n * anteil
    if farbe == "pink":
        body += einbetten(stern_symbol("mono-schwarz", pid + "x"), (n - g) / 2, (n - g) / 2 + n * .012, g, g).replace("<svg ", '<svg opacity=".28" ', 1)
    body += einbetten(stern_symbol(sv, pid), (n - g) / 2, (n - g) / 2 - n * .01, g, g)
    if farbe == "pink":
        defs += '<clipPath id="kc"><rect width="%d" height="%d" rx="%s"/></clipPath>' % (n, n, f(rx))
        body += '<path d="M0,0 H%d V%s Q%s,%s 0,%s Z" fill="url(#kh)" clip-path="url(#kc)"/>' % (n, f(n * .40), f(n / 2), f(n * .56), f(n * .40))
    return flaeche(n, n, body, defs)


def schritt_favicons():
    o = ROOT / "05-favicon"
    o.mkdir(parents=True, exist_ok=True)
    t = stern_symbol("farbig")
    fav = schreibe(o / "favicon.svg", svg_doc(t))
    schreibe(o / "safari-pinned-tab.svg", svg_doc(stern_symbol("mono-schwarz")))
    kd = schreibe(o / "favicon-kachel-dunkel.svg", kachel("abgerundet", "dunkel"))
    schreibe(o / "favicon-kachel-hell.svg", kachel("abgerundet", "hell"))
    voll = schreibe(TMP / "kachel-voll.svg", kachel("quadrat", "dunkel"))
    mask = schreibe(TMP / "maskable.svg", kachel("quadrat", "dunkel", anteil=.56))
    for g in (16, 32, 48, 64, 96, 128, 192, 256, 512):
        png(fav, o / ("favicon-%dx%d.png" % (g, g)), w=g)
    png(voll, o / "apple-touch-icon.png", w=180)
    png(kd, o / "android-chrome-192x192.png", w=192)
    png(kd, o / "android-chrome-512x512.png", w=512)
    png(mask, o / "maskable-512x512.png", w=512)
    png(fav, o / "mstile-150x150.png", w=150)
    Image.open(o / "favicon-256x256.png").save(o / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    schreibe(o / "site.webmanifest", json.dumps({
        "name": "PinkStarOS", "short_name": "PinkStarOS",
        "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "/maskable-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
        "theme_color": TINTE, "background_color": TINTE, "display": "standalone"}, indent=2) + "\n")
    schreibe(o / "browserconfig.xml", '<?xml version="1.0" encoding="utf-8"?>\n<browserconfig><msapplication><tile>'
             '<square150x150logo src="/mstile-150x150.png"/><TileColor>%s</TileColor></tile></msapplication></browserconfig>\n' % TINTE)
    schreibe(o / "head-snippet.html", """<!-- PinkStarOS Favicons. Dateien aus diesem Ordner ins Web-Root legen. -->
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="mask-icon" href="/safari-pinned-tab.svg" color="%s">
<link rel="manifest" href="/site.webmanifest">
<meta name="msapplication-config" content="/browserconfig.xml">
<meta name="theme-color" content="%s">
<meta property="og:image" content="/og-image-dunkel.png">
""" % (PINK, TINTE))


def schritt_app_icons():
    for form in ("quadrat", "abgerundet", "kreis"):
        for farbe in ("dunkel", "hell", "pink"):
            name = "pinkstaros-app-icon-%s-%s" % (form, farbe)
            s = schreibe(ROOT / "06-app-icons" / "svg" / (name + ".svg"), kachel(form, farbe))
            for g in (256, 512, 1024):
                png(s, ROOT / "06-app-icons" / "png" / ("%s-%dpx.png" % (name, g)), w=g)


# --- Social ---------------------------------------------------------------------------------
def schritt_social():
    """Avatare und Profilbild. Banner, Link-Vorschau und alle Hintergründe kommen aus build_retro.py."""
    o = ROOT / "07-social"
    for stil in ("dunkel", "hell"):
        s = schreibe(TMP / "av.svg", kachel("quadrat", stil))
        for g in (500, 1000):
            png(s, o / ("avatar-%s-%dpx.png" % (stil, g)), w=g)
    s = schreibe(TMP / "pb.svg", svg_doc(stern_symbol("farbig")))
    for g in (500, 1000):
        png(s, o / ("profilbild-transparent-%dpx.png" % g), w=g)


# --- Brand-Tafeln ---------------------------------------------------------------------------
BRETT = "#0F0F14"
FELD = "#17171F"


def titel(t, x, y, cap=15, farbe="#8B8B98"):
    return text(t.upper(), x, y, cap, farbe, "mono", "Medium", sperren=.22)


def schritt_brand():
    o = ROOT / "10-brand"
    o.mkdir(parents=True, exist_ok=True)
    schreibe(o / "farben.css", ":root {\n" + "".join("  --pso-%s: %s; /* %s */\n" % (n, c, d) for n, c, d in FARBEN)
             + "  --pso-stern: linear-gradient(180deg, %s, %s 45%%, %s);\n  --pso-unterzeile: linear-gradient(180deg, %s, %s);\n"
               "  --pso-font-unterzeile: 'Moritz Code', ui-monospace, monospace;\n}\n" % (PINK_HELL, PINK, PINK_DUNKEL, PINK, PINK_DUNKEL))
    schreibe(o / "farben.json", json.dumps({"marke": "PinkStarOS", "farben": [{"name": n, "hex": c, "wofuer": d} for n, c, d in FARBEN]},
                                            indent=2, ensure_ascii=False) + "\n")

    # Übersicht
    W, H = 2400, 1800
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BRETT)
    b += titel("PinkStarOS · Logo", 80, 96)
    b += '<rect x="80" y="130" width="1100" height="560" rx="14" fill="%s"/>' % TINTE + einbetten(logo("farbig-fuer-dunkel", pid="a"), 170, 190, 920, 440)
    b += '<rect x="1220" y="130" width="1100" height="560" rx="14" fill="#fff"/>' + einbetten(logo("farbig-fuer-hell", pid="b"), 1310, 190, 920, 440)
    b += text("auf dunklem Grund", 80, 736, 17, "#A3A3B2") + text("auf hellem Grund", 1220, 736, 17, "#A3A3B2")
    b += titel("Farben", 80, 850)
    for k, (n, c, d) in enumerate(FARBEN):
        x = 80 + k * 250
        b += '<rect x="%d" y="880" width="226" height="170" rx="12" fill="%s" stroke="#30303C" stroke-width="2"/>' % (x, c)
        b += text(n, x, 1092, 17, "#fff", "text", "Medium") + text(c, x, 1124, 15, "#A3A3B2", "mono", "Regular")
    b += titel("Stern und Favicon", 80, 1250)
    b += '<rect x="80" y="1280" width="1100" height="430" rx="14" fill="%s"/>' % FELD
    x = 130
    for k, g in enumerate((300, 160, 96, 64, 32, 16)):
        b += einbetten(stern_symbol("farbig", "f%d" % k), x, 1640 - g, g, g)
        b += text(str(g), x + g / 2, 1684, 13, "#8B8B98", "mono", "Regular", anker="middle")
        x += g + 46
    b += titel("Einfarbig", 1220, 1250)
    for k, (v, bg) in enumerate((("mono-weiss", TINTE), ("mono-schwarz", "#fff"), ("mono-pink", "#fff"), ("mono-weiss", PINK))):
        x, y = 1220 + (k % 2) * 560, 1280 + (k // 2) * 222
        b += '<rect x="%d" y="%d" width="540" height="208" rx="14" fill="%s"/>' % (x, y, bg) + einbetten(logo(v, pid="m%d" % k), x + 60, y + 24, 420, 160)
    s = schreibe(TMP / "uebersicht.svg", flaeche(W, H, b))
    png(s, o / "brand-uebersicht.png", w=W)
    pdf(s, o / "brand-uebersicht.pdf")

    # Farbvarianten
    W, H = 2400, 1180
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BRETT) + titel("Farbvarianten", 80, 96)
    felder = [("farbig-fuer-dunkel", TINTE), ("farbig-fuer-hell", "#fff"), ("mono-weiss", PINK), ("mono-schwarz", "#F4F4F8"), ("mono-pink", "#fff"), ("mono-weiss", TINTE)]
    for k, (v, bg) in enumerate(felder):
        x, y = 80 + (k % 3) * 760, 130 + (k // 3) * 500
        b += '<rect x="%d" y="%d" width="720" height="400" rx="14" fill="%s"/>' % (x, y, bg) + einbetten(logo(v, pid="v%d" % k), x + 70, y + 50, 580, 300)
        b += text(v, x, y + 446, 17, "#A3A3B2", "mono", "Regular")
    png(schreibe(TMP / "varianten.svg", flaeche(W, H, b)), o / "farbvarianten.png", w=W)

    # Logo-Familie
    W, H = 2400, 900
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BRETT) + titel("Die Teile", 80, 96)
    teile = [("Stern", stern_symbol("farbig", "t0"), 380), ("Schriftzug", logo("farbig-fuer-dunkel", stern=False, unterzeile=False, pid="t1"), 560),
             ("Logo ohne Unterzeile", logo("farbig-fuer-dunkel", unterzeile=False, pid="t2"), 620), ("Logo", logo("farbig-fuer-dunkel", pid="t3"), 620)]
    x = 80
    for name, t, bw in teile:
        b += '<rect x="%d" y="130" width="%d" height="620" rx="14" fill="%s"/>' % (x, bw, TINTE) + einbetten(t, x + 40, 190, bw - 80, 500)
        b += text(name, x, 800, 19, "#fff", "text", "Medium")
        x += bw + 20
    png(schreibe(TMP / "familie.svg", flaeche(W, H, b)), o / "logo-familie.png", w=W)

    # Schutzraum und Mindestgrößen
    W, H = 2400, 900
    d, body, vb = logo("farbig-fuer-hell", pid="z")
    m = 22 * 2.0  # Schutzraum: zwei Versalhöhen der Unterzeile
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BRETT) + titel("Schutzraum und Mindestgrößen", 80, 96)
    b += '<rect x="80" y="130" width="1200" height="640" rx="14" fill="#fff"/>'
    sc = 1000 / (vb[2] + 2 * m)
    b += ('<svg x="180" y="%s" width="1000" height="%s" viewBox="%s %s %s %s"><defs>%s</defs><rect x="%s" y="%s" width="%s" height="%s" fill="#FFE9EF"/>'
          '<rect x="%s" y="%s" width="%s" height="%s" fill="#fff" stroke="%s" stroke-width="1.2" stroke-dasharray="6 5"/>%s</svg>'
          % (f(450 - (vb[3] + 2 * m) * sc / 2), f((vb[3] + 2 * m) * sc), f(vb[0] - m), f(vb[1] - m), f(vb[2] + 2 * m), f(vb[3] + 2 * m), d,
             f(vb[0] - m), f(vb[1] - m), f(vb[2] + 2 * m), f(vb[3] + 2 * m), f(vb[0]), f(vb[1]), f(vb[2]), f(vb[3]), PINK, body))
    b += text("Rundum frei bleiben zwei Versalhöhen der Unterzeile.", 80, 820, 17, "#A3A3B2")
    b += '<rect x="1320" y="130" width="1000" height="640" rx="14" fill="%s"/>' % FELD
    y = 210
    for name, t, bw, hinweis in (("Logo", logo("farbig-fuer-dunkel", pid="g0"), 200, "mindestens 200 px breit (Druck 40 mm)"),
                                 ("Logo ohne Unterzeile", logo("farbig-fuer-dunkel", unterzeile=False, pid="g1"), 120, "mindestens 120 px breit (Druck 25 mm)"),
                                 ("Stern", stern_symbol("farbig", "g2"), 16, "ab 16 px, darunter nicht verwenden")):
        b += einbetten(t, 1380, y, bw, 110) + text(name, 1640, y + 44, 19, "#fff", "text", "Medium") + text(hinweis, 1640, y + 84, 15, "#A3A3B2")
        y += 180
    png(schreibe(TMP / "schutz.svg", flaeche(W, H, b)), o / "schutzraum-und-mindestgroessen.png", w=W)

    # So nicht
    W, H = 2400, 760
    b = '<rect width="%d" height="%d" fill="%s"/>' % (W, H, BRETT) + titel("So nicht", 80, 96)
    falsch = [("nicht verzerren", 'transform="translate(%s,76) scale(1.18,.62)"', "farbig-fuer-hell", "#fff"), ("nicht drehen", 'transform="rotate(-9 270 200)"', "farbig-fuer-hell", "#fff"),
              ("dunkle Schrift nicht auf Dunkel", "", "farbig-fuer-hell", TINTE), ("nicht auf unruhigen Grund", "", "farbig-fuer-hell", "url(#karo)")]
    defs = '<pattern id="karo" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#FFC233"/><rect width="22" height="22" fill="#19C3F5"/><rect x="22" y="22" width="22" height="22" fill="#7B4DFF"/></pattern>'
    for k, (name, tr, v, bg) in enumerate(falsch):
        x = 80 + k * 570
        inner = einbetten(logo(v, pid="n%d" % k), 50, 60, 440, 280)
        if "scale" in tr:
            tr = tr % f(-48)
        b += '<svg x="%d" y="130" width="540" height="400" viewBox="0 0 540 400"><rect width="540" height="400" rx="14" fill="%s"/><g %s>%s</g></svg>' % (x, bg, tr, inner)
        b += '<circle cx="%d" cy="172" r="40" fill="%s"/>' % (x + 492, BRETT)
        b += '<path d="M%d,154 l36,36 m0,-36 l-36,36" stroke="#E5484D" stroke-width="9" stroke-linecap="round" fill="none"/>' % (x + 474)
        b += text(name, x, 584, 17, "#fff", "text", "Medium")
    png(schreibe(TMP / "falsch.svg", flaeche(W, H, b, defs)), o / "falsch.png", w=W)


SCHRITTE = {"logos": schritt_logos, "favicons": schritt_favicons, "app-icons": schritt_app_icons, "social": schritt_social, "brand": schritt_brand}

if __name__ == "__main__":
    if not FONTS_SVG.is_dir():
        sys.exit("Glyphen-SVGs der Moritz Fonts nicht gefunden: %s (MORITZ_FONTS_SVG setzen)" % FONTS_SVG)
    for name in (sys.argv[1:] or list(SCHRITTE)):
        print("…", name, flush=True)
        SCHRITTE[name]()
    shutil.rmtree(TMP, ignore_errors=True)
    print("fertig")
