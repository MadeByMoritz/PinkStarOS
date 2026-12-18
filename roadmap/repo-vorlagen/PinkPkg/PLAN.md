# PinkPkg — vollständiger Vorbereitungsplan

**Status:** Planung. PinkPkg ist die APT-kompatible Paket- und Systemupdate-Schnittstelle für PinkStarOS. APT und dpkg bleiben unabhängig nutzbar.

## Unverhandelbare Grenzen

- Dünner Rust-Aufruf über vorhandene Debian-APT-Werkzeuge mit Argumentvektor, nicht mit Shell-String; kein eigener Resolver, Paketformat oder Store.
- Debian- und Eclipse-Quellen bleiben signiert und separat; Clients brauchen keine GitHub-Tokens und keinen GitHub-Systemupdater.
- Kein automatisches Hinzufügen fremder Repositories, keine unsignierten Updates oder direkten unbekannten GitHub-Binaries als root.
- Inspiration: Debian `apt`, `apt-get`, `apt-cache`, `unattended-upgrades` und PackageKit-Sicherheitsgrenzen; Unterschiede ausdrücklich dokumentieren.

## CLI-Vertrag

- [ ] Befehl und Paketname `pinkpkg`; `--help`, `--version`, DE/EN, Manpage und Bash-/Zsh-/Fish-Completion.
- [ ] `update`, `upgrade`, `full-upgrade`, `install`, `reinstall`, `remove`, `purge`, `autoremove`, `search`, `show`, `list`, `clean`, `autoclean`, `edit-sources`, `satisfy`, `depends` soweit tatsächlich vom gewählten Frontend unterstützt.
- [ ] Für jedes Kommando dokumentieren: ausführendes APT-Frontend, Rechte, unterstützte Flags, stdin/TTY, Ausgabe, Exit-Codes, Signals und Beispiele.
- [ ] Unbekannte Optionen anhand einer klaren dokumentierten Strategie ablehnen oder sicher weiterreichen; keine unzutreffende 100-%-Kompatibilität behaupten.
- [ ] `apt install ./datei.deb`, `apt install dpkg`, `sudo apt` und `dpkg` funktionieren weiterhin unabhängig.
- [ ] APT-Locks, gleichzeitige Transaktionen, kaputte Pakete, Proxy, Netzwerk, Speicherplatz und Abbruch sichtbar behandeln; niemals Erfolg vortäuschen.

## Systemupdate und Rechte

- [ ] Update-Status, Herkunft, Sicherheitsupdates, letzte Prüfung, Fortschritt, Neustartbedarf und Fehler für eine spätere Orbit-Settings-Oberfläche bereitstellen.
- [ ] Privilegierte Aktionen ausschließlich über eng definierte polkit-/D-Bus-Operationen oder explizit autorisiertes APT. Keine generische Root-Command-API und keine frei injizierbaren Argumente.
- [ ] Debian-Security mittels `unattended-upgrades` und klarer Origin-Policy vorbereiten; eigene Security-Fixes signiert aus Eclipse; Zeitfenster und Benutzerkontrolle definieren.
- [ ] dpkg-verwaltete Dateien dürfen nicht durch konkurrierende App-Selbstupdater still ersetzt werden.
- [ ] Releaseupgrade gesondert planen: Preflight, Backup, Platz, Drittquellen, Paketkonflikte, Migration und detaillierte redigierte Logs.
- [ ] Debian 13 → 14 erst nach stabiler Debian-Veröffentlichung und geprüfter eigener Migration; kein blindes `sed` auf sources.
- [ ] Wiederherstellung mit expliziter Bestätigung, z. B. `dpkg --configure -a` oder `apt --fix-broken install`; Sanctuary-/Kernel-Fallback dokumentieren, kein blindes Rollback versprechen.

## Abnahme

- [ ] Vergleich mit APT für stdout/stderr, Exit-Codes, Flags, TTY, SIGINT, Simulation, lokale DEBs und paralleles apt.
- [ ] Debian-Security und Eclipse-Paket in kontrollierter VM installieren/upgraden; fehlende oder falsche Signatur und abgelaufenen Index ablehnen.
- [ ] Rechteaudit und Tests gegen Shell-/Argumentinjektion, unautorisierte D-Bus-Aufrufe und Lock-Races.
- [ ] Unterbrochene Transaktionen und Reparaturweg reproduzierbar prüfen.
- [ ] Packaging: Debian Policy, Manpages, Completion, DE/EN, Install/Upgrade/Remove/Purge und reproduzierbarer Build.
