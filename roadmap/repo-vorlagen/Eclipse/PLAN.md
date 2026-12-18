# Eclipse — vollständiger Vorbereitungsplan

**Status:** Planung. Eclipse ist die signierte Paket- und Release-Infrastruktur für PinkStarOS, kein eigener Paketmanager oder fertiger Archivserver.

## Zweck und Vertrauen

- Debian-APT-Archive bleiben getrennt. Eclipse liefert PinkStarOS-eigene DEBs und Metadaten über ein etabliertes aptly-Backend.
- GitHub ist Quellen-/Artefaktplattform, nicht Client-Updater. Import nur für erlaubte Repositories, Tags und erwartete Artefakte.
- Buildworker, Importbereich und Signiersystem voneinander und vom privaten Netz isolieren; fremde PRs erhalten keinerlei Signier-, Secret- oder Heimnetzzugriff.
- Inspiration: Debian Archive/apt-secure, aptly Snapshots und reproduzierbare Debian-Builds; keine fremden Schlüssel oder Infrastruktur übernehmen.

## Paketaufnahme

- [ ] Pro Paket Quellrepository, Commit/Tag, Verantwortliche, Architektur, Quell- und Binärartefakte, SHA256, Herkunftsnachweis, Lizenz und Buildrezept erfassen.
- [ ] Release-Beobachtung oder manuellen Import definieren; unerwartete Tags/Dateien, Architektur- und Paketnamen ablehnen.
- [ ] Bei Bedarf in sauberer, gepinnter Debian-13-Umgebung bauen; Cargo.lock und überprüfbare Rust-Quellen vorsehen.
- [ ] Artefakte zuerst in Quarantäne: `dpkg-deb`, Lintian, Lizenz-/Noticeinventar, Abhängigkeitsauflösung, SBOM, Install/Upgrade/Remove/Purge und Herkunft prüfen.
- [ ] Erst nach expliziter Freigabe in Staging aufnehmen. Fehler oder fehlende Nachweise stoppen die Veröffentlichung sichtbar.

## Kanäle und Veröffentlichung

- [ ] Getrennte `nightly`, `testing`, `stable`-Snapshots für eindeutig benannte Debian-Basis; stabile Snapshots unveränderlich behandeln.
- [ ] Ablauf dokumentieren: lokales aptly-Repo → geprüfter Snapshot → signiertes Publish → atomare Bereitstellung → Prüfung der öffentlich ausgelieferten Indizes und Pools.
- [ ] GPG `InRelease`/`Release`, SHA256 und dedizierten `Signed-By`-Keyring bereitstellen; keine privaten Schlüssel in Git oder Actions.
- [ ] Offline-/getrenntes Signieren, Schlüsselbackup, Zugriffskontrolle, Rotation, Widerruf, Ablauf und Notfallverfahren definieren.
- [ ] HTTPS, Cache-Control, konsistente Indizes/Pools, Backup, Retention, Verfügbarkeit und optional CDN planen.
- [ ] APT-Pinning eng begrenzen, damit Debian libc, Kernel und apt nicht versehentlich überschrieben werden.
- [ ] Manifest mit ISO-Hash, Paketversionen, Git-SHAs, Debian-Basis, Architektur, Buildzeit, Changelog und Supportzeitraum veröffentlichen.
- [ ] Debian-Sicherheitsquellen bleiben auch bei Ausfall von Eclipse erreichbar.

## Schnittstellen

- PinkStarOS liefert vertrauenswürdige Quelldefinition und öffentlichen Keyring als versionierte Debian-Pakete.
- PinkPkg verwendet unverändertes APT; kein GitHub-Token auf Clients.
- Kosmos konsumiert überprüfte Rootfs-/Paketmanifeste; Sanctuary benötigt dokumentierte Wiederherstellung von Keyring und Quellen.
- ISO-Signierung und Paketarchiv-Signierung getrennt verantworten; kein erfundenes Sicherheitsversprechen über Secure Boot.

## Abnahme

- [ ] Reproduzierbarer Paketbau in isoliertem Debian 13 mit dokumentiertem Toolchain- und Snapshotstand.
- [ ] Import unbekannter Herkunft, falscher Hash, falsche Architektur, abgelaufener Index und kaputte Signatur werden abgelehnt.
- [ ] Upgrade aus signiertem Eclipse und Debian-Security in derselben APT-Umgebung erfolgreich; keine unerwünschte Debian-Paketüberschreibung.
- [ ] QEMU-Install-/Upgrade-Smoke-Test vor Stable; Signaturprüfung von ISO und Prüfsummen.
- [ ] Vollständiger Restore von Repository und Metadaten, Schlüsselrotation und CDN-/Eclipse-Ausfall mit Nachweisen getestet.
- [ ] Lizenzpflichten, Quellpakete, SBOM, Sicherheitskontakt und Supportdauer vor öffentlichem Stable klären.
