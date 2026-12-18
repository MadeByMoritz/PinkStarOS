# Repository-Vorbereitung

## Verbindliche Repositoryliste

| Repository | Sichtbarkeit | Rolle | Status |
|---|---|---|---|
| [MadeByMoritz/PinkStarOS](https://github.com/MadeByMoritz/PinkStarOS) | vorhanden | Koordinierung, Rootfs-, Paket-, Installer- und Releaseplanung | lokal vorbereitet |
| [MadeByMoritz/orbit](https://github.com/MadeByMoritz/orbit) | vorhanden/public | read-only Referenz für Desktop-, Compositor-, Shell-, Greeter- und Portal-Entwicklung | nicht kopieren, nicht forken |
| [MadeByMoritz/MoritzEdit](https://github.com/MadeByMoritz/MoritzEdit) | vorhanden/public | Upstream-Quelle für TUI und Editor-Core | nicht direkt ändern |
| [MadeByMoritz/fonts](https://github.com/MadeByMoritz/fonts) | vorhanden/public | Font-Quellen und Release-Artefakte | read-only außerhalb dieses Repository |
| styleguide-for-all | vorhanden laut Eigentümer; Adresse/Zugriff nicht bestätigt | gemeinsamer Styleguide | ausschließlich lesbar; kein Push, PR nur nach vorheriger Zustimmung |
| [MadeByMoritz/Kosmos](https://github.com/MadeByMoritz/Kosmos) | public, leer | Rust-/Orbit-Kit-Installer und Installer-ISO | Vorlagen lokal; Push mit HTTP 403 abgelehnt |
| [MadeByMoritz/Eclipse](https://github.com/MadeByMoritz/Eclipse) | public, leer | aptly, Paketquellen, signierte Releases, SBOM und Release-Pipeline | Vorlagen lokal |
| [MadeByMoritz/PinkPkg](https://github.com/MadeByMoritz/PinkPkg) | public, leer | PinkStarOS-Paketverwaltung und Systemupdate-CLI | Vorlagen lokal |
| MadeByMoritz/Sputnik-Bootmanager | Zugriff/Name nicht bestätigt | GRUB-Theme und Rust-Bootsplash | Vorlagen lokal |
| [MadeByMoritz/Sanctuary](https://github.com/MadeByMoritz/Sanctuary) | public, leer | Recovery, Diagnose, Reparatur und Backup | Vorlagen lokal |
| [MadeByMoritz/Zenit](https://github.com/MadeByMoritz/Zenit) | public, leer | Hardware-, Treiber-, Firmware- und fwupd-Integration | Vorlagen lokal |
| [MadeByMoritz/Daybreak](https://github.com/MadeByMoritz/Daybreak) | public, leer | Ersteinrichtung und First-Boot-Assistent | Vorlagen lokal |
| [MadeByMoritz/StarSync](https://github.com/MadeByMoritz/StarSync) | public, leer | Android-Companion, Mirroring, Clipboard, Netzwerk und Geräteverwaltung | Vorlagen lokal |
| [MadeByMoritz/MoritzEdit-Neo](https://github.com/MadeByMoritz/MoritzEdit-Neo) | public, Fork von MoritzEdit | vollständige GUI des MoritzEdit-Ökosystems | Vorlagen lokal; vorhandenen Fork erhalten |

## Kurzbeschreibungen

- **PinkStarOS:** „PinkStarOS — Debian-based operating system by MoritzLabs.“
- **styleguide-for-all:** „Shared design, UX and engineering standards for PinkStarOS projects.“
- **Kosmos:** „Kosmos — installer-only system installer for PinkStarOS.“
- **Eclipse:** „Eclipse — signed package repository and release infrastructure for PinkStarOS.“
- **PinkPkg:** „PinkPkg — package-management and system-update CLI for PinkStarOS.“
- **Sputnik-Bootmanager:** „Sputnik Bootmanager — GRUB theme and Rust bootsplash for PinkStarOS.“
- **Sanctuary:** „Sanctuary — recovery, backup and restore tools for PinkStarOS.“
- **Zenit:** „Zenit — hardware, driver and firmware integration for PinkStarOS.“
- **Daybreak:** „Daybreak — first-run setup assistant for PinkStarOS.“
- **StarSync:** „StarSync — Android device integration and Phone Link features for PinkStarOS.“
- **MoritzEdit-Neo:** „MoritzEdit Neo — full VS Code-like GUI for the MoritzEdit ecosystem, integrated with PinkStarOS.“

## Verbindliches Repository-Layout

Die folgende Struktur ist ein Vorschlag für spätere Entwicklung, keine Zusage, dass diese Dateien bereits existieren. Keine leeren Code-/Builddateien oder unentschiedenen Lizenzen vorab erzeugen. Die heute vorbereiteten Dokumente stehen in [repo-vorlagen](repo-vorlagen/README.md).

```text
README.md
LICENSE
NOTICE
SECURITY.md
SUPPORT.md
CONTRIBUTING.md
CODE_OF_CONDUCT.md
.editorconfig
.gitignore
.github/
  CODEOWNERS
  ISSUE_TEMPLATE/
  PULL_REQUEST_TEMPLATE.md
docs/
  architecture/
  decisions/
  interfaces/
  packaging/
  testing/
  security/
  accessibility/
examples/
scripts/
tests/
```

Für Rust-Projekte kommen zusätzlich:

```text
Cargo.toml
rust-toolchain.toml
Cargo.lock
deny.toml
clippy.toml
rustfmt.toml
.cargo/config.toml
xtask/
```

Für Debian-Pakete kommen zusätzlich:

```text
debian/
  control
  rules
  changelog
  copyright
  source/
  tests/
packaging/
  deb822/
  systemd/
  pam/
  polkit/
  apparmor/
  man/
  locale/
  metainfo/
```

Keine Secrets, privaten Hostnamen, DNS-Zonen, Zertifikate oder SSH-Schlüssel werden committed.

## Fork-Regel für MoritzEdit-Neo

1. GitHub-Fork von `MadeByMoritz/MoritzEdit` in `MadeByMoritz/MoritzEdit-Neo`.
2. Den Fork öffentlich setzen.
3. `upstream` auf `MadeByMoritz/MoritzEdit` halten.
4. Den bestehenden TUI-Core nicht ersetzen oder umbenennen.
5. Gemeinsam nutzbare Core-Funktionen in klar versionierte Libraries extrahieren.
6. Die GUI als eigene Anwendung aufbauen, nicht als verstecktes Flag oder Modus.
7. Kein Root-GUI als Standard.
8. DE/EN, Linux-Pakete, Tastaturzugriff und Crash-/Dateifehler als Abnahmekriterien festhalten.
