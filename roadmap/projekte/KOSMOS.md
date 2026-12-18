# Kosmos — PinkStarOS Installer

Arbeitsname Repo MadeByMoritz/Kosmos. Rust + Orbit Kit, Installer-only ISO, kein normaler Live-Desktop. Schlanke Installationsumgebung mit Grafik/Software-Rendering und Netzwerk. Root-Backend getrennt von UI.

## Installationsablauf

- [ ] UEFI/Legacy-BIOS Boot, USB und ISO, sichere signierte Bootkette soweit unterstützt, Installer starten.
- [ ] Willkommen, Sprache DE/EN, Tastaturlayout/Test, Region/Zeitzone, Netz/Offline, Accessibility.
- [ ] Hardwarecheck (RAM, Speicher, Grafik, Firmware), klare Fehler.
- [ ] Datenträgerliste mit Modell/Seriennummer/Größe/Transport; Bootmedium ausschließen; SMART soweit verfügbar.
- [ ] Installation auf ausgewählte Disk, manuelle Partitionierung, Dual-Boot erst nach sicherer Abnahme. Keine implizite Löschung; Zusammenfassung, ausdrückliche Bestätigung, Partitionstabellenänderungen eindeutig.
- [ ] GPT/ESP und BIOS-Boot-Partition wenn nötig; ext4 Standard, optional Btrfs, Swapfile/Partition, LUKS2, Wiederherstellungshinweise.
- [ ] Bestehende ESP wiederverwenden ohne Formatierung wenn gewählt; Windows/BitLocker/hibernierte NTFS-Dateisysteme erkennen, keine riskante Verkleinerung ohne geprüften Weg und Backup-Hinweis.
- [ ] Benutzer, Computername, Passwort, Admin, optional Autologin mit Warnung; sichere Passwortübergabe, kein Logging.
- [ ] Browserauswahl: Debian-Chromium/Chromium, Chrome, Firefox oder Tor Browser (Offline/Redistribution je Browser prüfen, optionaler Download nach Installation). Keine Store-/Office-Auswahl und kein separates Browser-Brandingpaket.
- [ ] Rootfs extrahieren bzw. aus geprüften Paketen installieren; fstab/crypttab, initramfs, Kernel, GRUB, locale, Netzwerk, Paketquellen, Benutzer, Dienste, Orbit-Greeter.
- [ ] Sputnik Bootmanager und Daybreak integrieren; Installationsprotokoll ohne sensible Inhalte; Reboot, Installationsmedium entfernen.
- [ ] Bei Fehlschlag nachvollziehbarer Schritt, Log-Export, kontrolliertes Unmount/Cleanup, klare Aussage ob Disk bereits verändert wurde. Kein falsches Rollback-Versprechen.

## Technik

- [ ] libblockdev/parted/cryptsetup/mkfs/mount/GRUB oder geprüftes bestehendes Backend; kein eigener Partitionierungsalgorithmus.
- [ ] Root-Backend validiert Device-IDs erneut, verhindert TOCTOU soweit möglich, erlaubte Operationen, keine arbitrary shell aus UI.
- [ ] Installer-ISO reproduzierbar bauen, minimale Umgebung, offline Rootfs und DEB-Manifest, Netzwerkdownloads nur mit Signaturprüfung.
- [ ] Tests: QEMU UEFI/BIOS, NVMe/SATA, USB, leere Disk, mehrere Disks, Disk voll, Stromausfall simuliert, Netzwerk aus, LUKS, Btrfs, Dual-Boot-Testimages.
- [ ] Akzeptanz: erster Boot -> Login -> Orbit -> Browser -> apt update; USB-Medium nicht verändert, nicht gewählte Disk unberührt.
