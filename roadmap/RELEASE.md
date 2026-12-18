# Tests, Sicherheit und Veröffentlichungen

## P0 Freigabekriterien

- [ ] Reproduzierbare Debian-13-Buildumgebung, Rust-Toolchain gepinnt, Lockfiles, Buildmanifest, Testlogs.
- [ ] fmt, clippy, unit/integration, cargo-deny, Lintian, Install/Upgrade/Remove/Purge; sporadische Fehler nicht still ignorieren.
- [ ] QEMU UEFI/BIOS: blank disk, offline, mehrere Datenträger, LUKS, ext4/Btrfs, Update und erneuter Boot.
- [ ] Hardware: Intel iGPU, AMD, NVIDIA, Hybrid, älteres Laptop, HiDPI, externe Monitore, Touchpad, WLAN, BT, Akku, Suspend, Audio, Druck, Android.
- [ ] Greeter/Lock/PAM/polkit: unautorisierte IPC, getrennte Benutzer, Sperre vor Suspend, Wechsel, Crash/Fallback; kein RemoteInput bei Lock.
- [ ] Portale: Bildschirmfreigabe explizit und sichtbar, Stop, kein Zugriff auf fremde Session, Clipboard/Drag & Drop, Browser-Sandbox.
- [ ] Security: signierte Quellen, Update-Policy, AppArmor/Firewall, keine standardmäßig offenen sensiblen Ports, Secrets redigieren, SBOM, Schwachstellenmeldung und Security-Kontakt.
- [ ] MoritzLabs-Ausfall: DNS-Fallback/Netz-DNS, kein Konto-Zwang, Debian-Security weiterhin erreichbar.
- [ ] Lizenzinventar für MOL, Rust-Crates, Kernel/GPL, Debian-Pakete, Firmware, Browser, scrcpy/KDE-Connect falls Code übernommen. Branding-Nutzung und ISO-Weiterverteilung ausdrücklich regeln. Quellen und Notices entsprechend Lizenzpflichten bereitstellen. Keine Annahme pauschaler MOL-Kompatibilität.
- [ ] Chromium/Chrome/Firefox/Tor Sicherheitsupdates und Weiterverteilungsbedingungen prüfen, Tor unverändert.
- [ ] ISO und Release-SHA256 signieren, Version und Commit manifestieren, Stable-Snapshot, Backup/Restore der Infrastruktur.
- [ ] Installations-, Upgrade-, Recovery-, Datenschutz- und Support-Dokumentation DE/EN; bekannte Fehler/ungeprüfte Hardware ausdrücklich nennen.

## P1 Qualität

- [ ] 24h Orbit-Dauerlauf; RSS/PSS und GPU getrennt, Reconnect-/Suspend-Stress, keine Endlosschleifen.
- [ ] Font-Fallback und Tests: Moritz Fonts 1.2.1, statische/variable nicht doppelt; Emoji, CJK, RTL, Kombinationen in Komet, Gtk/Qt, Browser, Druck. Weitere Plattformtests laut fonts/docs/ungeprueft.md; kyrillisch/griechisch, Code-Italic, Ligaturen, Kapitälchen optional.
- [ ] StarSync: Pairing/Revocation, Rechte, Android-Versionen, Lock/Disconnect, Fuzzing, Dateitransfer, Audio/Video, optional ADB.
- [ ] Daybreak/Zenit/Sanctuary: Offline, Fehler, Barrierefreiheit, Rechte, Recovery und tatsächlicher Restore.
- [ ] Sputnik Bootmanager: verschlüsselter Boot, KMS/VT-Übergabe, Text-Fallback, kein Bootblocker.
- [ ] Release-Kanäle und Upgrade-Migrationen dokumentieren; Debian 14 erst nach Veröffentlichung und Abnahme.
- [ ] Kein öffentliches Versprechen von vollständiger Hardwarekompatibilität ohne reale Tests.

## Betriebsmodell

Eclipse auf MoritzLabs-Infrastruktur; Buildworker isoliert vom Signiersystem und privaten Netz. GitHub als Quellplattform. Stable nur nach Review und Test; Security-Fixes beschleunigt aber geprüft. Kein Software Store. Benutzer können APT und Browser-Downloads frei verwenden. Status-/Download-/Docs-Domains erst festlegen, wenn eingerichtet. Supportzeitraum und Release-Namen noch offen.
