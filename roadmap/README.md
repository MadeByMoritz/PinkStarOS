# PinkStarOS — Entwicklungsroadmap

> **Stand 22.12.2026:** PinkStarOS 1.0.0 ist erschienen. Diese Seiten sind die Planung vom 17.12.2026 und bleiben als solche stehen; die Arbeitsnamen darin (Nova, Perihel, Aurora, Apsis, Umbra, Parallax, Nebel, Quasar) gibt es so nicht mehr. Was daraus geworden ist und welche Version zu 1.0.0 gehört, steht in [Was drin ist](../docs/KOMPONENTEN.md), was geprüft wurde in [Stand und Prüfungen von 1.0.0](../docs/RELEASE-1.0.0.md). Die Häkchen unten wurden nicht nachgezogen.

Stand: 17.12.2026. PinkStarOS ist das Betriebssystem von MoritzLabs auf Debian 13 (Trixie). Orbit DE ist ein eigenständiges Rust-Projekt. Diese Roadmap beschreibt Planung, nicht bereits implementierte Funktionen.

## Reihenfolge

1. [FEHLT-IN-ORBIT.md](FEHLT-IN-ORBIT.md) — wichtigste Checkliste, Bugs, fehlende Funktionen, Abnahme, Phone-Link-Schnittstellen.
2. [SYSTEM.md](SYSTEM.md) — Basissystem, Systemidentität, Pakete, ISO, Hardware.
3. [APSIS.md](projekte/APSIS.md) — APT-kompatible CLI und Systemupdates.
4. [NEBEL.md](projekte/NEBEL.md) — signiertes APT-Archiv und Build-/Release-Infrastruktur.
5. [NOVA.md](projekte/NOVA.md) — eigener Disk-Installer und Installationsmedium.
6. [PERIHEL.md](projekte/PERIHEL.md) — GRUB-Theme und eigener Rust-Bootsplash.
7. [PARALLAX.md](projekte/PARALLAX.md) — Android-Integration.
8. [AURORA.md](projekte/AURORA.md) — Ersteinrichtung.
9. [UMBRA.md](projekte/UMBRA.md) — Recovery und Backup.
10. [ZENIT.md](projekte/ZENIT.md) — Treiber und Hardware.
11. [QUASAR.md](projekte/QUASAR.md) — optionales Chromium-Branding und Browserauswahl.
12. [MORITZEDIT-NEO.md](projekte/MORITZEDIT-NEO.md) — unabhängiger grafischer Editor.
13. [NAMEN-UND-REPOS.md](NAMEN-UND-REPOS.md) — Zuständigkeiten und Namensschema.
14. [RELEASE.md](RELEASE.md) — Testmatrix, Security, Lizenzierung und Freigabe.

## Festgelegte Entscheidungen (Moritz, 17.12.2026)

- Debian 13, zunächst amd64; Debian-14-Migration erst nach stabiler Veröffentlichung und eigener Abnahme.
- APT/dpkg bleiben unverändert und voll nutzbar. Eigene CLI mit APT-Syntax, eigene Pakete über aptly; GitHub als Quelle für geprüfte Release-Artefakte, nicht als unkontrollierter System-Updater.
- Kein Software Store, kein App-Katalog, kein vorinstallierter Office-/App-Ballast. Benutzer laden Software selbst herunter oder installieren via APT.
- Browser bei Installation mitliefern bzw. auswählen: Chromium mit optionalem Skin, Chrome, Firefox oder Tor Browser; Offline-Verfügbarkeit und Weiterverteilungsrechte beachten.
- Installationsmedium startet nur Installer, keine allgemeine Live-Desktop-Edition. Recovery ist getrennt möglich.
- Eigenes GRUB-Design; eigener Bootsplash in Rust statt Plymouth als Ziel, drehender plastischer 3D-Stern im 90er-/2000er-Look.
- Eigene Ersteinrichtung, Systemupdates, Recovery, Treiberverwaltung; Android-Verbindung als eigenständige Funktion mit Orbit-Integration.
- MoritzEdit GUI/Neo bleibt eigenständig, auch falls vorinstalliert; MoritzEdit CLI nicht umbenennen.
- Bestehendes dunkles Orbit-Design und temporäre Branding-Kopien nicht unnötig umbauen.
- Keine eigenen Kernel, Bootloader, Audio-/Netzwerkstacks, Paketformate oder Dependency Resolver.

## Priorität

P0 = Voraussetzung für sicheren installierbaren Release; P1 = wichtig für vollständige 1.x-Erfahrung; P2 = später/optional. Ein Häkchen erst setzen, wenn Akzeptanzkriterien erfüllt sind. Dokumentierter Befund ist nicht automatisch reproduziert. Status pro Aufgabe: offen, in Arbeit, implementiert/ungeprüft, abgenommen, bewusst ausgeschlossen.

## Milestones

- [ ] P0: Orbit-Kernbugs/Regressionen abnehmen und bekannte offene Risiken dokumentieren.
- [ ] P0: signiertes Repo, Metapakete, minimaler reproduzierbarer Systembuild.
- [ ] P0: installierbares Medium, UEFI/BIOS, sichere Disk-Installation, erstes Booten, APT-Sicherheitsupdates.
- [ ] P0: Grafik-/Netzwerk-/Suspend-/Login-Grundtests und Rettungsweg.
- [ ] P1: Perihel, Aurora, Apsis, Zenit und Umbra integrieren.
- [ ] P1: Parallax MVP, danach Bildschirmsteuerung und erweiterte Funktionen.
- [ ] P1: Browserauswahl, optional Quasar, MoritzEdit Neo nach Reife.
- [ ] P0 vor öffentlichem Stable: Release-Tests, Signaturen, Dokumentation, Lizenzen und Supportmodell.

Die Namen neuer Komponenten sind Arbeitsnamen, keine bereits angelegten Repositories oder geprüften Marken.
