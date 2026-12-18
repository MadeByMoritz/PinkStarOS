# Namen, Repositories und Zuständigkeiten

PinkStarOS von MoritzLabs, Quellorganisation MadeByMoritz. Die nachstehenden Namen ersetzen die früheren Arbeitsnamen verbindlich für die Planung. Die neun Komponenten-Repositories besitzen offene Draft-PRs mit den Projektunterlagen; diese sind noch nicht gemergt. Siehe [Repository-Vorlagen](repo-vorlagen/README.md).

| Produkt | Repo (Vorschlag bzw. vorhanden) | Aufgabe |
|---|---|---|
| PinkStarOS | MadeByMoritz/PinkStarOS (vorhanden) | Distro-Build, Systemidentität, Metapakete, ISO-Konfiguration, Roadmap |
| Orbit | MadeByMoritz/orbit (vorhanden, read-only in neuen Komponenten) | DE, Compositor, Shell, Greeter, native Programme/Portale |
| Komet | orbit (vorhanden) | Terminal, kein neues Repo |
| MoritzEdit | MoritzEdit (vorhanden) | TUI-Editor und Dateimanager |
| Moritz Fonts | fonts (vorhanden) | Font-Quellen und Releases |
| PinkPkg | MadeByMoritz/PinkPkg | APT-kompatible CLI und Systemupdate-Schnittstelle für PinkStarOS |
| Eclipse | MadeByMoritz/Eclipse | Signiertes APT-Archiv, Paketbau und Release-Pipeline für PinkStarOS |
| Kosmos | MadeByMoritz/Kosmos | Installer-only ISO, UI/Backend und Festplatteninstallation für PinkStarOS |
| Sputnik Bootmanager | MadeByMoritz/Sputnik-Bootmanager | GRUB-Theme und Rust-Bootsplash für PinkStarOS |
| StarSync | MadeByMoritz/StarSync | Android-Integration und Desktop-Link für PinkStarOS |
| Daybreak | MadeByMoritz/Daybreak | First-Boot-/Ersteinrichtung für PinkStarOS |
| Sanctuary | MadeByMoritz/Sanctuary | Recovery, Backup und Wiederherstellung für PinkStarOS |
| Zenit | MadeByMoritz/Zenit | Hardware-, Treiber- und Firmwareintegration für PinkStarOS |
| MoritzEdit Neo | MadeByMoritz/MoritzEdit-Neo | Fork von MoritzEdit mit vollständiger VS-Code-ähnlicher GUI für PinkStarOS |
| Styleguide-for-all | [MadeByMoritz/Styleguide-for-all](https://github.com/MadeByMoritz/Styleguide-for-all) (privat) | Bestehender gemeinsamer Styleguide; ausschließlich lesen, kein Push, PR nur mit vorheriger Zustimmung |

Browser-Branding ist kein eigenes Repository. Keine Browser-Engine wird gepatcht oder ersetzt.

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
