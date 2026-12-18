# Sanctuary — Recovery und Backup

Arbeitsname Repo MadeByMoritz/Sanctuary. P0 minimaler Rettungsweg, P1 vollständige Oberfläche. Rust CLI + optional Orbit Kit. Muss auch ohne Orbit, ohne Netzwerk und bei fehlerhafter Grafik funktionieren.

- [ ] GRUB Recovery/älterer Kernel, TTY, abgesicherter Grafikmodus, Recovery-Umgebung aus Installer oder separat.
- [ ] Diagnose: Boot/Kernel, systemd failed units, journal, Disk/SMART, Platz, Mounts, Grafik, Netzwerk; Logs exportieren und Geheimnisse redigieren.
- [ ] APT/dpkg-Fehler prüfen, Reparatur nur nach expliziter Bestätigung, Eclipse-Keyring/Quellen wiederherstellen.
- [ ] Orbit-Konfiguration sichern, selektiv zurücksetzen, Greeter/Session wiederherstellen; Daten des Nutzers nicht löschen.
- [ ] Dateisystemprüfung nur bei geeignetem Mountzustand, LUKS entsperren, Dateisicherung auf externes Medium, Bootloader-Reparatur mit korrektem Ziel.
- [ ] Btrfs/Snapper optional, klarer Snapshot-Umfang (/home, /boot, ESP ggf. separat), Update-Vorbereitung; kein atomarer APT-Rollback behaupten.
- [ ] Backup via restic/Borg oder etablierte Werkzeuge, lokal/external/NAS optional, verschlüsselt, Zeitplan, Rotation, Wiederherstellungstest.
- [ ] Benutzer-/Systemdaten getrennt behandeln, keine automatische destruktive Aktion; Vorschau und Bestätigung.
- [ ] Tests: unbootbarer Greeter, unterbrochenes Upgrade, voller Datenträger, kaputte Konfig, verlorenes Netzwerk, beschädigter Bootloader, LUKS und Backup-Restore.
