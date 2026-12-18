# PinkPkg — Paketverwaltung und Systemupdates

Arbeitsname: PinkPkg, Repo MadeByMoritz/PinkPkg, Paket/Befehl `pinkpkg`, Rust. Kein Store, kein eigener Resolver, kein neues Paketformat. APT und dpkg bleiben vollständig benutzbar.

## Architektur

- [ ] Dünne CLI über APT; zuerst exec mit Argumentvektor (kein Shell-String), Exit-Codes, Signale, STDIN/TTY und Fortschritt korrekt weiterreichen.
- [ ] Syntax/Optionen so weit wie möglich 1:1: `pinkpkg update`, `upgrade`, `full-upgrade`, `install`, `reinstall`, `remove`, `purge`, `autoremove`, `search`, `show`, `list`, `clean`, `autoclean`, `edit-sources`, `satisfy`, `depends`, soweit vom gewählten APT-Frontend unterstützt.
- [ ] apt-get/apt-cache-Sonderbefehle nur dokumentiert abbilden; kein erfundenes Versprechen vollständiger Flags-Kompatibilität. Unbekannte Optionen klar ablehnen bzw. weiterreichen.
- [ ] apt install ./datei.deb, apt install dpkg, sudo apt und dpkg funktionieren unabhängig von PinkPkg; lokale Pakete samt Abhängigkeiten.
- [ ] --help/--version, Bash/Zsh/Fish-Completion, DE/EN, Manpages; sudo wie bei apt, Suchbefehle unprivilegiert.
- [ ] Locks, dpkg-Konfiguration, kaputte Abhängigkeiten, unvollständige Downloads, Proxy, Netzwerkfehler, Platz und Exit-Code exakt behandeln.
- [ ] Kein automatisches Hinzufügen fremder Repos, keine zufälligen GitHub-Binaries direkt als root installieren, keine unsignierten Updates.
- [ ] APT holt Debian-Pakete und eigene Pakete aus Eclipse in derselben Transaktion. GitHub liefert Release-DEBs an die serverseitige Pipeline. Auf Clients kein GitHub-Token und kein eigener GitHub-Updater nötig.
- [ ] mzed/Orbit und andere systemverwaltete Programme deaktivieren ihren internen Selbst-Updater soweit nötig; installierte Dateien gehören dpkg.

## Systemupdates

- [ ] Orbit-Settings zeigt Paketstatus, verfügbare Sicherheitsupdates, letzte Prüfung, Fortschritt, Neustartbedarf; kein Store und kein App-Katalog.
- [ ] unattended-upgrades für Debian-Sicherheitsupdates mit klarer Origin-Policy; eigene Security-Fixes signiert aus Eclipse; Benutzer kann Zeitfenster festlegen.
- [ ] Privilegierte Aktionen über eng definierte polkit-/D-Bus-Schnittstelle oder explizit autorisierte APT-Transaktion; keine beliebigen Root-Kommandos.
- [ ] Releaseupgrade separat planen: preflight, Backup, Speicher, fremde Quellen, Paketkonflikte, Migration von PinkStarOS-Versionen, detaillierte Logs.
- [ ] Debian 13 -> Debian 14 erst nach stabilem Debian 14 und geprüfter eigener Releasekette. Kein simples sed auf sources; Debian-Release-Notes und Testmigration beachten.
- [ ] Abbruch/Recovery: dpkg --configure -a / apt --fix-broken install als explizite, geprüfte Reparatur; kein blindes Rollback-Versprechen. Kernel-Fallback, Sanctuary-Snapshot falls vorhanden.

## Tests

- [ ] APT-Vergleich für stdout/stderr/Exit-Code, Flags, TTY, SIGINT, gleichzeitiges apt, Simulation, lokale DEBs.
- [ ] Upgrade von Orbit/mzed über signiertes Eclipse, Security-Update aus Debian, Fehler bei falscher Signatur und abgelaufenem Index.
- [ ] Kein apt-get-Aufruf durch GUI mit frei injizierbaren Argumenten; Rechteaudit.
