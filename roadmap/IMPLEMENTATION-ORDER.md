# Verbindliche Umsetzungsreihenfolge

## Gate 0 – gemeinsame Fundamente

Keine Produkt-Codierung beginnt vor:

- Repositoryliste und Namenssystem.
- `styleguide-for-all`.
- Orbit als readonly read-the-docs-Referenz.
- `rust-toolchain.toml`.
- `Cargo.lock`-Strategie.
- Debian-Snapshot-Quelle.
- Rootfs-Paketliste.
- License-/Notice-Ordner.
- Security-/Support-/Contribution-Templates.
- CI-Runner mit isolierter Umgebung.
- Keine Secrets im Repository.

Gate-Erfolg: CI baut Dokumentation, drei Beispielprojekte können deklarierte Toolchains reproduzieren, und alle Open-Source-/Lizenzabhängigkeiten sind inventarisiert.

## Gate 1 – Paket-, Rootfs- und Repositoryfundament

1. Eclipse Repository vorbereiten.
2. Eclipse Snapshot/Staging/Publishing vorbereiten.
3. Eclipse Keyring-Build vorbereiten.
4. PinkStarOS-Metapakete vorbereiten.
5. PinkPkg Grundgerüst vorbereiten.
6. Reproduzierbaren Rootfs-Build bauen.
7. Minimalpakete installieren.
8. Debian-Security-Konfiguration vorbereiten.
9. Eclipse-Testquellen bereitstellen.
10. Mehrfaches Rootfs-Build vergleichen.

Gate-Erfolg: derselbe Rootfs-Inhalt wird mit derselben Debian-/Paket-/Git-Revisionsbasis reproduzierbar erzeugt.

## Gate 2 – Boot und Installation

1. Sputnik Bootmanager als optionales Paket vorbereiten.
2. GRUB-Text-Fallback zuerst fertigstellen.
3. DRM/KMS- und initramfs-Fallback testen.
4. Kosmos Minimalumgebung vorbereiten.
5. Kosmos UEFI/BIOS-Boot testen.
6. Disk-Backend vorbereiten.
7. LUKS/ext4/Btrfs.
8. Erstinstallation in QEMU.
9. Installer-ISO signieren.

Gate-Erfolg: leere Festplatte -> Kosmos -> erster Login -> Netz -> `apt update` -> reboot.

## Gate 3 – P0 Systemdienste

1. PinkPkg D-Bus/polkit.
2. unattended-upgrades.
3. Sanctuary minimal.
4. Orbit Greeter/Lock.
5. Firewall/AppArmor.
6. Hardwaregrundtreiber.
7. Zenit Inventar.
8. Daybreak.

Gate-Erfolg: Installer, Recovery, Greeter, Updates und grundlegender TTY/Rettungsweg funktionieren zusammen.

## Gate 4 – P1

1. Daybreak vollständige Oberfläche.
2. PinkPkg Update-UI-Schnittstelle.
3. Sanctuary vollständige Oberfläche.
4. Zenit Treiber-/Firmwareverwaltung.
5. Sputnik als Default erst nach sicherem Fallback.
6. StarSync MVP.
7. StarSync Portal- und lock-sichere Integration.
8. MoritzEdit Neo Shared-Core-Fork.

Gate-Erfolg: alle P1-Aufgaben haben reproduzierbare Tests, keine Standard-App-/Store-/Konto-/Cloud-Zwangswege.

## Gate 5 – Stable

Nur nach vollständigem:

- QEMU-UEFI/BIOS-Test.
- Hardwarematrix.
- Securityaudit.
- Lizenzeintrag.
- SBOM.
- signierte ISO.
- signierte Paketquellen.
- Release-Manifest.
- Backup-/Restore-Test.
- Support-Doku DE/EN.
- bekannte Fehlerliste.
- Freigabeprüfung.

## Abhängigkeitsmatrix

| Komponente | Benötigt vor Beginn | Kann danach |
|---|---|---|
| Eclipse | Debian-Snapshot, Rootfs-Toolchain, Signiersystem | PinkPkg, alle Pakete |
| PinkPkg | Eclipse-Format, APT-Testquellen, polkit/D-Bus | Orbit-Update-UI, Releaseupgrade |
| Kosmos | Rootfs, Metapakete, Disk-Backend, Sputnik, Daybreak | ISO-/Hardware-Abnahme |
| Sputnik Bootmanager | initramfs-/systemd-Entscheidungen, Secure-Boot-Modell | Kosmos-Default, Recovery |
| Sanctuary | Rootfs, APT, Keyring, Btrfs-Entscheidung | Recovery-Abnahme |
| Zenit | Hardwareinventar, fwupd, udev, APT, polkit | Driver-/FirmwareUI |
| Daybreak | Kosmos-Erstlogin, Orbit-Portale, PinkPkg | Benutzer-Ersteinrichtung |
| StarSync | Orbit-Portale, Netzwerkdienst, Secret Storage | Mirroring, RemoteDesktop |
| MoritzEdit Neo | MoritzEdit-Core, Orbit-Kit-Entscheidung | GUI-Default nach Reife |

## Nichtfreigabekriterien

- Keine reproduzierbare Rootfs-Basis.
- Keine signierte Eclipse-Quelle.
- Keine QEMU-Kosmos-Abnahme.
- Keine Sicherheitsupdates.
- Keine LUKS-/Disk-/Greeter-/Lock-Tests.
- Keine Lizenz-/Source-/SBOM-Basis.
- Keine Recovery-/Backup-Prüfung.
- Keine Domain-/Support-/Sicherheitskontaktstruktur.
