<h1 align="center">Moritz Fonts in PinkStarOS</h1>

<p align="center">Die Schriften von PinkStarOS: fertige Dateien der Moritz Fonts, Version 1.3, und Moritz Groove 1.1.<br>
Quelle ist das Repo <a href="https://github.com/MadeByMoritz/fonts"><code>MadeByMoritz/fonts</code></a>; hier wird nur kopiert, nichts gebaut.</p>

---

## Die Schriften

| Schrift | Wofür in PinkStarOS | Schnitte |
|---|---|---|
| **Moritz Beat** | Oberfläche und Fließtext | ExtraLight 200, Light 300, Regular 400, Medium 500, SemiBold 600, Bold 700 |
| **Moritz Beat Italic** | Hervorhebungen im Text | dieselben sechs Gewichte |
| **Moritz Code** | Terminal, Editor, Code; auch die Unterzeile im Logo (Medium) | ExtraLight 200 bis Bold 700 in sechs Stufen |
| **Moritz Pulse** | Überschriften und große Schrift | ExtraLight 200, Regular 400, Medium 500, Bold 700, Black 900 |
| **Moritz Rhythm** | Lesetexte: die Serifenschrift zu Moritz Beat | dieselben sechs Gewichte wie Moritz Beat |
| **Moritz Rhythm Italic** | Hervorhebungen im Lesetext | dieselben sechs Gewichte |
| **Moritz Groove** | Ausweichschrift hinter den anderen: fremde Schriften (Kyrillisch, Griechisch, Arabisch, Hebräisch, Japanisch, Chinesisch, Koreanisch, Thai, Devanagari und weitere), Mathematik und Symbole | ExtraLight 200 bis Bold 700 in sechs Stufen, keine Kursive |

## Ordner

| Ordner | Inhalt |
|---|---|
| [`ttf`](ttf) | alle 35 Schnitte als TTF, **erste Wahl für die Installation** |
| [`otf`](otf) | dieselben Schnitte als OTF, dazu die sechs Schnitte von Moritz Groove (so installiert PinkStarOS sie) |
| [`variable`](variable) | je Familie eine variable Datei (Achse `wght`) |
| [`standard`](standard) | je Schrift eine einzelne Datei: Moritz Beat, Moritz Code und Moritz Rhythm in Light, Moritz Pulse in Medium |
| [`webfonts`](webfonts) | WOFF2 für Webseiten, Moritz Groove als eine variable Datei |
| [`css`](css) | `fonts.css` (verweist auf `webfonts/`), `fonts-eingebettet.css` (Schriften in der Datei enthalten) und `groove.css` (Moritz Groove, zusätzlich einzubinden) |
| [`linux`](linux/README.md) | fontconfig-Datei und Anleitung: Moritz Beat als Schrift der Oberfläche, Moritz Code als dicktengleiche Schrift, Moritz Groove dahinter für alles, was ihnen fehlt |
| [`svg`](svg) | einzelne Zeichen als SVG, nur die vier Schnitte, die die Bau-Skripte in `branding/logos` brauchen |
| [`MOL1.0.txt`](MOL1.0.txt) | Lizenztext |

Statische (`ttf`) und variable Dateien nicht zugleich installieren, und die Dateien aus `standard` nicht zusätzlich
zu den Schnitten: Der Familienname wäre sonst doppelt vergeben.

In `css/fonts.css` ist gegenüber dem Fonts-Repo nur der Pfad zu den WOFF2-Dateien angepasst (`../webfonts/`).

## Lizenz

Die Schriften stehen unter der Moritz Open License (MOL), Version 1.0. Der Text liegt unverändert in
[`MOL1.0.txt`](MOL1.0.txt), eine Übersicht steht unter <https://legal.madebymoritz.de/lizenzen>.

---

<p align="center"><sub><a href="../README.md">zurück zur Übersicht</a></sub></p>
