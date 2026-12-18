# StarSync — vollständiger Vorbereitungsplan

**Status:** Planung. StarSync verbindet Android-Geräte mit PinkStarOS: Desktopdienst in Rust/Orbit-Integration, Android-Companion als geplante Option. MTP und expliziter ADB-Modus sollen unabhängig vom Companion nutzbar bleiben.

## Architektur und Vertrauen

- Netzwerkparser und Pairing gehören in einen separaten Sessiondienst, niemals in den Orbit-Compositor.
- Kein Konto, keine verpflichtende Cloud und kein Android-Root. Berechtigungen pro Gerät und Funktion getrennt erteilen und widerrufen.
- Discovery über mDNS, BLE nur für Discovery/kleine Nachrichten; WLAN/USB als Datenkanal. Konkrete Protokollnamen erst nach Kompatibilitätsprüfung festlegen.
- QR-Pairing authentifiziert öffentliche Schlüssel beider Seiten; TLS 1.3/mTLS oder QUIC, versioniertes CBOR und Capability-Negotiation nach dokumentierter Sicherheitsentscheidung.
- Schlüssel in Android Keystore bzw. geeignetem Secret Service; Replay-/DoS-Limits, Größenlimits, Timeouts und redigierte Logs.
- Inspiration: KDE Connect für Geräteintegration, scrcpy für explizites Mirroring, Universal Control für Maus-/Tastaturübergabe. Lizenzen und Upstream-Versionen vor Codeübernahme prüfen.

## MVP

- [ ] Geräteliste mit Name, Icon, Akku/Ladestatus, Onlinezustand, Diagnose, QR-Pairing und Widerruf.
- [ ] Benachrichtigungen weiterleiten, filtern, beantworten und wegwischen; private Inhalte auf gesperrtem Desktop verbergen.
- [ ] Clipboard Text/Bilder nur mit Opt-in, Größenlimits und Loop-Schutz; Android-Hintergrundgrenzen beachten, nie sensible Inhalte automatisch übertragen.
- [ ] Dateien/Links beidseitig, Share Sheet und Dateimanager-Aktion; Empfängerbestätigung, Pfadvalidierung, Konflikte, Prüfsummen, Fortschritt und Abbruch. Keine automatische Ausführung.
- [ ] Gerät klingeln lassen, Mediensteuerung, Akku und Verbindungsqualität; Foto-Backup optional über SAF/MediaStore.

## Erweiterte Funktionen

- [ ] Mirroring mit MediaProjection pro autorisierter Sitzung, MediaCodec H.264, AudioPlaybackCapture nur sofern erlaubt, Foreground-Service und sichtbarem Stop.
- [ ] Remote-Touch nur über ausdrücklich aktivierten AccessibilityService; keine Umgehung geschützter Fenster, Banking oder DRM.
- [ ] Optional ADB/scrcpy über explizit autorisiertes USB/Wireless Debugging; keine dauerhaft offene ADB-TCP-Schnittstelle.
- [ ] Fenster mit Skalierung, Rotation, Vollbild, optionaler Aufnahme, Bitrate/FPS, Latenz, Audio und Ressourcenlimits.
- [ ] Maus-/Tastaturübergabe am Monitorrand über InputCapture/libei; Multi-Monitor, Unicode/Emoji, Rückkehr und Notausstieg.
- [ ] Handy als Touchpad/Tastatur über separat autorisiertes RemoteDesktop/libei; kein Eingabezugriff bei gesperrter Sitzung.
- [ ] Kamera als Webcam über PipeWire/V4L2; Mikrofon nur mit separater Freigabe.
- [ ] Anrufanzeige/Stummschalten, optional HFP/Call-Control; Android-Rollen, Herstellergrenzen und Berechtigungen transparent machen.
- [ ] Optionales Entsperren nur nach erstem Passwort-Login mit signierter Challenge, Einmal-Nonce, Ablauf/Replay-Schutz und Benutzerbestätigung; ausschließlich Lock-Prozess darf entsperren.

## Orbit-Schnittstellen

- [ ] Benachrichtigungsantworten, ScreenCast, RemoteDesktop und InputCapture über definierte versionierte Schnittstellen und Zustimmung.
- [ ] Sichtbare Freigabe, Status und Stop; lokale Notauslösung immer möglich.
- [ ] Lock, Suspend, Logout, Monitor-Hotplug, Absturz oder Disconnect geben Eingabe sofort zurück und lösen gedrückte Tasten/Buttons.
- [ ] Dateimanager, Panel und Settings erhalten nur die benötigten Geräte-/Transferdaten; keine Inhaltsvorschau im Lock.

## Abnahme

- [ ] Threat Model für Pairing, Geräteidentität, Schlüsselwiderruf, Trust-Boundaries und Netzwerkinterfaces.
- [ ] Tests für Android-Versionen/Hersteller, Bildschirm aus, Doze, Hintergrundlimits, Reconnect, WLAN-Wechsel, USB, Rotation und mehrere Geräte.
- [ ] Fuzzing von CBOR/Handshake/Dateinamen; fremdes Gerät, Replay, falscher Schlüssel, Path Traversal, Größenlimits, Key-Stuck und Lock prüfen.
- [ ] Datenschutzdokument, Berechtigungsdialoge, Companion-Signatur/Distribution und Lizenzinventar vor Release.
