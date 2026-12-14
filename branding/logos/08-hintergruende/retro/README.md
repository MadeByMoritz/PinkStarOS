<h1 align="center">PinkStarOS – Retro-Hintergründe</h1>

<p align="center">
  Fünfzehn Hintergründe im Stil der Nullerjahre, jeder mit dem PinkStar-Logo und jeder in drei Formaten.<br>
  Alles in diesem Ordner erzeugt <a href="../../build_retro.py"><code>build_retro.py</code></a>.
</p>

---

<p align="center"><img src="uebersicht.jpg" alt="Alle 15 Hintergründe" width="100%"></p>

## Woher die Ideen kommen

Die Vorlagen waren alte Hintergrundbilder, die Hersteller auf ihren Rechnern mitgeliefert haben (Toshiba, Lenovo,
Dell, Sony, Acer, dazu ein Windows-7-Hintergrund). **Die Bilder hier sind keine Kopien davon.** Jedes ist neu
berechnet oder neu gezeichnet: gleiche Machart und Farbwelt, aber eigene Formen und eigener Aufbau. Markenzeichen
und Fotos der Vorlagen (Pfeile, Schriftzüge, Geräte, Vogel und Zweig) kommen nicht vor.

## Die Bilder

| Name | Was man sieht | Farbwelt | Logo |
|---|---|---|---|
| `ring` | seidig glänzender Ring, das Logo steht im dunklen Loch und noch einmal groß und unscharf dahinter | Blau, Türkis, Weiß | farbig |
| `graphit` | dunkle Glasflächen mit schrägen Lichtkanten, darüber Sterne in loser Reihe | Schwarz, Graphit, **Pink** | farbig |
| `bahnen` | dünne Lichtbahnen kreuzen sich in einem hellen Punkt | Schwarz nach Tiefblau | farbig |
| `spiegelboden` | schwarze Bühne, das Logo steht rechts unten und spiegelt sich | Schwarz, Grau | farbig |
| `welle` | genarbte Fläche schwingt als Welle über Weiß, auf dem Kamm eine Metallplakette mit Stern | **Pink**, Weiß | farbig |
| `plakette` | gewölbte dunkle Flächen, ein Rillenfeld läuft auf eine Chromplakette mit dem Logo zu | Schwarz, Chrom | farbig |
| `lichtfaeden` | hauchdünne Lichtfäden, heller Schein unten rechts, drei kleine Sterne | Blau | weiß |
| `blasen` | drei pralle, glänzende Blasenformen | Violett, Hellgrün, Nachtblau | weiß |
| `wellenringe` | dicht gestaffelte Ringe wie Wellen auf Wasser | Flieder, Blau, Türkis | weiß |
| `linie` | eine leuchtende Strichlinie läuft auf das weiß leuchtende Logo zu | Grau nach Weiß | weiß |
| `karten` | durchscheinende, schräg liegende Glaskarten, jede mit einem kleinen Stern; am Logo ein Lichtreflex | Schwarz, gedeckte Töne | farbig |
| `perlen` | Schwarm glänzender Kugeln über grauer Seide | Grau, Weiß, Schwarz, Hellgrün | farbig |
| `leiterbahn` | leuchtende Leiterbahnen mit Lichtpunkten an den Knoten, grüner Schein in der Ecke | Blau, Türkis, Grün | farbig |
| `punktband` | geschwungenes Band aus Rasterpunkten, Kugeln mit Streifen und Karos | Violettblau | weiß |
| `band` | Lichtschweif über feinem Raster, quer durch die Mitte ein dunkles Band, Logo unten links | **Pink**, Weinrot, Grau | weiß |

`graphit`, `welle` und `band` sind in den Farben von PinkStarOS gehalten, die übrigen behalten die Farbwelt ihrer Vorlage.

## Formate

| Ordner | Seitenverhältnis | Größe | Wofür |
|---|---|---|---|
| [`16-9`](16-9) | 16:9 | 3840 × 2160 | Fernseher, die meisten Bildschirme und Laptops |
| [`16-10`](16-10) | 16:10 | 3840 × 2400 | ältere Laptops, viele Arbeitsbildschirme |
| [`4-3`](4-3) | 4:3 | 2880 × 2160 | alte Röhren- und Flachbildschirme, Tablets |

Die Dateien heißen `pinkstaros-retro-<name>-<breite>x<höhe>.jpg` (JPEG, Qualität 93, ohne Farbunterabtastung).
Jedes Format ist eigens gerechnet und nicht beschnitten: Ringe, Kugeln und Logo sitzen jeweils passend zur Fläche.

## Neu erzeugen

```
python3 ../../build_retro.py                    # alle Bilder, alle Formate (rund eine Viertelstunde)
python3 ../../build_retro.py ring perlen        # nur diese Bilder
SKALA=0.25 FORMAT=4-3 python3 ../../build_retro.py ring   # schnelle Vorschau
python3 ../../build_retro.py uebersicht         # Übersichtsbild neu bauen
```

Gebraucht werden numpy, Pillow (`pip install -r ../../requirements.txt`) und `rsvg-convert`, dazu `build_logos.py` aus dem Logo-Ordner
und die Glyphen-SVGs der Moritz Fonts (siehe [Logo-Paket](../../README.md#neu-erzeugen)).

---

<p align="center"><sub><b>© Moritz Eckhard Nickel</b> · <a href="../../README.md">zurück zum Logo-Paket</a></sub></p>
