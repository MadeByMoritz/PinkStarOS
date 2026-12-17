# Parallax — Phone Link

Arbeitsname Repo MadeByMoritz/moritz-parallax. Kombination aus KDE-Connect-artiger Verbindung, scrcpy-artigem Mirroring und Universal Control. Desktop Rust/Orbit Kit, Android-Companion optional Kotlin; zunächst PinkStarOS-Ziel, andere Desktops/OS erst später. MTP und expliziter ADB-Modus sollen auch ohne Companion nutzbar sein.

## MVP

- [ ] Geräteübersicht, Name, Icon, Akku/Ladestatus, Online/Offline, QR-Pairing, Widerruf, Verbindungsdiagnose.
- [ ] mDNS (_orbit-handy._tcp oder versionierte Parallax-ID), BLE nur Discovery/kleine Nachrichten, WLAN/USB als Datenkanal; keine verpflichtende Cloud, kein Konto.
- [ ] QR authentifiziert öffentliche Schlüssel auf beiden Seiten, TLS 1.3/mTLS bzw. QUIC, versioniertes CBOR, Capability-Negotiation, Replay-/DoS-Limits, Schlüssel in Android Keystore/Secret Service.
- [ ] Lokaler Session-Dienst orbit-handy bzw. parallaxd (Schnittstelle mit Orbit abstimmen); kein Netzwerkparser im Compositor.
- [ ] Benachrichtigungen weiterleiten, antworten über verfügbare RemoteInput-Aktionen, wegwischen, Filter pro App; private Inhalte auf Lockscreen ausblenden.
- [ ] Clipboard Text/Bilder mit Opt-in, Größenlimits, Loop-Schutz; Android erlaubt Hintergrundlesen nicht allgemein; Vordergrund/Quick-Settings/IME nur mit klarer Zustimmung.
- [ ] Dateien/Links in beide Richtungen, Share-Sheet, Dateimanager-Kontextmenü, Empfängerbestätigung, Pfadvalidierung, Konflikte, Prüfsummen, Fortschritt, Abbruch, keine automatische Ausführung.
- [ ] Handy klingeln, MediaSession-Steuerung, Akku, Verbindungsqualität, optional Foto-Backup mit Storage Access Framework/MediaStore.

## Mirroring und Bedienung

- [ ] Normalmodus: MediaProjection pro autorisierter Sitzung, MediaCodec H.264, AudioPlaybackCapture sofern App/Android erlaubt; Foreground-Service und sichtbarer Stop.
- [ ] Remote Touch über ausdrücklich aktivierten AccessibilityService, nur freigegebene Funktionen; keine Umgehung geschützter Fenster/Banking/DRM.
- [ ] Optionaler ADB/scrcpy-Modus: USB und Wireless Debugging, explizite Geräteautorisierung, keine permanente offene ADB-TCP-Schnittstelle; Upstream-Lizenz/Version prüfen.
- [ ] Fenster mit passender Skalierung, Drehung, Vollbild, Aufnahme optional, Bitrate/FPS, Latenz, Audio, Disconnect und Ressourcenlimit.
- [ ] Maus/Tastatur am Monitorrand aufs Handy (InputCapture), Rückkehr/Notausstieg, Layout und Unicode/Emoji, Multi-Monitor, kein Zugriff bei Lock.
- [ ] Handy als Touchpad/Tastatur für Präsentationen (RemoteDesktop/libei), separate Freigabe.
- [ ] Kamera als Webcam via PipeWire/V4L2-kompatible Integration; Mikrofon optional und separat freigeben.
- [ ] Anrufe anzeigen/stummschalten, optional HFP/PipeWire und Call-Control; SMS/Anrufe abhängig von Android-Rolle, Berechtigungen und Hersteller. Keine Garantie für beliebige Geräte.
- [ ] Sicheres Entsperren optional per signierter Challenge und Benutzerbestätigung; erst nach Passwort-Login, kein Passworttransfer, keine Remote-Eingabe in gesperrte Sitzung.
- [ ] Feature-Schalter je Gerät auf beiden Seiten, sichtbare Freigabe, Not-Aus, Schlüsselwiderruf und keine Netzwerkdienste außerhalb notwendiger Interfaces ohne Absprache.

## Integration/Tests

- [ ] Orbit-Aufgaben stehen in [FEHLT-IN-ORBIT](../FEHLT-IN-ORBIT.md); dort zuerst Portale und Sicherheitsgrenzen definieren.
- [ ] Android-Versionen und Hersteller testen, Bildschirm aus, Doze, Hintergrundlimits, Reconnect, WLAN-Wechsel, USB, Rotation, Audio, Lock, mehrere Geräte.
- [ ] Fuzzing von CBOR/Handshake/Dateinamen; fremdes Gerät, Replay, falscher Schlüssel, Verbindungsabbruch während Eingabe, Key-Stuck, gesperrte Sitzung.
- [ ] Datenschutzdokument und Berechtigungsdialoge, keine verpflichtende Cloud oder Root. Companion-Distribution/Signatur und Android-Permissions dokumentieren.
