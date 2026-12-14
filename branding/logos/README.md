<p align="center"><img src="07-social/readme-banner-dunkel.png" alt="PinkStarOS" width="100%"></p>

<h1 align="center">PinkStarOS – Logo-Paket</h1>

<p align="center">
  Das PinkStarOS-Logo in allen Farben, Größen und Formaten, dazu Favicons, App-Icons,
  Social-Media-Bilder, Hintergründe und die Regeln.<br>
  Logos, Favicons, App-Icons und Brand-Tafeln erzeugt <a href="build_logos.py"><code>build_logos.py</code></a>, die Hintergründe und Banner <a href="build_retro.py"><code>build_retro.py</code></a>.
</p>

---

<p align="center"><img src="10-brand/brand-uebersicht.png" alt="Brand-Übersicht" width="100%"></p>

## Inhalt

1. [Das Logo](#das-logo)
2. [Ordner](#ordner)
3. [Farbvarianten](#farbvarianten)
4. [Größen und Formate](#größen-und-formate)
5. [Welche Datei wofür?](#welche-datei-wofür)
6. [Retro-Hintergründe](#retro-hintergründe)
7. [Favicons auf einer Website](#favicons-auf-einer-website)
8. [Farben und Schrift](#farben-und-schrift)
9. [Regeln](#regeln)
10. [Neu erzeugen](#neu-erzeugen)

## Das Logo

<p align="center"><img src="10-brand/logo-familie.png" alt="Stern, Schriftzug, Logo ohne Unterzeile, Logo" width="100%"></p>

| Teil | Aufbau |
|---|---|
| **Stern** | Gerade stehender Fünfzack mit Verlauf von hellem zu dunklem Pink, Glanzfläche oben, heller Innenlinie und weinroter Kontur. Sieht nach 3D aus, ist aber eine flache Zeichnung aus Verläufen. |
| **Schriftzug** | „PinkStar“ in einer selbst gezeichneten, fetten Pinselschrift. Jeder Buchstabe ist ein Skelett aus Linien und Bögen, an dem eine breite Feder entlanggezogen wird. Es steckt keine Schriftdatei darin. |
| **Unterzeile** | OPERATING SYSTEM in **Moritz Code Medium**, so weit gesperrt, dass sie von der Kante des P bis zur rechten Sternspitze reicht. |
| **Logo** | Der Stern steht hinter dem Wortende und ragt weit über die Schrift. Unten ist er an der Schriftkante gerade abgeschnitten, und links vom Stamm des r schaut nichts von ihm hervor. Zwischen Schrift und Stern bleibt eine schmale freie Zone, die durchsichtig ist. |

Das Vorbild für den Stil sind Logos der Nullerjahre (Red Star OS, Windows Vista): Verlauf, Glanz, Kontur.
Der Aufbau stammt aus einer Skizze von Moritz. Es werden keine fremden Logos, Formen oder Schriften übernommen.

## Ordner

| Ordner | Inhalt |
|---|---|
| [`01-stern`](01-stern) | nur der Stern: farbig, mono schwarz / weiß / pink |
| [`02-schriftzug`](02-schriftzug) | nur „PinkStar“, mit und ohne Unterzeile: 5 Farbvarianten |
| [`03-logo`](03-logo) | Stern + Schriftzug + Unterzeile: 5 Farbvarianten (**Standard**) |
| [`04-logo-ohne-unterzeile`](04-logo-ohne-unterzeile) | Stern + Schriftzug, für kleine Flächen: 5 Farbvarianten |
| [`05-favicon`](05-favicon) | komplettes Favicon-Set mit `head-snippet.html` |
| [`06-app-icons`](06-app-icons) | Quadrat / abgerundet / Kreis, jeweils dunkel / hell / pink |
| [`07-social`](07-social) | OG-Bild, GitHub, README-Banner, X, LinkedIn, Discord, E-Mail-Signatur (Ausschnitte aus den Hintergründen `graphit` und `welle`), dazu Avatare und Profilbild |
| [`08-hintergruende/retro`](08-hintergruende/retro/README.md) | 15 Hintergründe im Stil der Nullerjahre, je in 16:9, 16:10 und 4:3 |
| [`10-brand`](10-brand) | Brand-Übersicht (PNG + PDF), Farbvarianten, Schutzraum und Mindestgrößen, „So nicht“, `farben.css`, `farben.json` |
| [`build_logos.py`](build_logos.py) | erzeugt `01`–`06`, die Avatare in `07` und `10` neu |
| [`build_retro.py`](build_retro.py) | erzeugt `08-hintergruende/retro` und die Banner in `07-social` neu |

## Farbvarianten

<p align="center"><img src="10-brand/farbvarianten.png" alt="Farbvarianten" width="100%"></p>

| Endung | Aussehen | Wofür |
|---|---|---|
| `farbig-fuer-hell` | Schrift dunkel (Grau nach Tinte), Stern und Unterzeile pink | **Standard** auf Weiß und hellen Flächen |
| `farbig-fuer-dunkel` | Schrift weiß (Weiß nach Hellgrau), Stern und Unterzeile pink | **Standard** auf dunklem Grund |
| `mono-weiss` | alles weiß | auf Pink, auf Fotos |
| `mono-schwarz` | alles `#0B0B0F` | Schwarz-Weiß-Druck, Stempel, Gravur |
| `mono-pink` | alles `#FF3D81` | einfarbig auf Hell |

Den Stern gibt es einmal farbig (`pinkstaros-stern-farbig`), weil er auf Hell und Dunkel gleich funktioniert.
In den einfarbigen Fassungen trennt die freie Zone die Schrift vom Stern.

## Größen und Formate

| Unterordner | Format | Größen |
|---|---|---|
| `svg/` | Vektor, **erste Wahl** | beliebig |
| `png/` | Pixel mit Transparenz | 256, 512, 1024, 2048 px (längste Seite); Logo zusätzlich 4096 px, Stern zusätzlich 64 und 128 px |
| `webp/` | Pixel, klein | 512, 1024 px |
| `pdf/` | Vektor für Druck | beliebig |

## Welche Datei wofür?

| Zweck | Datei |
|---|---|
| Website-Kopf, heller Grund | `03-logo/svg/pinkstaros-logo-farbig-fuer-hell.svg` |
| Website-Kopf, dunkler Grund | `03-logo/svg/pinkstaros-logo-farbig-fuer-dunkel.svg` |
| schmale Leisten, Fußzeilen | `04-logo-ohne-unterzeile/svg/…` |
| Startmenü, Taskleiste, Symbol in der Oberfläche | `01-stern/svg/pinkstaros-stern-farbig.svg` |
| Startbildschirm (Plymouth, GRUB) | `08-hintergruende/retro/16-9/pinkstaros-retro-spiegelboden-3840x2160.jpg` |
| Desktop-Hintergrund | einer der 15 aus `08-hintergruende/retro`, zum Beispiel `ring` oder `graphit` |
| Profilbild | `07-social/avatar-dunkel-1000px.png` |
| Link-Vorschau | `07-social/og-image-dunkel.png` |
| Druck einfarbig | `03-logo/pdf/pinkstaros-logo-mono-schwarz.pdf` |

## Retro-Hintergründe

<p align="center"><img src="08-hintergruende/retro/uebersicht.jpg" alt="Die 15 Retro-Hintergründe" width="100%"></p>

Fünfzehn Hintergründe in der Machart alter Hersteller-Hintergründe: glänzende Ringe, Lichtbahnen, Chromplaketten,
Blasen und Kugeln. Jeder liegt in 16:9, 16:10 und 4:3 vor. Beschreibung und Herkunft der Ideen stehen in
[`08-hintergruende/retro/README.md`](08-hintergruende/retro/README.md).

## Favicons auf einer Website

Die Dateien aus [`05-favicon`](05-favicon) ins Web-Root legen und den Inhalt von
[`head-snippet.html`](05-favicon/head-snippet.html) in den `<head>` übernehmen.
Das Favicon ist der Stern allein; er bleibt bis 16 px erkennbar.

## Farben und Schrift

| Name | Wert | CSS | Wofür |
|---|---|---|---|
| Pink | `#FF3D81` | `--pso-pink` | Hauptton: Stern und Unterzeile |
| Pink hell | `#FFC4D3` | `--pso-pink-hell` | Lichtseite des Sterns |
| Pink dunkel | `#C13A5C` | `--pso-pink-dunkel` | Schattenseite des Sterns, Ende der Unterzeile |
| Wein | `#7A1535` | `--pso-wein` | Kontur des Sterns |
| Nacht | `#3A0818` | `--pso-nacht` | Schatten in Kacheln und Hintergründen |
| Tinte | `#0B0B0F` | `--pso-tinte` | Schrift auf Hell, dunkler Grund |
| Grau | `#6E6E7E` | `--pso-grau` | Lichtseite der Schrift auf Hell |
| Hellgrau | `#C4C4D2` | `--pso-hellgrau` | Schattenseite der Schrift auf Dunkel |
| Weiß | `#FFFFFF` | `--pso-weiss` | Schrift auf Dunkel, heller Grund |

Alle Werte stehen in [`10-brand/farben.css`](10-brand/farben.css) und [`10-brand/farben.json`](10-brand/farben.json).
Das Pink `#FF3D81` ist das Pink von Made by Moritz, das dunkle `#C13A5C` kommt von MoritzLabs.

Schrift: Der Schriftzug ist gezeichnet und braucht keine Schriftdatei. Die Unterzeile ist Moritz Code Medium
(Moritz Open License 1.0), im Logo in Pfade umgewandelt. Für Texte rund um PinkStarOS gelten die Moritz Fonts:
Moritz Pulse für Überschriften, Moritz Beat für Text, Moritz Code für Code.

## Regeln

<p align="center"><img src="10-brand/schutzraum-und-mindestgroessen.png" alt="Schutzraum und Mindestgrößen" width="100%"></p>

* **Schreibweise:** im Text immer **PinkStarOS**, ein Wort, P, S und OS groß. Im Logo steht „PinkStar“ über „OPERATING SYSTEM“.
* **Schutzraum:** rundum zwei Versalhöhen der Unterzeile frei lassen.
* **Mindestgröße:** Logo 200 px breit (Druck 40 mm), ohne Unterzeile 120 px (25 mm), Stern 16 px.
* **Grund:** `farbig-fuer-hell` nur auf hellen, `farbig-fuer-dunkel` nur auf dunklen Flächen. Auf Pink und auf Fotos `mono-weiss`.

<p align="center"><img src="10-brand/falsch.png" alt="So nicht" width="100%"></p>

* Nicht verzerren, nicht drehen, nicht umfärben (außer den mitgelieferten Varianten).
* Keine zusätzlichen Schatten, Konturen oder Effekte.
* Stern und Schriftzug nicht gegeneinander verschieben.

## Neu erzeugen

```
python3 build_logos.py            # alles
python3 build_logos.py brand      # einzelne Schritte: logos favicons app-icons social brand
```

Gebraucht werden `rsvg-convert` (Debian: `apt install librsvg2-bin`), Pillow und die Glyphen-SVGs der
Moritz Fonts (Repo `MadeByMoritz/fonts`, Ordner `svg/`). Gesucht wird erst in der Umgebungsvariable
`MORITZ_FONTS_SVG`, dann in `fonts/svg` im selben Repo, dann in `/root/fonts/svg`. Von dort wird nur gelesen.

Die Hintergründe baut `python3 build_retro.py` (braucht zusätzlich numpy; rund eine Viertelstunde für alle 45 Bilder),
danach schneidet `python3 build_retro.py social` die Banner für `07-social` aus `graphit` und `welle`.

Alle Maße des Logos stehen oben in `build_logos.py` (Versalhöhe, Neigung, Buchstabenabstand, Federbreite,
Sternradius, Lage des Sterns). Wer das Logo ändern will, ändert sie dort und baut neu.

---

<p align="center"><sub><b>© Moritz Eckhard Nickel</b> · <a href="../../README.md">zurück zur Übersicht</a></sub></p>
