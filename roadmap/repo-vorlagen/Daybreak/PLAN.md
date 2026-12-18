# Daybreak — vollständiger Vorbereitungsplan

**Status:** Planung. Daybreak ist die überspringbare Ersteinrichtung für PinkStarOS; Start nach dem ersten erfolgreichen Login. Rust und Orbit Kit sind geplant, deren Integration ist vor Implementierung zu prüfen.

## Prinzipien

- Kein Root-GUI, kein Pflichtkonto, keine Cloud- oder Telemetriepflicht, kein Software Store.
- Bereits in Kosmos gesetzte Werte respektieren und vor Änderungen anzeigen; alle Schritte überspringbar und später aus Einstellungen erneut erreichbar.
- Pro Benutzer idempotent, Fortschritt atomar speichern und nach Unterbrechung fortsetzen; keine Passwörter persistieren.
- Inspiration: etablierte First-Run-Assistenten, GNOME Initial Setup und KDE Welcome Center, ohne UI oder Code ungeprüft zu kopieren.

## Ablauf

1. Willkommen mit PinkStarOS-Version, Sprache, Tastatur/Test, Region und Zeitzone.
2. WLAN/Ethernet, Captive Portal, Netzdiagnose und Offlinebetrieb; kein MoritzLabs-Konto nötig.
3. PinkPkg-Status und verfügbare Sicherheitsupdates erklären; Update nur nach autorisiertem Vorgang, Neustart/Später-Fortsetzen verständlich machen.
4. Bildschirmauflösung und Skalierung mit zeitbegrenzter sicherer Rücknahme, Textgröße, Screenreader, Touchpad und Scrollrichtung.
5. Graphit/OLED, Akzentfarbe, Hintergrund und Systemtöne nach vorhandenem Design; keine eigene Themesprache.
6. Bereits gewählten Browser und Standardprogramme bestätigen; keine ungefragte Installation und kein Katalog.
7. Orbit-Tutorial: Super-Taste, Komet, Fenster/Kacheln, Arbeitsflächen, Screenshots, Cast und Clipboard.
8. StarSync-Pairing optional und je Funktion einzeln freigegeben; Abschluss ohne Smartphone möglich.
9. Sanctuary, Backup/Recovery und Verschlüsselungsstatus erklären; keine automatische Cloud.
10. DNS/NTP und optionale Dienste transparent erklären; Entscheidungen in vorhandenen Systemeinstellungen ändern.
11. Zusammenfassung, Abschluss oder Überspringen; nur nach erfolgreichem Abschluss Autostartmarker für diesen Nutzer deaktivieren.

## Schnittstellen und Fehlerfälle

- Kosmos übergibt nur erforderliche nicht-sensitive Einstellungen; Format und Version noch festzulegen.
- Systemweite Änderungen über bestehende eng autorisierte Schnittstellen, nicht über beliebige Root-Befehle.
- PinkPkg, StarSync und Sanctuary können fehlen oder offline sein: verständlicher Status und Weiter-/Überspringen-Option.
- Mehrere Nutzer/Gastkonten getrennt behandeln. Unterbrechung darf keine halbfertigen Sicherheitseinstellungen verschleiern.

## Abnahme

- [ ] Erster Login, Überspringen, Wiederaufnahme, erneutes Öffnen und mehrfacher Lauf.
- [ ] Offline, Captive Portal, fehlende Abhängigkeiten, abgelehnte Rechte und Updatefehler.
- [ ] Anzeigeänderung wird bei Nichtbestätigung zurückgenommen.
- [ ] DE/EN, kleine Fenster, Tastatur-only, Screenreader, hohe Skalierung und mehrere Nutzer/Gast.
- [ ] Kein Autostart nach Abschluss; keine Zugangsdaten oder privaten Inhalte im Status.
