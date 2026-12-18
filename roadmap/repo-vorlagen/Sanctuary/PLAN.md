# Sanctuary — vollständiger Vorbereitungsplan

**Status:** Planung. Sanctuary bietet PinkStarOS-Recovery und Backup. P0 ist ein minimaler Rettungsweg; eine vollständige grafische Oberfläche folgt als P1.

## Grundsätze

- Funktioniert ohne Orbit, ohne Netzwerk und bei fehlerhafter Grafik über CLI/TTY; Recovery-Medium oder Installer darf benötigte Werkzeuge enthalten.
- Niemals Benutzerdaten automatisch löschen. Schreibende Reparaturen brauchen Vorschau, korrektes Ziel und explizite Bestätigung.
- Rust-CLI plus optional Orbit-Kit-Oberfläche, keine pauschale Root-GUI. Etablierte Werkzeuge wie restic/Borg und Debian-Werkzeuge bevorzugen.
- Inspiration: Debian-Rescue-Modus, GRUB-Recovery, restic/Borg und Snapper; Lizenz- und Integrationsprüfung vor Nutzung.

## Rettungsweg und Diagnose

- [ ] GRUB-Eintrag für Recovery und älteren Kernel, TTY, abgesicherte Grafik und vom Installationsmedium unabhängiger Weg dokumentieren.
- [ ] Boot/Kernel, systemd failed units, Journal, Disk/SMART, freier Platz, Mounts, Grafik und Netz diagnostizieren.
- [ ] Logs gezielt exportieren und Geheimnisse, Tokens, private Daten sowie gegebenenfalls Seriennummern redigieren.
- [ ] Geräte, Dateisystem, Root- und Bootpartition eindeutig identifizieren; LUKS-Entsperrung nur mit Benutzereingabe, Passwort niemals loggen.
- [ ] Dateisystemprüfung nur bei geeignetem Mountzustand und mit ausdrücklichem Hinweis auf Risiken.

## Reparatur

- [ ] Paketstatus prüfen; `dpkg --configure -a` und APT-Reparatur nur nach bestätigter Diagnose anbieten.
- [ ] Eclipse-Keyring und Quellen anhand vertrauenswürdiger Herkunft wiederherstellen, niemals unsignierte Quellen einschleusen.
- [ ] Orbit-/Greeter-Konfiguration sichern, selektiv zurücksetzen und Session reparieren, ohne persönliche Dateien zu löschen.
- [ ] Bootloader-Reparatur mit validiertem Gerät, ESP und UEFI-/BIOS-Modus; fehlende Voraussetzungen ausdrücklich melden.
- [ ] Fehlgeschlagene Aktionen, bereits vorgenommene Änderungen und sichere nächste Schritte erklären; kein automatisches Erfolgs- oder Rollback-Versprechen.

## Backup und Wiederherstellung

- [ ] Benutzer- und Systemdaten getrennt wählen; lokale/externe Ziele, optional NAS, Verschlüsselung, Zeitplan und Rotation.
- [ ] Backup-Ziel, freien Speicher, verfügbare Schlüssel und Wiederherstellbarkeit vorab prüfen; niemals Geheimnisse ins Log.
- [ ] Wiederherstellungsvorschau inklusive überschriebenen Dateien, Konfliktregeln und expliziter Bestätigung.
- [ ] Btrfs/Snapper optional; Umfang von `/`, `/home`, `/boot` und ESP erklären. Snapshots sind kein vollständiger Backup-Ersatz und kein atomarer APT-Rollback.
- [ ] Vollständigen Restore auf separatem Testmedium tatsächlich durchführen und dokumentieren.

## Schnittstellen und Abnahme

- Kosmos stellt bei Bedarf Recovery-Umgebung bereit; PinkPkg erklärt Paketstatus; Eclipse stellt verifizierten Keyring bereit; Zenit und Sputnik liefern Geräte-/Bootkontext.
- [ ] VM-Fälle: defekter Greeter, unterbrochenes Upgrade, volle Disk, kaputte Konfiguration, offline, beschädigter Bootloader, LUKS, falsches Ziel und echte Backup-Wiederherstellung.
- [ ] CLI ohne Grafik und Netz bedienbar; Berechtigungsfehler und fehlende Tools sichtbar.
- [ ] Keine unbestätigten Schreib- oder Löschvorgänge; Tests ausschließlich auf isolierten Testimages.
- [ ] GUI: DE/EN, Tastatur, Screenreader, kleine Fenster, Vorschau und Abbruch prüfen.
