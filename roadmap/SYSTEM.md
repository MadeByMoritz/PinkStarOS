# PinkStarOS — Distributionskern

P0. Hauptrepo koordiniert Versionen, Pakete, Defaults und Installer-Medium. Debian 13 Trixie amd64, später weitere Architekturen nach tatsächlicher Nachfrage.

## Systembasis

- [ ] Reproduzierbaren Rootfs-Build mit mmdebstrap/debootstrap, versionierter Paketliste und Debian-Snapshot für reproduzierbare Builds; laufendes System nutzt unterstützte Security-/Updates-Quellen.
- [ ] Debian-Kernel, systemd, initramfs-tools, GRUB, Mesa/XWayland, PipeWire/WirePlumber, NetworkManager, BlueZ, CUPS/SANE, UDisks2, fwupd, PAM/polkit, chrony.
- [ ] Debian main/contrib/non-free/non-free-firmware nur nach Bedarf und Lizenzprüfung; Intel/AMD-Microcode, WLAN-Firmware; proprietäres NVIDIA optional über Zenit.
- [ ] Keine Debian-Kernpakete unnötig forken; Abhängigkeiten über Metapakete.
- [ ] /usr/lib/os-release und /etc/os-release sauber integrieren (Debian base-files Konflikt berücksichtigen), NAME, PRETTY_NAME, ID=pinkstaros, ID_LIKE=debian, VERSION_ID, eigenes Release und tatsächlicher Debian-Codename separat.
- [ ] /etc/issue, /etc/issue.net, MOTD, Shell-Prompt, Hostname-Defaults, Fastfetch-Erkennung, Systeminfo, Manpages, Hilfe-/Bug-/Support-URLs erst mit existierenden Domains.
- [ ] dpkg-Vendor unter /etc/dpkg/origins/ mit Parent Debian, dpkg-vendor Tests; dpkg ist Debian-Paketwerkzeug für lokale DEBs und Datenbank, APT löst Abhängigkeiten/Downloads. Beide behalten.
- [ ] Saubere Zuständigkeit für /usr/share, /etc, /var/lib, XDG-Pfade und benutzereigene Konfiguration; conffile-Migrationen, kein blindes Überschreiben.
- [ ] Locale DE/EN, Zeitzone, NTP, Tastatur, UTC-RTC/Windows-Dualboot-Hinweise.
- [ ] Orbit als Standard, orbit-greeterd aktivieren erst im Zielsystem; keine konkurrierenden Displaymanager; TTY/Recovery erhalten.
- [ ] MoritzEdit als TUI-Standard, GUI Neo optional nach Reife, Browserauswahl; kein Store, keine Office-Suite oder unnötige Fremdprogramme vorinstallieren.
- [ ] Vorhandene Moritz Fonts, statische TTF ODER variable Fonts, keine Duplikate; Noto/DejaVu für fehlende Zeichen, Emoji/CJK/RTL testen.
- [ ] Branding-Kopien bleiben zunächst temporär; spätere versionierte Asset-Synchronisation, keine kosmetische Großbaustelle.

## Paketplan (später modularisieren; Namen Arbeitsvorschläge)

- [ ] pinkstaros-base / pinkstaros-release: Identität, Abhängigkeiten, Versionsdaten.
- [ ] pinkstaros-defaults: distro-weite Defaults; Konflikte mit orbit-defaults vermeiden.
- [ ] pinkstaros-archive-keyring / pinkstaros-apt-config: vertrauenswürdige Signaturschlüssel, deb822 sources, Pinning.
- [ ] pinkstaros-desktop: orbit-desktop + mzed + notwendige Systempakete; kein Browser-Zwang, Installer setzt gewählten Browser.
- [ ] pinkstaros-minimal: Basis; pinkstaros-standard: bewusst schlanke Standardausstattung.
- [ ] pinkstaros-installer / pinkstaros-boot-theme / pinkstaros-recovery / pinkstaros-welcome / pinkstaros-drivers / pinkstaros-security / pinkstaros-docs: später nach Projektzuständigkeit.
- [ ] PinkPkg, Sputnik Bootmanager, StarSync, Daybreak, Sanctuary, Zenit und MoritzEdit Neo als getrennte Pakete; kein separates Browser-Brandingpaket; Orbit-Paketnamen unverändert lassen.
- [ ] Debian Policy, Depends/Recommends, Conflicts/Replaces nur falls nötig, systemd units, trigger, maintainer scripts, Manpages, Lizenzdateien, upgrade/remove/purge testen.

## Systemdienste

- [ ] MoritzLabs-DNS/NTP/NTS nach Orbit-Vorgaben integrieren; DHCP/manuelle/802.1X-Netz-DNS priorisierbar, Captive Portal, Offline und Ausfall testen; kein harter Zwang zu eigenen Diensten.
- [ ] DNS-Privacy, NTS-Zertifikate/Bootstrapping der Uhr, IPv4/IPv6, sinnvolle Fallbacks.
- [ ] Firewall, AppArmor, keine unnötigen Listener; SSH nur explizit aktivieren.
- [ ] Systemupdates über Debian und Eclipse; PinkPkg als CLI, Orbit als Status-UI; keine App-spezifischen Updater erzwingen.
- [ ] Erstes Booten, Recovery, Installer und Release-Pipeline verknüpfen.

## Installationsmedium

Kein allgemeines Live-OS. Kosmos startet aus einem minimalen Installer-System und schreibt PinkStarOS auf den Datenträger. Bootfähige Hybrid-ISO und USB, UEFI/BIOS, signierte Bootkette prüfen. Offline-Installationsbasis und optionale Netzwerkdownloads. Details in [Kosmos](projekte/KOSMOS.md), [Sputnik Bootmanager](projekte/SPUTNIK.md).

## Abnahme

- [ ] Leeres QEMU-Laufwerk -> Installer -> erster Login -> Netzwerk -> apt update -> Sicherheitsupgrade -> reboot.
- [ ] Installation ohne Internet; bereits vorhandene Daten bleiben bei nicht-destruktiver Option erhalten.
- [ ] Kein Debian-Branding an bewusst überschriebenen UI-Stellen; Debian-Herkunft nicht verschleiern.
- [ ] Upgrade/Entfernen/Purge eigener Pakete, Recovery, keine Fehler durch überlappende Paketdateien.
