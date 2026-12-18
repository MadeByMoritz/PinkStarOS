# Systembasis und Paketvorbereitung

## Ziel

PinkStarOS 1.x beginnt auf Debian 13 `trixie`, amd64. Das Hauptrepository koordiniert Versionen, Identität, Pakete, Defaults und Release-Artefakte. Der Releasebau darf keine nicht reproduzierbare Manuellschritte oder freien unversionierten `apt install` enthalten.

## Verbindliche Rootfs-Eingaben

- Reproduzierbare Paketliste mit exakten Debian-Snapshot-Quellen.
- Gepinnte Versionsquelle für das Rootfs.
- Gepinnter Build-Container oder ephemere Rootless-VM.
- Gepinnte `mmdebstrap`-/`debootstrap`-/Debootstrap-Komponente.
- Gepinnte Rust-Toolchain je Projektrepository.
- Gespeichertes Buildmanifest mit:
  - Datum und Zeitzone
  - Debian-Codename
  - Debian-Repositorystand
  - Architektur
  - Kernelversion
  - Paketliste inklusive Hash
  - eigene Paketversionen
  - Git-Commit-SHAs
  - ISO-HASH
  - Buildhost-Umgebung ohne geheime Werte
- Lockfiles und vendorable oder prüfbare Rust-Abhängigkeiten.
- Stable-/Testing-/Nightly-Paketkanäle mit klaren Differenzen.

## Basispakete

Die Paketliste darf erst einfrieren, nachdem folgende Gruppen separat akzeptiert sind:

- Linux-Kernel, initramfs-tools, systemd, GRUB.
- DRM/Mesa/XWayland.
- PipeWire/WirePlumber/PipeWire-Audio.
- NetworkManager, BlueZ, CUPS, SANE, UDisks2, fwupd.
- PAM, polkit, chrony.
- Intel-/AMD-Microcode nach Hardwareziel.
- WLAN- und Gerätenieder-Firmware aus prüfbaren Debian-Komponenten.
- Proprietäres NVIDIA ausschließlich über Zenit, erst nach Lizenz- und Paketprüfung.
- Orbit-Desktop, Greeter und native Desktop-Programme.
- MoritzEdit TUI `mzed`.
- Moritz Beat/Code/Pulse Fonts.
- Locale-, Tastatur- und Zeitzonendaten.

Debian-Kernpakete werden nicht ersetzt oder unnötig geforkt. Abhängigkeiten laufen über kleine, klare Metapakete.

## Metapakete

### `pinkstaros-base`

- Versionskonstanten.
- Abhängigkeiten auf Kernbestandteile.
- Keine große Desktop-Auswahl.
- Keine Browserabhängigkeit.
- Keine proprietäre Treiberauswahl.
- Upgrade-/Remove-/Purge-Test erforderlich.

### `pinkstaros-release`

- Release-ID und Version.
- `/usr/lib/os-release`-Daten.
- `/etc/os-release`-Anteil kompatibel mit `base-files`.
- Debian-Codename getrennt vom PinkStarOS-Release halten.
- `VERSION_ID`, `VERSION_CODENAME`, `BUILD_ID`, `SUPPORT_URL`, `BUG_REPORT_URL`.
- `dpkg --print-architecture`.

### `pinkstaros-defaults`

- Konflikte mit `orbit-defaults` erkennen.
- Locale DE/EN als Startauswahl.
- Tastatur-, UTC-/Zeit- und Dualbootvorgaben.
- Keine Benutzerkonfiguration ohne nachvollziehbare Migration überschreiben.

### `pinkstaros-archive-keyring`

- Öffentliche Eclipse-Signaturschlüssel.
- Dedizierter öffentlicher Keyring unter `/usr/share/keyrings`, über `Signed-By` auf die Eclipse-Quelle beschränkt.
- Keine privaten Schlüssel.
- Schlüsselrotation und Widerruf dokumentieren.

### `pinkstaros-apt-config`

- `deb822`-Source-Datei.
- `Signed-By` auf Keyringdatei.
- `pinkstar-trixie` und spätere Codenamen eindeutig trennen.
- Debian-Security-Quellen separat.
- Pinning niedriger als sicher nötig, niemals libc/kernel ohne dokumentierten Zweck.

### `pinkstaros-desktop`

- Orbit-Desktop.
- Greeter.
- MoritzEdit TUI.
- notwendige Desktopdienste.
- Keine Browserpflicht.
- Keine Office-Suite.
- Keine Store-/Katalog-Anwendung.
- Der gewählte Browser wird über Kosmos eingestellt.

### `pinkstaros-minimal`

- Kein Orbit-Desktop notwendig.
- TTY und Recovery erhalten.
- Nur Pakete für ersten Login, Netz und Update.

### `pinkstaros-standard`

- Bewusst schlank.
- Keine fremden Apps außer klaren Basiskomponenten.
- Keine ungeprüften Empfehlungen.

### Weitere Pakete

- `pinkstaros-installer`
- `pinkstaros-boot-theme`
- `pinkstaros-recovery`
- `pinkstaros-welcome`
- `pinkstaros-drivers`
- `pinkstaros-security`
- `pinkstaros-docs`
- `pinkpkg`
- `sputnik-bootmanager`
- `starsync`
- `daybreak`
- `sanctuary`
- `zenit`
- `moritzedit-neo`

Komponentpakete dürfen Orbit-Paketnamen nicht ändern.

## OS-Identität

Für `/usr/lib/os-release` und `/etc/os-release` sind folgende Felder für Revisionssicherheit vorzubereiten:

- `NAME=PinkStarOS`
- `PRETTY_NAME=PinkStarOS`
- `ID=pinkstaros`
- `ID_LIKE=debian`
- `HOME_URL`
- `SUPPORT_URL`
- `BUG_REPORT_URL`
- `VERSION`
- `VERSION_ID`
- `VERSION_CODENAME`
- `BUILD_ID`
- `DEBIAN_CODENAME=trixie`

Keine `base-files`-Überschreibung darf bei Upgrades automatisch verlorengehen. Debian-Herkunft bleibt sichtbar und wird nicht verschleiert.

Zusätzlich vorbereiten:

- `/etc/dpkg/origins/pinkstaros`
- `Vendor`, `Vendor-URL`, `Bugs`, `Parent`
- `/etc/issue`
- `/etc/issue.net`
- MOTD
- Shell-Prompt-Basis
- Hostname-Defaults
- Fastfetch-Erkennung
- Manpages
- DE-/EN-Support- und Fehlerlinks erst nach Domains

## Zuständigkeit von Pfaden

| Pfad | Verantwortung |
|---|---|
| `/usr/lib/pinkstaros/` | vom Paket verwaltete unveränderliche Konstanten |
| `/etc/pinkstaros/` | Verwaltungsdefaults und lokale Überschreibungen |
| `/var/lib/pinkstaros/` | persistenten Anwendungs-/Systemzustand |
| `/var/log/pinkstaros/` | definierte PinkStarOS-Logs |
| `/var/cache/pinkstaros/` | Build-/Download-/Update-Caches |
| `~/.config/pinkstaros/` | nutzereigene Konfigurationsdaten |
| `/run/pinkstaros/` | flüchtiger Laufzeitstatus |

Paketupgrades dürfen keine fremden conffiles überschreiben. Migration erfolgt mit Versionsmarker, Backup und dokumentierter Merge-/Keep-/Replace-Regel.

## Rootfs und Buildreihenfolge

1. Debian-Snapshot und Architektur prüfen.
2. Basissystem und Kernel bauen.
3. Systempakete und Identity-Pakete installieren.
4. Eclipse-Keyring installieren.
5. PinkPkg installieren.
6. Orbit-Pakete installieren.
7. Moritz Fonts installieren.
8. Sputnik Bootmanager installieren.
9. Daybreak für First Boot markieren.
10. Sanctuary Recovery-Komponenten integrieren.
11. Zenit-Datenbank/Assets vorbereiten.
12. Kosmos-ISO separat aus dem geprüften Rootfs bauen.
13. Rootfs-, Paket- und ISO-Hash erzeugen.
14. Eclipse-Manifest signieren.
15. Release-Dateien in Staging veröffentlichen.

## Exakte Paketprüfung

Für jedes Paket in Eclipse:

- Upstream-Repository.
- Upstream-Tag oder -Commit.
- Architektur.
- Paketdatei.
- Quellpaket.
- Build-Rezept.
- erwartete Dateiliste.
- SHA256.
- Lizenz.
- Copyright.
- `debian/copyright`.
- Signaturnachweis.
- Abhängigkeiten.
- Conflicts/Replaces.
- Pre-/Postinst-/Postrm-Verhalten.
- Systemd-/Polkit-/PAM-/AppArmor-Dateien.
- Locale-Dateien.
- Manpages.
- Upgrade von aktueller Version.
- Remove.
- Purge.
- Lintian-Befund.
- SBOM.
- Reproduzierbarer Wiederaufbau.

## Abnahmekriterien

- Leerer QEMU-Datenträger kann ohne Live-Desktop installiert werden.
- Nach dem ersten Login startet Orbit.
- Netzwerk funktioniert.
- `apt update` erreicht Debian und Eclipse.
- Ein signiertes Security-Update wird installiert.
- Ein UEFI- und ein BIOS-Boot werden abgenommen.
- Kein Startmedium wird verändert.
- Nicht gewählte Datenträger bleiben unverändert.
- Upgrade, Remove und Purge erzeugen keine Paketkonflikte.
- Recovery, Greeter, TTY und Bluetooth/WLAN-Grundzustand bleiben verfügbar.
