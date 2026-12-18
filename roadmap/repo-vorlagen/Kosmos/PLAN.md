# Kosmos — vollständiger Vorbereitungsplan

**Status:** Planung. Kosmos ist der Installer für PinkStarOS, kein fertiges Installationsprogramm. Ziel: Debian 13 amd64, Rust und nach Prüfung Orbit Kit; Installer-only-Medium statt allgemeinem Live-Desktop.

## Auftrag und Grenzen

- Ein bootfähiges ISO-/USB-Medium startet eine minimale grafische Installationsumgebung mit Software-Rendering und Netzwerk; kein normaler Live-Desktop.
- Der Installationsassistent und ein separat abgesichertes Root-Backend kommunizieren über eine kleine versionierte Schnittstelle. Die UI führt niemals beliebige Shell-Befehle als root aus.
- Nur ausgewählte Ziele verändern; das Installationsmedium und andere Datenträger müssen unberührt bleiben. Keine Formatierung ohne verständliche Zusammenfassung und ausdrückliche Bestätigung.
- Keine eigene Partitionierungs-, Verschlüsselungs-, Paket- oder Bootloader-Implementierung. Bewährte Debian-Werkzeuge verwenden.
- Inspiration: Debian Installer und Calamares für robuste Installationsabläufe, nicht deren Code ungeprüft übernehmen.

## Verbindlicher Ablauf

1. UEFI- und Legacy-BIOS-Boot, Grafik-/TTY-Fallback und verständlicher Fehlerzustand.
2. Willkommen, DE/EN, Sprache, Tastatur mit Testfeld, Zeitzone, Region, Barrierefreiheit und Eingabegeräte.
3. Netzverbindung, Proxy/Captive Portal und ausdrücklich wählbarer Offlinebetrieb. Eine lokale Installationsbasis muss offline funktionieren.
4. Hardwareprüfung für RAM, freies Laufwerk, Grafik und Firmware; Mindestwerte erst anhand von Messungen verbindlich festlegen.
5. Laufwerke mit Modell, Größe, Transport und soweit verfügbar Seriennummer und SMART-Daten anzeigen; Seriennummern nicht ungefragt exportieren.
6. Installationsmedium zuverlässig erkennen und ausschließen. Auswahl und bestehende Partitionen vor jeder Schreiboperation erneut validieren.
7. Geführte oder manuelle Partitionierung, Warnung bei Datenverlust; Dual-Boot erst nach eigener sicherer Abnahme.
8. GPT/ESP bzw. BIOS-Bootpartition, ext4 als Standard; Btrfs, Swapfile/-partition und LUKS2 nach getesteter Unterstützung. Bestehende ESP nur auf Wunsch ohne Formatierung nutzen.
9. Windows, BitLocker und hibernierte NTFS-Dateisysteme erkennen; keine riskante Größenänderung ohne getesteten Weg und Backup-Hinweis.
10. Nutzer, Rechnername, Passwort, Administratorrechte und optional Autologin mit Warnung; Passwörter nie loggen oder in unbegrenzten Konfigurationsdateien ablegen.
11. Browserwahl Chromium, Firefox, Chrome oder Tor Browser; Rechte, Paketquellen und Offlineverfügbarkeit getrennt prüfen. Kein Store und keine Office-Auswahl.
12. Übersicht mit Zielgeräten, Partitions-/Formatierungsplan, gewählten Optionen und klarer Bestätigung; nach Bestätigung beginnt die tatsächlich irreversible Phase.
13. Geprüftes Rootfs/DEBs installieren; `fstab`, `crypttab`, Kernel, initramfs, GRUB, Locale, Netzwerk, Paketquellen, Benutzer und Greeter konfigurieren.
14. Sputnik Bootmanager, Sanctuary und Daybreak entsprechend Verfügbarkeit integrieren; keine Abhängigkeit von unfertigem Splash.
15. Fortschritt anhand echter Schritte, sensible Daten redigieren; bei Fehler Aktion, Log-Export, geänderten Diskzustand und kontrolliertes Unmount/Cleanup anzeigen.
16. Neustart anbieten, Entfernen des Mediums erklären; keine unzutreffende Rollback-Zusage.

## Architektur und Schnittstellen

- UI: Navigation, Formularvalidierung, Zugänglichkeit, Offlinezustand und explizite Zustimmung; keine gespeicherten Geheimnisse.
- Backend: Geräteidentität anhand stabiler Eigenschaften erneut prüfen, zulässige Operationen und Reihenfolge validieren, Race-/TOCTOU-Risiken minimieren; nur dafür benötigte Rechte.
- Diskadapter: libblockdev/parted, cryptsetup, mkfs, mount und GRUB oder geprüfte etablierte Alternativen; niemals benutzereingabebasierte Shell-Strings.
- Rootfs-Eingabe: signiertes bzw. kryptografisch nachprüfbares Manifest mit Version, Architektur, Debian-Basis, Paketständen und Hashes. Netzwerkquellen nur nach Signaturprüfung.
- Zielzustand: Desktop/Greeter, APT und Debian-Security; PinkPkg/Eclipse nach signierter Integration. `os-release` und Debian-Herkunft nicht verschleiern.
- Daybreak erhält nur erforderliche nicht-sensitive Installationseinstellungen; Schnittstelle erst nach expliziter Versionierung festlegen.

## Reihenfolge und Abnahme

- [ ] Sicherheits-/Bedrohungsmodell, Datenträgerzustandsautomat und Backend-API dokumentieren, bevor Schreibcode existiert.
- [ ] Reproduzierbaren Installer- und Rootfs-Build mit gepinnten Quellen und Buildmanifest entwerfen.
- [ ] Nur lesende Hardwareerkennung und Fake-Backend gegen simulierte Geräte testen.
- [ ] Installationsplanung inklusive Vorschau und Bestätigung ohne Schreibzugriff testen.
- [ ] Schreibpfad ausschließlich in isolierten QEMU-Images entwickeln: UEFI/BIOS, SATA/NVMe/USB, mehrere Disks, volle Disk, offline, abgebrochene Installation und Stromausfall.
- [ ] LUKS, ext4/Btrfs, vorhandene ESP und Dual-Boot-Testimages getrennt prüfen; nicht unterstützte Szenarien ausdrücklich ablehnen.
- [ ] Erster Boot → Login → Browser → `apt update` → Sicherheitsupdate → Neustart; Hashes nicht gewählter Disks und Installationsmedium unverändert.
- [ ] Reale Hardware erst mit ausdrücklicher Freigabe testen. Version, Commit, Umgebung und Ergebnis dokumentieren.
