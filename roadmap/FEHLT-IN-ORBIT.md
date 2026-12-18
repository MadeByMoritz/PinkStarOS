# Was in Orbit fehlt — Master-Checkliste

Stand: 17.12.2026, Orbit main [f4aa7539](https://github.com/MadeByMoritz/orbit/commit/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1), Commit 19:18:40 MEZ, Orbit 1.0.0. MoritzEdit main [75323cd](https://github.com/MadeByMoritz/MoritzEdit/commit/75323cd35646c7fba77d2f077e2881a3a0e5b778).
Quellen am genannten Stand: [HANDOFF](https://github.com/MadeByMoritz/orbit/blob/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1/docs/HANDOFF.md), [SETTINGS-PARITY](https://github.com/MadeByMoritz/orbit/blob/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1/docs/SETTINGS-PARITY.md), [HANDY](https://github.com/MadeByMoritz/orbit/blob/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1/docs/HANDY.md), [PACKAGING](https://github.com/MadeByMoritz/orbit/blob/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1/docs/PACKAGING.md), [PERFORMANCE](https://github.com/MadeByMoritz/orbit/blob/f4aa7539dd66d0a4cf6eeacacb5627b0fff1e4c1/docs/PERFORMANCE.md). Kein vollständiges Quellcodeaudit und keine eigene Hardwareausführung. Ältere Befunde erst reproduzieren.

## P0 — dokumentierte Fehler

- [ ] ORB-001: mzed fängt SIGHUP/SIGTERM ab, beendet sich nicht und läuft ohne Terminal mit voller Last. Im MoritzEdit-Repo beheben, nicht nur Komet-Cleanup. Test: PTY schließen, SIGTERM, SIGHUP, ungespeicherte Datei wiederherstellen, kein Zombie/CPU-Spin.
- [ ] ORB-002: komet::zsh_prompt schlägt auf Laptop bei Nutzerwechsel aus root-Sitzung fehl; Environment, UID, HOME, Shell, locale und PTY vergleichen; als normaler Benutzer und via Nutzerwechsel testen.
- [ ] ORB-003: orbit-files::errors_are_reported_and_job_continues unter gleichem Szenario; Fehlerfall reproduzieren, Jobfortsetzung und Rechte sauber testen.

## Ältere Packaging-Befunde (15.12.; nicht als aktuell reproduziert ausgeben)

- [ ] power_follows_services, orbit-system/tests/power.rs:274, Race zwischen session_path und session_active; zusammenhängendes State-Update oder korrektes Wait-Kriterium.
- [ ] protocol_rules_over_the_socket (cli.rs:263) und cli_login_default_session_and_user_prompt (cli.rs:151) sporadische Greeter-Tests; synchronisieren, wiederholt laufen lassen.
- [ ] Workspace-Warnung unused orbit-kit beseitigen.
- [ ] xtask-assets: CARGO_MANIFEST_DIR nicht als unveränderlichen Laufzeitpfad verwenden; Repo-/Asset-Pfad explizit übergeben.
- [ ] --help bei orbit-greeterd: Exit 0 und stdout; ungültige Argumente separat.
- [ ] --version konsistent für Programme und Dienste; Version aus Build übernehmen.
- [ ] Broken pipe bei orbit-comp --help | grep -q behandeln, kein Panic/Abort.
- [ ] GTK/Qt-/Cursor-Variablen nur in Orbit-Sitzung statt globalem environment.d, Koexistenz testen.
- [ ] Optional getrennte Debugsymbole, reproduzierbarer Build, Manpages, Lintian.
- [ ] Kalender-Wochenbeginn aus APPS.md gegen aktuelle Einstellungen prüfen: Dokumente widersprechen sich; nur bei tatsächlichem Fehler beheben.
- [ ] Tests/Release-Prüfung lokal bzw. isoliertem CI-Runner sicherstellen (Actions-Minuten laut Handoff verbraucht).

## P0/P1 — reale Hardwareabnahme (implementiert, nicht als fehlender Code deklarieren)

- [ ] Zweiter kabelgebundener Monitor: HDMI/DP, Hotplug, Hauptmonitor, Moduswechsel, Spiegelung, getrennte Skalierung, Rücknahme.
- [ ] VRR/Adaptive Sync bei Vollbild und wechselnder Bildrate.
- [ ] HDR10 und ICC-Profile auf echten Displays, Nachtmodus-Kombination, SDR/HDR-Wechsel.
- [ ] Touchscreen, Grafiktablett, Stift, Mehrfinger-Eingaben.
- [ ] Rundes Touchpad (Kreis-Scrollen), japanisches Tastaturlayout.
- [ ] Miracast an echtem Empfänger über LAN und Wi-Fi Direct, Verbindungsabbruch; Funkkarte nur auf freigegebener Testhardware.
- [ ] HFS+ real; NTFS/exFAT/FAT/APFS-lesend und Linux-Formate als Regression.
- [ ] 802.1X im tatsächlichen Schul-/Firmennetz (CA validieren).
- [ ] Verstecktes WLAN, Hotspot, QR-Verbindung, Ethernet, VPN, Proxy und Captive Portal.
- [ ] Android-MTP mit echtem Gerät: mount, Lesen/Schreiben, große Dateien, Abziehen während Kopie, Auswerfen.
- [ ] Akkuwarnung, Akkus externer Geräte, Bluetooth-Kopplung, Audio-Profile.
- [ ] Greeter auf mehreren Monitoren; Themes/Skalierung übernehmen; Autologin; abgelaufenes Passwort; mehrere Benutzer; Sitzungswechsel.
- [ ] Drucken auf echtem IPP- und älterem Drucker, Druckdialoge GTK/Qt.
- [ ] ConnMan nur auf isolierter Testhardware, niemals auf laufendem Entwicklungs-Laptop (rfkill ist global).
- [ ] Bild-/Videobetrachter: Hardwaredekodierung, Audiospurwechsel, Seek, Vollbild.
- [ ] Orca und eigene Sprachausgabe, Tastatur-only, Fokus, hoher Kontrast, OSK.
- [ ] GTK3/4, Qt5/6, KDE-Programme/KColorScheme, Electron, Chromium/Firefox, XWayland und tatsächliche Hardwareausgabe.
- [ ] Suspend/Resume, Lid, Hibernate nur sofern konfiguriert, DPMS, Reconnect, Login nach Resume.
- [ ] Intel/AMD/NVIDIA, Hybridgrafik, Software-Rendering/Fallback.
- [ ] 24-Stunden-Dauerlauf mit Endfassung, OOM/Lecks, Sitzungsneustarts.
- [ ] Speicherziel Compositor + Shell <150 MB gemäß Handoff; RSS, PSS und private Seiten getrennt berichten; reales GLES neu messen, XWayland getrennt.
- [ ] Chromium mit echter GPU vor Installation/Upgrade prüfen (dmabuf/Farbverwaltung), keine Session-Abstürze.
- [ ] Bereits am 17.12. bestätigt und als Regression erneut prüfen: Google Cast mit Ton, Trennen, neutraler Hintergrund, virtueller zweiter Bildschirm ohne Leiste (gewollt), Nachtmodus, Drehung/Rücknahme, 3-Finger-Wischen, Kacheln/Mindestgrößen, kleine Fenster, Taskmanager mit Diensten/Rechteabfrage, Tray-Pfeil, Papierkorb.

## P1 — Einstellungs- und Desktoplücken

- [ ] Anzahl Arbeitsflächen dynamisch konfigurierbar; Hot Corners; Verhalten bei Entfernen belegter Desktops definieren.
- [ ] Dateitypen und Standard-Apps pro Anwendung bearbeiten, vorhandene MIME-Zuordnungen respektieren.
- [ ] Wechselmedien-Aktion pro Typ/Medium (fragen, öffnen, ignorieren), sicheres Auswerfen.
- [ ] Suche: konfigurierbare Orte, Suchanbieter, lokale Dateisuche, Index optional; keine ungewollte Cloud-Suche.
- [ ] Dateifreigabe (Samba/WebDAV), Medienfreigabe optional, SSH-Fernanmeldung über systemd/polkit; keine standardmäßig offenen Ports.
- [ ] Bluetooth-OBEX im Dateimanager, nicht zwangsläufig Einstellungen; Transfer annehmen/ablehnen.
- [ ] Thunderbolt via bolt, Secure-Boot-Status mit UEFI-Erkennung; Sicherheitsanzeige statt falschem Schutzversprechen.
- [ ] Automatische Zeitzone via GeoClue optional, manuell bleibt möglich.
- [ ] Fingerabdruck via fprintd und PAM; Passwort-Fallback; Test realer Sensor.
- [ ] Automatische Bildschirmrotation via iio-sensor-proxy inkl. Sperrschalter.
- [ ] RDP/VNC-Fernzugriff: Zustimmung, libei, sichere Session-Abgrenzung, Status und Beenden; kein unbeaufsichtigter Zugriff als Default.
- [ ] Energiesparprofil unter Akkuschwelle; UPower-Verlauf, Akkuverbrauch pro App nur soweit tatsächlich messbar.
- [ ] Scanner mit SANE; Kamera-/Stift-/USB-Einstellungen ergänzen.
- [ ] Separater Sperrbildschirm-Hintergrund (optional).
- [ ] Startmenü angeheftet/zuletzt benutzt in Einstellungen verwalten; vorhandenes Kontextmenü erhalten.
- [ ] Schriftartenverwaltung/Fallbacks; Moritz Fonts bleiben Standard.
- [ ] Installierte Pakete und optionale Features höchstens als Systemübersicht, kein Store/Katalog; PinkPkg CLI bleibt Installationsweg.
- [ ] Weitere Anmeldeoptionen (PIN nur mit sicherem Konzept), Backup-Verknüpfung zu Sanctuary.
- [ ] Live-Untertitel, Terminal-Inhalt/Screenreader ohne Fokus (P2).
- [ ] Verschlüsselte Wechseldatenträger: LUKS und BitLocker via UDisks2/geeignete Backends, Passwortdialog, sicheres Aushängen, klare Fehler.
- [ ] Geräteverschlüsselungsstatus, optional Gerät-finden nur mit separater Entscheidung und Datenschutzkonzept.
- [ ] Systemupdate-Seite: PinkPkg/apt-Status, Sicherheitsupdates, Neustarthinweis, Releaseupgrade; kein App-Store.
- [ ] Zenit-Hardwareseite, fwupd, Treiber-/Firmwarestatus, Recovery-Verknüpfung.
- [ ] Schlüsselbund/Secret Service für WLAN/VPN/App-Zugangsdaten; prüfen ob bereits vorhandenes Backend geeignet ist.

## P1 — StarSync / Phone Link: Orbit-Seite

Vorhanden: MTP, QR-Widget, Notification-Buttons, ext-data-control, ScreenCast, Encoder, VirtualOutput, Present, Lock-Ereignisse. Netzwerkdienst bleibt getrennt vom Compositor.

- [ ] Notification-Textantworten in orbit-notifyd; Wegwischen/Aktion, Privatsphäre bei gesperrtem Desktop.
- [ ] InputCapture-Portal mit libei, Barrier {output,edge,from,to}; Maus/Tastatur am konfigurierten Rand übernehmen, Release {position}, lokale Shortcuts während Freigabe passend behandeln; Notausstieg.
- [ ] RemoteDesktop-Portal mit libei; Pointer relativ/absolut, Buttons, Scroll, Key, sichere Text-Eingabe (Unicode/Emoji); keine allgemeine unautorisierte IPC-Eingabe.
- [ ] Verbindungsabbruch, Absturz, Lock, Suspend, Logout, Monitor-Hotplug: sofort Eingabe zurückgeben und alle gedrückten Tasten/Buttons lösen.
- [ ] ScreenCast-Zugriff über Zustimmung und eindeutige aktive Freigabe; Leiste Shared um Eingabe erweitern, Stop-Knopf; bestehende Chromium-Hinweisunterdrückung darf Indikator nicht entfernen.
- [ ] orbit-lock: optionales Challenge-Response mit registriertem Geräteschlüssel, Benutzerbestätigung, einmalige Nonce, Ablauf/Replay-Schutz, erst nach erster Passwortanmeldung; nur Lock-Prozess darf entsperren; standardmäßig aus.
- [ ] orbit-files: Senden an StarSync, Netzwerkdatei-Browser/Transferstatus und Konflikte; MTP ohne Companion weiterhin.
- [ ] orbit-settings: gekoppelte Geräte, Berechtigungen pro Feature, widerrufen, Netzwerkstatus, Eingabe-Barrieren.
- [ ] orbit-panel: Gerätestatus und Batterie, Verbindung/Freigabe/Abbruch; keine Inhaltsvorschau im Lock.
- [ ] Clipboard-Integration: Text/Bilder, Loop-Vermeidung, Limits; sensible Inhalte nicht automatisch übertragen.
- [ ] Dokumentierte versionierte Schnittstellen und Integrationstests mit Dummy-Client; Netzwerkparser/QUIC nicht im Compositor.
- [ ] Geräteübergreifende Eingabe, Webcam (PipeWire), Mediensteuerung und Anrufe mit StarSync integrieren; siehe [StarSync](projekte/STARSYNC.md).

## P1/P2 — Protokolle und Fremdprogramme (Audit, nicht alles fehlt)

- [ ] Matrix je Protokoll: unterstützt, teilweise, fehlt, bewusst ausgeschlossen; Version, Test und Regression verlinken.
- [ ] xdg-shell, layer-shell, session-lock, idle-inhibit, activation, foreign-toplevel, pointer constraints, relative pointer, tablet, gestures.
- [ ] fractional-scale, viewporter, output management, presentation-time, dmabuf, explicit sync, color management, HDR, VRR; Intel/AMD/NVIDIA.
- [ ] text-input/input-method, Compose, IME (CJK), OSK, Eingabegeräte-Hotplug, Clipboard/DnD, XWayland.
- [ ] XDG Portal FileChooser, OpenURI, Screenshot, ScreenCast, RemoteDesktop, InputCapture, GlobalShortcuts, Settings, Notification, Inhibit, Background, Print, Secret soweit sinnvoll; Flatpak-Portale testen ohne Store.
- [ ] Chromium/Chrome/Firefox/Tor Browser, OBS, GTK/Qt, Electron, Steam/Spiele (optional), Input Leap; ScreenShare/Audio/HiDPI/Drag&Drop.
- [ ] Komet bewusst fehlend laut TERMINAL: Regex-Suche, Sixel/andere Grafikprotokolle, DECDHL/DECDWL, DECCRA/DECFRA/DECERA, ENQ-Antwort; P2, keine ISO-Blocker.
- [ ] Native Apps: deutsche/englische UI, kleine Fenster, Tastaturnavigation, Crash-/Fehlermeldungen, Dateidialoge, Dateisystemfehler.

## Grenzen / nicht erneut einplanen

Kein Software Store; kein helles Theme; kein Ausführen-Fenster; Autostart in Einstellungen statt Taskmanager; Online-Konten und Spracherkennung nicht automatisch in Scope. Cast, MTP, Greeter, Shell, Komet, Rechner, Dateimanager, Systemmonitor, Viewer und vorhandenes Widget-Kit nicht neu schreiben. Orbit bleibt für Desktop zuständig, ISO/APT/Installer/Boot/Recovery werden getrennt gebaut.

## Arbeitsregeln

Bestehende AGENTS.md-Regeln gelten: laufende Nutzerprozesse nicht beenden, keine produktiven Netz-/SSH-/Login-Dienste neu starten, WLAN/Bluetooth nur lesen ohne Freigabe; echte Hardware explizit freigeben. Headless/verschachtelt testen; destructor-Events über insert_idle. Keine Geheimnisse im Repo. Häkchen nur mit Commit, Testumgebung und Ergebnis schließen.
