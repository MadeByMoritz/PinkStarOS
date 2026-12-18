# Systemdienst-Vorbereitung

## Grundprinzipien

- Debian-Kernsystem und Standarddienste bleiben bestmöglich unverändert.
- PinkStarOS fügt keine Dienstabhängigkeit hinzu, wenn Debian oder etablierte Standardwerkzeuge dieselbe Aufgabe erfüllen.
- Jeder Netzwerkdienst ist standardmäßig ohne unnötige Listener und ohne Telemetrieanforderung konfigurierbar.
- MoritzLabs-Dienste dürfen keine Pflichtabhängigkeit sein.
- Debian-Security muss bei Ausfall von MoritzLabs/Eclipse weiterhin erreichbar sein.
- SSH wird nicht standardmäßig aktiviert.
- Keine privaten Schlüssel, Tunnels, Tokens oder Zugangsdaten werden im Repository gespeichert.

## DNS

Vorbereiten:

- NetworkManager als verwaltende Schnittstelle.
- systemd-resolved oder etablierter Debian-Standard; kein paralleler Resolver.
- DHCP-DNS, manuelle DNS, 802.1X-DNS und IPv6-RDNSS mit Prioritäten.
- Fallback auf Debian-fähige öffentliche DNS-Resolver.
- Captive-Portal-Erkennung.
- Offlinebetrieb.
- IPv4/IPv6-Koexistenz.
- Ausfall eines konfigurierten DNS-Servers.
- DNS-Privacy als optionale Einstellung.
- klare Kennzeichnung erzwungener/proxyierter Suchpfade.

Akzeptanz:

- Kein DNS hängt beim Ausfall einer lokalen oder externen Quelle.
- NetworkManager zeigt den effektiven Resolver eindeutig.
- Captive Portal öffnet eine Browser-/Systemseite.
- Die 802.1X-Richtlinie kann unter realem Schul-/Firmennetz geprüft werden.

## NTP und NTS

Vorbereiten:

- chrony als Systemzeitdienst.
- UTC-RTC im Standard.
- Windows-Dualboot-Hinweis.
- NTS als Option mit Bootstrapping.
- DNS/NTS-Ausfall mit sinnvoller Uhr-Fortsetzung.
- Keine Hard-Fail-Abhängigkeit von MoritzLabs.
- Zeitänderungen werden protokolliert.

Akzeptanz:

- Ohne Netz startet das System sauber.
- Bei wiederkehrender Zeitquelle wird die Uhr validiert.
- Verschlüsselte Systeme sind nicht blockiert, wenn NTS ausfällt.
- Kein falsches Zertifikats-/Uhrvalidierungsversprechen.

## Firewall

Vorbereiten:

- nftables/UFW-/Debian-Standardentscheidung dokumentieren.
- Keine standardmäßig offenen sensiblen Ports.
- CUPS, SSH, Avahi, Samba, WebDAV und RDP nur explizit.
- Incoming-/Outgoing-Policy je Systemprofil.
- AppArmor für Orbit-/Portal-/Browser-Schnittstellen.
- D-Bus-Policy für PinkPkg, Zenit, Sanctuary und StarSync.
- polkit-Rules mit minimalen Aktionen.
- Keine `NOPASSWD`-Root-Schale.

Akzeptanz:

- `ss -ltnp` und `ss -lunp` werden im Release-Test erfasst.
- Keine unbekannten Listener.
- Nach Deaktivierung optionaler Funktionen werden Dienste gestoppt.
- Rootaktionen werden einzeln protokolliert.

## AppArmor

Vorbereiten:

- Profile für Browser-Sandbox.
- Profile für Portal-/Bildschirmfreigabe.
- Profile für Root-Backend von Kosmos.
- Profile für PinkPkg-Helfer.
- Profile für Eclipse-Importprozesse.
- Profile für StarSync/Netzwerkdienst.
- Lesbare Fehler, keine stillen Permissions.

Akzeptanz:

- Deny-Modus oder sauberer Enforcement-Modus vor Stable festlegen.
- Keine unautorisierte IPC-/Dateizugriffsroute.
- Crash/Fallback keine Privilege-Erweiterung.

## SSH

- Standardmäßig inaktiv.
- Aktivierung nur nach expliziter Zustimmung.
- Keine Root-Login-Freigabe.
- Schlüsselbasierte Anmeldung bevorzugt.
- Passwortauthentifizierung erst nach Prüfung.
- Firewall-Integration.
- Dokumentierte Recovery-/Support-Absage.

## Updates

Vorbereiten:

- `unattended-upgrades` für Debian-Security.
- Eclipse-Origin in separater Trust-/Pin-Regel.
- Keine fremden APT-Sources.
- PinkPkg als CLI.
- Orbit-UI über abgegrenzte D-Bus-/polkit-Schnittstelle.
- Keine GUI mit injizierbaren Shell-Argumenten.
- APT-Parallelität und Lock-Handling.
- Security-Update aus Debian.
- Paketupdate aus Eclipse.
- Signaturfehler.
- abgelaufener Index.
- Netzwerkfehler.
- unterbrochener Upgrade.
- Kernel-Neustartbedarf.
- Recovery/Sanctuary-Hinweis.

Akzeptanz:

- GUI hat keine freie Root-Kommandofläche.
- Update wird als Transaktion mit Status/Fehlerbehandlung dargestellt.
- Releaseupgrade verlangt Preflight und Backup-Hinweis.
- Restore-/Kernel-Fallback bleibt verfügbar.

## Greeter, Login und Session

Vorbereiten:

- `orbit-greeterd` als Greeter.
- Kein konkurrierender Displaymanager.
- PAM/polkit sauber definieren.
- TTY/Recovery erhalten.
- Login nach Suspend.
- Benutzerwechsel.
- Abgelaufenes Passwort.
- Lock vor Suspend.
- Kein Remote-Input bei Lock.
- Keine StarSync-Eingabe während gesperrter Sitzung.

Akzeptanz:

- Mehrere Benutzer und Monitore.
- Autologin nur mit ausdrücklicher Konfiguration und Warnung.
- Unautorisierte D-Bus-/IPC-Aufrufe werden abgewiesen.
- Crash/Fallback zeigt Greeter oder Textlogin.

## Diensteinrichtung

| Dienst | Standard | Aktivierung | Eigentümer |
|---|---|---|---|
| NetworkManager | aktiv | Benötigt | Debian |
| BlueZ | aktiv | Gerät vorhanden | Debian |
| PipeWire/WirePlumber | aktiv | Sitzung | Debian |
| CUPS | on-demand | Drucker/Benutzerwunsch | Debian |
| SANE | on-demand | Scanner/Benutzerwunsch | Debian |
| fwupd | on-demand | Systemprüfung | Debian/Eclipse |
| chrony | aktiv | Systemzeit | Debian |
| SSH | aus | explizit | Debian |
| Samba | aus | explizit | Debian |
| StarSync | aus | erstes Paaring | Projekt |
| PinkPkg-Daemon | aktiviert für autorisierte Aktionen | Session | Projekt |

## Btrfs, Snapper und Sanctuary

- Snapshot-Abhängigkeit optional.
- Umfang `/`, `/home`, `/boot` und ESP eindeutig definieren.
- Kein behaupteter APT-Rollback.
- Snapshot nur als vorherige Kernel-/Konfigurationssicherung.
- Restore-Test ist Pflicht.

## Security-Abnahme

- Keine standardmäßig offenen Ports.
- `AppArmor status`.
- `polkit`-Aktionsliste.
- `systemd`-failed-units.
- `journal`-Einträge.
- Firewallstatus.
- Paketquelle und Keyring.
- Updateursprung.
- Secret-/Log-Redaktion.
- Security-Kontakt und Meldungsweg.
