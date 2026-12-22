# Namen, Repositories und Zuständigkeiten

> **Stand 22.12.2026:** Die Tabelle unten ist der Vorschlag vom 17.12.2026. Die Namen und Repositories von heute stehen in [Was drin ist](../docs/KOMPONENTEN.md): Nova heißt Kosmos, Perihel Sputnik, Aurora DayBreak, Apsis PinkPkg, Umbra Sanctuary, Parallax StarSync; das Programm für Bildschirmfotos heißt Starsnip und gehört zu Orbit.

PinkStarOS von MoritzLabs, Quellorganisation MadeByMoritz. Astronomie-Thema (kurze Namen wie Orbit und Komet). Namen sind Vorschläge; Verfügbarkeit von CLI-Namen, Repository-Namen, Marken und Domains vor Festlegung prüfen. Keine neuen Repos wurden durch diese Roadmap angelegt.

| Produkt | Repo (Vorschlag bzw. vorhanden) | Aufgabe |
|---|---|---|
| PinkStarOS | PinkStarOS (vorhanden) | Distro-Build, Systemidentität, Metapakete, ISO-Konfiguration, Roadmap |
| Orbit | orbit (vorhanden) | DE, Compositor, Shell, Greeter, native Programme/Portale |
| Komet | orbit (vorhanden) | Terminal, kein neues Repo |
| MoritzEdit | MoritzEdit (vorhanden) | TUI-Editor und Dateimanager |
| Moritz Fonts | fonts (vorhanden) | Font-Quellen und Releases |
| Apsis | moritz-apsis | APT-kompatible CLI apsis und Systemupdate-Schnittstelle |
| Nebel | moritz-nebel | aptly, signierte Paketquellen, Build-/Release-Pipeline |
| Nova | moritz-nova | Installer-only ISO UI/Backend, Festplatteninstallation |
| Perihel | moritz-perihel | GRUB-Theme, Rust-Bootsplash |
| Parallax | moritz-parallax | Android-Companion, Desktop-Link, Protokoll |
| Aurora | moritz-aurora | First Boot / Willkommensassistent |
| Umbra | moritz-umbra | Recovery und Backup |
| Zenit | moritz-zenit | Hardware-, Treiber-, Firmwareintegration |
| Quasar | moritz-quasar | optionales Chromium-Theme/Integrationspaket |
| MoritzEdit Neo | MoritzEdit-Neo | eigenständiger GUI-Editor |

## Optionale sichtbare Namen für vorhandene Orbit-Apps

Keine neuen Repos oder technischen Renames erforderlich; nur sichtbare Namen nach Zustimmung. Bestehende orbit-* Binaries, .desktop-IDs, D-Bus-IDs und Konfiguration bleiben unverändert.

- **Atlas** — Dateimanager, Karten/Orientierung.
- **Spektrum** — Bild-/Videobetrachter.
- **Pulsar** — Systemmonitor (Puls des Systems; existierende externe Software mit diesem Namen beachten).
- **Kepler** — Rechner (Astronomie/Mathematik).
- **Achse** — Einstellungen, optional lieber Orbit Einstellungen für Verständlichkeit.
- **Transit** — Cast/Bildschirmübertragung.
- **Halo** — Screenshot/Bildschirmrekorder, bei Erweiterung.
- **Aphel** — Archivmanager, nur wenn später wirklich benötigt.
- **Magnetar** — Datenträgerverwaltung, optional.
- **Lumen** — Scanner/Kamera, optional.

Keine Pflicht zu weiteren nativen Apps, kein Software Store. Funktionen die gut in Orbit passen dort implementieren; eigenständige Repos nur bei getrenntem Release-/Plattform-/Sicherheitsmodell. Neue Skriptnamen nach Moritz-Konvention, technische Orbit-Namen nicht unnötig ändern.
