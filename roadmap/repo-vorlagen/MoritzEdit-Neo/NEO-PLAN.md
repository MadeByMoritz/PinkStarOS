# MoritzEdit Neo — grafischer Editor

Eigenständiger Fork `MadeByMoritz/MoritzEdit-Neo` von `MadeByMoritz/MoritzEdit`. Keine Umbenennung von `mzed`/MoritzEdit, keine harte PinkStarOS-Abhängigkeit außerhalb von Theme und Packaging. Optional vorinstalliert, erst nach Reife.

## Repository- und Forkmodell

- [ ] Fork mit sichtbarer Upstream-Beziehung zu `MadeByMoritz/MoritzEdit`.
- [ ] `origin` auf `MoritzEdit-Neo`, `upstream` auf `MoritzEdit`.
- [ ] TUI, CLI `mzed` und GUI weiterhin als klar getrennte Binaries/Pakete.
- [ ] Gemeinsame Rust-Editor-Core-Library aus dem Upstream extrahieren.
- [ ] Keine GUI-only-Duplizierung von Buffer-, Encoding-, Undo-, Syntax- oder Dateizugriffslogik.
- [ ] Core in semantisch versionierte Library oder Workspace-Pakete aufteilen.
- [ ] Upstream-Changelogs und -Lizenz nachziehen.
- [ ] Release-/Compatibilitymatrix für MoritzEdit, Neo und `mzed` führen.

## Editor-Workspace

- [ ] Mehrfenster-/Workspace-Funktion mit erkennbarer Workspace-Sitzung.
- [ ] Mehrere Root-Folder/Arbeitsbereiche in einer Window-Sitzung.
- [ ] Dateien als Tabs, Split-Editoren und Editor-Gruppen.
- [ ] Seitliche und vertikale Splits ohne Layoutverlust bei Fensterskalierung.
- [ ] Drag-and-Drop von Tabs und Dateien.
- [ ] Zwischen Tabs per Tastatur wechseln.
- [ ] Zuletzt geöffnete Dateien und Workspace wiederherstellen.
- [ ] Favoriten-/Pinned-Dateien und kürzlich verwendete Ordner.
- [ ] Aktiven Ordner, Branch, Sprache, Encoding, LF/CRLF und Position in Statusleiste anzeigen.
- [ ] Datei-/Ordner-Such-Dialog mit Filter, Ersatzvorschau und externem Arbeitsverzeichnis.
- [ ] Glob-/Black-List für große Ordner, Build- und VCS-Verzeichnisse.
- [ ] Workspace-Datei als sichtbare Datenstruktur oder proprietäres Format dokumentieren.

## Dateibaum und Dateisystem

- [ ] Hierarchischer Projektbaum mit Ordner-Expand, Sortierung und Filter.
- [ ] Neue Datei, neuer Ordner, Umbenennen, Löschen, Verschieben und Kopieren.
- [ ] Warnung vor destruktivem Löschen und Möglichkeit zum Papierkorb.
- [ ] Dateizuordnungs- und MIME-Erkennung.
- [ ] Hidden-Files opt-in.
- [ ] Freigabe-/VFS-Fehler übersichtlich anzeigen.
- [ ] Externe Dateiänderungen erkennen und Konfliktlösung anbieten.
- [ ] Read-only-Dateien mit sichtbarer Kennzeichnung.
- [ ] Symbolische Links nicht ungeprüft folgen.
- [ ] Rechte, Besitz und Symlink-Konflikte vor dem Schreiben prüfen.
- [ ] Netzwerk-/Remotefilesysteme erst durch explizite Backend-Abgrenzung unterstützen.
- [ ] Keine Root-/Systemdateien als Standardaktion anbieten.

## Texteditor

- [ ] Mehrstufiges Undo/Redo inklusive Cursor-/Auswahlzustand.
- [ ] UTF-8, UTF-16, UTF-32 und weitere deklarierte Encodings mit Konvertierung.
- [ ] LF/CRLF und optional finales Newline erhalten.
- [ ] Großer ungespeicherter und unspeicherbarer Dateifallback.
- [ ] Zeilennummern, Ruler, Whitespace- und Wrap-Anzeige.
- [ ] Minimap optional.
- [ ] Mehrfach-Cursor und Auswahl.
- [ ] Box-/Spaltenauswahl.
- [ ] Code-Folding.
- [ ] Inlay- und Marker-Hook für Sprachserver.
- [ ] Bracket-Pair-Farben und Matching.
- [ ] Automatisches Einrücken, Tabs/Spaces und Newline-Einstellungen je Sprache.
- [ ] Mehrsprachiges Syntaxhighlighting über etablierte Highlighter.
- [ ] Token-, Theme- und Kontrastdefinitionen aus gemeinsamen Styleguides.
- [ ] Suche in Dateien, reguläre Ausdrücke und Ersatzvorschau.
- [ ] Schnellsuche, Go-to-Line, Go-to-Definition und Symbolsuche.
- [ ] Breadcrumbs, Outline und aktuelle Klassen-/Funktionserkennung.
- [ ] Sehr große Dateien als separaten Modus ohne vollständige Syntax-/Volltextanalyse behandeln.
- [ ] Dateiänderungen bei Crashes über Crash-/Recovery-Daten wiederherstellen.

## Sichere Speicherung

- [ ] Atomic-Write über temporäre Datei und `rename`.
- [ ] Umgebungsrechte vor dem Schreiben erneut prüfen.
- [ ] Symlinks nicht still in Zieldateien folgen.
- [ ] Read-only- und Fremdänderungs-Konflikte sichtbar lösen.
- [ ] Save-As mit expliziter Ziel-, Encoding- und Line-End-Auswahl.
- [ ] Backup-Datei/-Recovery bei Crash oder Stromausfall.
- [ ] Prüfsumme oder Modifikationsbasis gegen externe Änderungen.
- [ ] Keine ungesicherten Daten still verwerfen.
- [ ] Root-Dateien nur per explizitem autorisierten Helper oder `sudoedit`.
- [ ] Keine Root-GUI als Standard-Workflow.

## VS-Code-ähnliche Oberfläche

- [ ] Activity Bar für Explorer, Suche, Source Control, Extensions, Debug, Terminal und Einstellungen.
- [ ] Primary-, Secondary- und Bottom-Panels mit anpassbarer Anordnung.
- [ ] Command Palette.
- [ ] Tastatur-Shortcut-Konfigurator mit Konfliktanzeige.
- [ ] Welcome-Page mit Workspace-, Datei- und Projektaktionen.
- [ ] Settings-Editor mit Suche, Schema und JSON-/TOML-Ansicht.
- [ ] Theme-Auswahl, Graphit/Pink-Standard und Dark-only-Default.
- [ ] Extensions-/Plugin-Verwaltung als spätere, lizenzgeprüfte Architektur.
- [ ] keine Telemetrie und keine proprietäre Store-/Marketplace-Verpflichtung.
- [ ] Marktplatz nur wenn separat freigegeben und Datenschutzmodell vorhanden.
- [ ] Native Menüs, Kontextmenüs und Systemdialoge.
- [ ] Statusleiste mit Git, Fehler, Warnungen, Encodings und Line/Column.
- [ ] Notifications mit Text, Aktionen, Dismiss und nicht-blockierendem Fallback.
- [ ] Im-/Export von Workspace-Settings.

## Terminal

- [ ] Integriertes Terminal mit Shellauswahl.
- [ ] Mehrere Terminal-Tabs und Split-Terminals.
- [ ] Shell-Fokus, Scrollback, Copy/Paste und Textsuche.
- [ ] Unicode/Emoji/RTL/CJK.
- [ ] Farb- und Sixel-Grenzen dokumentieren.
- [ ] Shell-Prozesse dürfen keine GUI-Root-Rechte erlangen.
- [ ] Terminal löst keine `SIGHUP`-/Zombie-Regressionsfehler aus.
- [ ] Command-/Task-Ausführung über deklarative Konfiguration.
- [ ] Task-Ausgabe mit Filtern, Stop und wiederholbarem Exit-Status.

## Source Control

- [ ] Git-Status, Branch, Diff, Stage, Commit und Push/Pull.
- [ ] Kein automatischer Commit/Push ohne sichtbare Aktion.
- [ ] Credential-/Signing-Status anzeigen.
- [ ] Merge-Konfliktansicht mit Auswahl links/rechts/combined.
- [ ] Stash-/Branch-/Remote-Verwaltung als getrennte Bereiche.
- [ ] Keine Geheimnisse in Commits oder Diffs ausgeben.
- [ ] Blame-/History-/Diff-Ansicht.
- [ ] Line-Arbeitsbaum im separaten Prozess.

## Debugger

- [ ] DAP-/LLDB-/GDB-fähiges Debugger-Modell vorbereiten.
- [ ] Breakpoints, Watch, Call Stack, Locals, Threads und Console.
- [ ] Start-/Attach-/Launch-Konfigurationen.
- [ ] Rust-specific Debugging über dokumentierte Toolchains.
- [ ] Keine beliebigen Shell-Programme aus Launch-Dateien als Root.
- [ ] Debug-Ausgabe nicht in UI-Logs mit Secrets speichern.

## Sprache und LSP

- [ ] Rust-Analyzer, JSON, TOML, Markdown, Shell und Text erst als definierte Sprachadapters.
- [ ] LSP-Verbindung mit Neustart, Fehlerstatus und Projektwurzel.
- [ ] Completion, Hover, Go-to-Definition, References, Rename und Diagnostics.
- [ ] Code-Actions und Formatters.
- [ ] Keine unautorisierte Programmeausführung für Format-/LSP-Tools.
- [ ] Konfigurierbare Serverpfade, aber kein frei injizierbares Root-Frontend.

## Barrierefreiheit

- [ ] Tastatur-only ohne Maus erreichbar.
- [ ] Screenreader-Kompatibilität.
- [ ] Hoher Kontrast.
- [ ] HiDPI.
- [ ] Textskalierung.
- [ ] Braille-/OSK-/IME-/CJK-/RTL-Funktionen soweit Systemunterstützung.
- [ ] Keine reine Farbcodierung.
- [ ] Focusring und Scroll-Position sichtbar.

## Technikentscheidung

- [ ] Native Orbit-Kit-GUI oder portables GUI-Backend als explizite Architekturentscheidung dokumentieren.
- [ ] Keine Mischverantwortung von UI-Renderer und Editor-Core.
- [ ] Orbit-Kit nur dort verwenden, wo PinkStarOS-Integration nötig ist.
- [ ] Alternative GTK-/Qt-/Wayland-Backend-Option muss Paket-/Lizenz-/Abhängigkeitsmodell dokumentieren.
- [ ] Keine App-spezifische Root-Updater oder GitHub-Updater.
- [ ] Binäre, DEB-, Optional-Windows- und Updatewege getrennt beschreiben.
- [ ] Moritz Fonts und PinkStarOS-Theme integrieren.

## Tests und Abnahme

- [ ] Core-Tests für Buffer, Encodings, LF/CRLF, Undo/Redo, Suche und Recovery.
- [ ] UI-Tests für Tab-Splits, Settings, Dialoge, Workspace und Tastatur.
- [ ] Atomare-Save-Test mit Stromausfall-, Rechte-, Symlink- und Readonly-Szenarien.
- [ ] Crash-/Restore-Test mit ungespeicherten Daten.
- [ ] Unicode-/RTL-/CJK-/Emoji-Test.
- [ ] Große-Datei-Test.
- [ ] Git-/Terminal-/Debugger-/LSP-Stubs.
- [ ] DE/EN-/small-window-/Screenreader-Test.
- [ ] Debian-DEB-Upgrade/Remove/Purge.
- [ ] Paketaktualisierung über PinkPkg/Eclipse.
- [ ] Kein Start als Root-GUI.
- [ ] Kein Core-Duplikat in TUI und GUI.

- [ ] Bestehenden Rust-Editor-Core prüfen und soweit sinnvoll als gemeinsame Library extrahieren: Buffer, Encoding/LF/CRLF, Undo/Redo, Auswahl, Syntax, Suche/Ersetzen, Dateizugriff, Recovery.
- [ ] API und Lizenz/Versionierung klären; TUI bleibt eigenständig, Neo nutzt Core statt duplizierter Logik.
- [ ] GUI: Tabs, Zeilennummern, Suche/Ersetzen, Syntaxhighlighting, Schrift/Theme, Einstellungen, Statusleiste, Tastatur-/Mausauswahl, Dialoge, Öffnen/Speichern unter.
- [ ] Sichere atomare Speicherung (Rechte/Symlinks beachten), externe Dateiänderungen, Read-only, Konfliktwarnung, ungespeicherte Daten nach Crash, große Dateien/UTF-8 und andere Encodings.
- [ ] Native Orbit-Kit-Oberfläche oder portables GUI-Backend als bewusste Architekturentscheidung; PinkStarOS-Theme, Moritz Fonts, Desktop-/MIME-Integration.
- [ ] Keine Root-GUI als Standard; privilegierte Dateibearbeitung sauber über autorisierten Helfer oder sudoedit.
- [ ] DE/EN, Linux-DEB, optional Windows; CLI mzed weiterhin separat; installierte Systempakete über APT aktualisieren.
- [ ] mzed-SIGHUP/SIGTERM-Bug zuerst im ursprünglichen Repo lösen; Tests gemeinsam für Core und getrennt für UI.
