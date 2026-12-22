# Was in PinkStarOS 1.0.1 drin ist

PinkStarOS 1.0.1 besteht aus Debian 13 „trixie“ (amd64) und den Projekten unten. Die ISO nimmt von jedem Projekt genau die genannte Version; welche Dateien das sind, legt [`manifests/components.tsv`](https://github.com/MadeByMoritz/Kosmos/blob/v1.0.1/manifests/components.tsv) in Kosmos mit Prüfsummen fest.

| Projekt | Version | Aufgabe | Pakete |
|---|---|---|---|
| [Orbit](https://github.com/MadeByMoritz/orbit) | [1.2.0](https://github.com/MadeByMoritz/orbit/releases/tag/v1.2.0) | Desktop: Compositor, Leiste, Anmeldung, Sperrbildschirm, Einstellungen, Terminal Komet, Dateimanager, Systemmonitor, Rechner, Bildbetrachter, Starsnip, Schlüsselbund Kryorbit, Themen, Symbole, Schriften | `orbit-desktop` und 24 weitere `orbit-*`, `kryorbit` |
| [Kosmos](https://github.com/MadeByMoritz/Kosmos) | [1.0.1](https://github.com/MadeByMoritz/Kosmos/releases/tag/v1.0.1) | Installer mit Musik beim Installieren, Bau der ISO, Identität des Systems | `kosmos` (nur auf dem Medium), `pinkstaros-base` |
| [Sputnik](https://github.com/MadeByMoritz/Sputnik-Bootmanager) | [1.2.0](https://github.com/MadeByMoritz/Sputnik-Bootmanager/releases/tag/v1.2.0) | Bootmenü (GRUB-Thema) und Bootsplash | `sputnik-grub`, `sputnik-splash` |
| [DayBreak](https://github.com/MadeByMoritz/Daybreak) | [1.0.4](https://github.com/MadeByMoritz/Daybreak/releases/tag/v1.0.4) | Ersteinrichtung nach der ersten Anmeldung | `daybreak` |
| [PinkPkg](https://github.com/MadeByMoritz/PinkPkg) | [1.1.2](https://github.com/MadeByMoritz/PinkPkg/releases/tag/v1.1.2) | Pakete und Updates für Debian und PinkStarOS in einem Befehl | `pinkpkg` |
| [Zenit](https://github.com/MadeByMoritz/Zenit) | [1.3.3](https://github.com/MadeByMoritz/Zenit/releases/tag/v1.3.3) | Hardware, Treiber, Firmware, BIOS-Updates | `zenit` |
| [Sanctuary](https://github.com/MadeByMoritz/Sanctuary) | [1.4.1](https://github.com/MadeByMoritz/Sanctuary/releases/tag/v1.4.1) | Wiederherstellungspunkte, Abbilder ganzer Laufwerke, Recovery-Medium | `sanctuary`, `sanctuary-orbit` |
| [MoritzEdit](https://github.com/MadeByMoritz/MoritzEdit) | [0.3.4](https://github.com/MadeByMoritz/MoritzEdit/releases/tag/v0.3.4) | Dateimanager und Editor fürs Terminal | `mzed` |
| [MoritzEdit Neo](https://github.com/MadeByMoritz/MoritzEdit-Neo) | [1.0.2](https://github.com/MadeByMoritz/MoritzEdit-Neo/releases/tag/v1.0.2) | grafischer Editor, zur Auswahl bei der Installation | `moritzedit-neo` |
| [Moritz Fonts](https://github.com/MadeByMoritz/fonts) | [1.3](https://github.com/MadeByMoritz/fonts/releases/tag/v1.3) | Moritz Beat, Pulse, Code, Rhythm samt Kursiven | in `orbit-fonts`, im Bootmenü und in MoritzEdit Neo |

Noch nicht dabei: [StarSync](https://github.com/MadeByMoritz/StarSync), die Anbindung von Android-Geräten. Sie ist für PinkStarOS 1.1 oder 1.2 vorgesehen; bisher gibt es die Spezifikation, kein Programm.

## Sprache und Lizenz

Die Programme der Projekte oben sind in Rust geschrieben. Shell gibt es nur dort, wo das System sie verlangt: in den Skripten der Pakete, im initramfs, in den Einträgen für GRUB und im Installationsskript von mzed. Python kommt nur beim Bauen und Testen vor (ISO-Bau, Tests in virtuellen Maschinen, Bau des GRUB-Themas), nie auf dem installierten System.

Alle Projekte stehen unter der [Moritz Open License 1.0](../LICENSE). Die Rust-Bibliotheken anderer stehen unter MIT, Apache-2.0, BSD, ISC, Zlib, MPL-2.0 oder der Unicode-Lizenz; jedes Projekt nennt sie mit ihren Lizenztexten (`THIRD-PARTY-LICENSES`, bei Kosmos `packaging/third-party-licences.txt`, bei mzed in `mzed licenses`), und jedes Paket bringt diese Texte unter `/usr/share/doc/` mit. Die Pakete von Debian behalten ihre Lizenzen.

## Frühere Arbeitsnamen

Die [Planung](../roadmap/README.md) vom Dezember 2026 benutzt Arbeitsnamen, die es so nicht mehr gibt.

| Arbeitsname | Heute |
|---|---|
| Nova | Kosmos |
| Perihel | Sputnik |
| Aurora | DayBreak |
| Apsis | PinkPkg |
| Umbra | Sanctuary |
| Parallax | StarSync |
| Halo (Bildschirmfotos) | Starsnip, Teil von Orbit |
| Nebel (eigene Paketquelle) | entfallen: PinkPkg holt die Pakete aus den Releases der Projekte auf GitHub |
| Quasar (Chromium-Thema) | nicht umgesetzt |
