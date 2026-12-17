# Nebel — APT-Archiv, Paketbuilds und Release-Infrastruktur

Arbeitsname, Repo MadeByMoritz/moritz-nebel. aptly ist das Backend; kein eigener Repository-Server-Code nötig. GitHub ist Quell-/Release-Plattform, MoritzLabs hostet veröffentlichte signierte APT-Metadaten und DEBs (konkrete Domain noch offen).

- [ ] Pro Paket: upstream repo, Release-Tag/Commit, erwartete Artefakte, Architektur, SHA256, Herkunftsnachweis, Lizenz, Build-Rezept.
- [ ] GitHub Release beobachten/auf Knopfdruck importieren; nur erlaubte Repositories/Tags, Artefakte validieren; bei Bedarf selbst in sauberem Debian 13 bauen.
- [ ] Quarantäne/Staging; dpkg-deb, lintian, Tests, Abhängigkeiten und SBOM; keine ungetestete Veröffentlichung direkt nach Push.
- [ ] aptly local repo -> snapshot -> publish; stable/testing/nightly getrennt, z.B. pinkstar-trixie und spätere Debian-Basis eindeutig unterscheiden.
- [ ] GPG InRelease/Release, SHA256, Signed-By-Keyring; Signierschlüssel getrennt vom Buildworker, Backup/Rotation/Widerruf; keine Secrets in Actions.
- [ ] HTTPS, statisches Hosting/CDN optional, atomisches Publish, Index- und Pool-Konsistenz, Cache-Control, Verfügbarkeit, Backups, alte Pakete/Quellen.
- [ ] Debian-Quellen bleiben separat; Pinning so niedrig/eng wie nötig, keine versehentliche Überschreibung von libc/Kernel/apt.
- [ ] Release manifest: ISO-Hash, Paketversionen, Git-SHAs, Debian-Basis, build date, Changelog, Supportzeitraum.
- [ ] Self-hosted Runner oder lokale isolierte Proxmox-VM, ephemere Container, rootless soweit möglich; fremde PRs ohne Heimnetz-/Signierzugriff.
- [ ] Reproduzierbare Builds, Cargo.lock, vendoring/prüfbare Rust-Quellen, Build-Toolchain-Versionen, getrennte Source-Pakete.
- [ ] QEMU-Install-/Upgrade-Smoke-Tests vor Stable; signierte ISO-Prüfsummen und Downloadserver.
- [ ] Restore-Test für Repository, Schlüsselwechseltest, CDN-Ausfalltest; Debian-Sicherheitsupdates bleiben bei Nebel-Ausfall erreichbar.
