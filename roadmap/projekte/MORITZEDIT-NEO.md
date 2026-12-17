# MoritzEdit Neo — grafischer Editor

Eigenständiges Projekt, vorgeschlagenes Repo MadeByMoritz/MoritzEdit-Neo (alternativ MoritzEdit-GUI). Keine Umbenennung von mzed/MoritzEdit, keine harte PinkStarOS-Abhängigkeit. Optional vorinstalliert, wenn reif.

- [ ] Bestehenden Rust-Editor-Core prüfen und soweit sinnvoll als gemeinsame Library extrahieren: Buffer, Encoding/LF/CRLF, Undo/Redo, Auswahl, Syntax, Suche/Ersetzen, Dateizugriff, Recovery.
- [ ] API und Lizenz/Versionierung klären; TUI bleibt eigenständig, Neo nutzt Core statt duplizierter Logik.
- [ ] GUI: Tabs, Zeilennummern, Suche/Ersetzen, Syntaxhighlighting, Schrift/Theme, Einstellungen, Statusleiste, Tastatur-/Mausauswahl, Dialoge, Öffnen/Speichern unter.
- [ ] Sichere atomare Speicherung (Rechte/Symlinks beachten), externe Dateiänderungen, Read-only, Konfliktwarnung, ungespeicherte Daten nach Crash, große Dateien/UTF-8 und andere Encodings.
- [ ] Native Orbit-Kit-Oberfläche oder portables GUI-Backend als bewusste Architekturentscheidung; PinkStarOS-Theme, Moritz Fonts, Desktop-/MIME-Integration.
- [ ] Keine Root-GUI als Standard; privilegierte Dateibearbeitung sauber über autorisierten Helfer oder sudoedit.
- [ ] DE/EN, Linux-DEB, optional Windows; CLI mzed weiterhin separat; installierte Systempakete über APT aktualisieren.
- [ ] mzed-SIGHUP/SIGTERM-Bug zuerst im ursprünglichen Repo lösen; Tests gemeinsam für Core und getrennt für UI.
