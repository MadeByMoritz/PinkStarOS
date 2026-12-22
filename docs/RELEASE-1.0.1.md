# PinkStarOS 1.0.1 · Stand und Prüfungen

Erschienen am 22. Dezember 2026, am selben Tag wie 1.0.0. Grundlage ist Debian 13 „trixie“ für amd64.

## Neu gegenüber 1.0.0

Alle Änderungen stecken im Installer, [Kosmos 1.0.1](https://github.com/MadeByMoritz/Kosmos/releases/tag/v1.0.1). Die übrigen Pakete sind dieselben wie in 1.0.0.

- **Musik beim Installieren.** Ein leiser Chiptune von zehn Minuten Länge in D-Dur, der Tonart der Systemtöne von Orbit. Kosmos erzeugt ihn selbst, eine Audiodatei gibt es nicht. Der Haken dafür steht auf der ersten Seite; der Knopf „Musik“ während der Installation (in der Textoberfläche die Taste M) schaltet ihn ab und an.
- **Die Seiten während der Installation** beschreiben die Projekte sachlich statt in der Ich-Form.
- **Ein beschädigtes Medium wird beim Namen genannt.** Scheitert die Prüfung der Dateien auf dem Stick, sagt der Installer, was das bedeutet und was hilft, statt nur die Dateiliste zu zeigen. Anlass war ein Ventoy-Stick, auf dem die ISO nicht vollständig angekommen war.
- **Ventoy.** Über Ventoy gestartet, bot 1.0.0 den Stick selbst als Ziel der Installation an; wer ihn wählte, hätte das Medium gelöscht, von dem gerade installiert wird. Der Stick ist jetzt gesperrt wie ein als Abbild geschriebener. Die Installation vom Ventoy-Stick ist geprüft.

## Die ISO

| | |
|---|---|
| Datei | `PinkStarOS-amd64.iso` |
| Größe | 1.902.256.128 Byte (1,77 GiB) |
| SHA-256 | `651f5fbc5b01f03989fd0007f35b794ed6af40f901db0a47fc68d853383e507a` |
| Gebaut aus | [Kosmos 1.0.1](https://github.com/MadeByMoritz/Kosmos/releases/tag/v1.0.1), Commit `3cd24c1` |

Die ISO enthält das Grundsystem von Debian, die Pakete aller Programme, die der Installer anbietet, und die Pakete von PinkStarOS in den Versionen aus [Was drin ist](KOMPONENTEN.md). Sie ist nicht signiert; die Prüfsumme steht im Release neben der Datei.

## Was geprüft wurde

Alles Folgende lief am 22. Dezember 2026 mit genau dieser ISO und den veröffentlichten Paketen. Die Prüfungen der einzelnen Projekte stammen vom Morgen desselben Tages; neu gelaufen ist dort nur Kosmos.

### Die Projekte

Für jedes Projekt: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, alle Tests, mit der festgelegten Rust-Version 1.100.1 in Debian 13. Die Pakete wurden mit lintian geprüft; es meldet für keines einen Fehler.

| Projekt | Tests | Dazu |
|---|---|---|
| Orbit 1.2.0 | 1961 | `cargo deny`, Installation aller 26 Pakete in einem frischen Debian 13, Starsnip in einer Sitzung ohne Bildschirm auf Deutsch und Englisch, sechs der sonst ausgeklammerten Kryorbit-Tests auf einem abgeschotteten Sitzungsbus (Übernahme aus GNOME Keyring, Trennung der Programme, Portal, Freigaben, libsecret) |
| Kosmos 1.0.1 | 89 | die Installationen unten; die Musik: Länge, Tonart, Lautstärke, immer gleich, fängt von vorn an |
| MoritzEdit Neo 1.0.2 | 494 | Start in einer Orbit-Sitzung |
| Zenit 1.3.3 | 49 | |
| MoritzEdit 0.3.4 | 42 | vier davon neu: mzed auf einem eigenen Terminal bei SIGTERM, SIGHUP und verschwundenem Terminal |
| Sanctuary 1.4.1 | 25 | Wiederherstellungspunkte in einem echten Debian 13 von Anfang bis Ende, siehe unten; Recovery-ISO unter QEMU gestartet |
| PinkPkg 1.1.2 | 17 | die 79 Fälle von `tests/cli_test.py` |
| Sputnik 1.2.0 | 15 | unverändert seit dem 21.12. |
| DayBreak 1.0.4 | 6 | Vorschau in einer Orbit-Sitzung |

### Installation in virtuellen Maschinen

`tests/install_test.py` aus Kosmos installiert mit der ISO in eine virtuelle Maschine (QEMU/KVM), startet das Ergebnis von den eigenen Laufwerken und prüft es über SSH: Name des Systems, Sprache, Tastatur, Dateisystem, fehlgeschlagene Dienste, Paketzustand, Bootmenü, bei Spiegeln der Start von jedem Laufwerk allein und der Tausch eines Laufwerks.

| Fall | Was installiert wurde | Installation | Danach geprüft | Ergebnis |
|---|---|---|---|---|
| `ext4-uefi` | ext4, UEFI mit Secure Boot, Server | 36 s | Start | bestanden |
| `ext4-bios` | ext4, BIOS, Server, Auslagerungsdatei | 33 s | Start | bestanden |
| `btrfs-uefi` | Btrfs, UEFI, Server | 53 s | Start | bestanden |
| `luks-uefi` | ext4 in LUKS2, UEFI mit Secure Boot, Server | 46 s | Start | bestanden |
| `zfs-uefi` | ZFS-Spiegel aus 2 Laufwerken, UEFI, Server | 56 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-bios` | ZFS-Spiegel aus 2 Laufwerken, BIOS, Server | 56 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-crypt` | ZFS-Spiegel, verschlüsselt, UEFI, Server | 57 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-raid10` | ZFS RAID 10 aus 4 Laufwerken, UEFI, Server | 57 s | Start, Start ohne das erste Laufwerk | bestanden |
| `zfs-raidz1` | ZFS RAIDZ1 aus 3 Laufwerken, BIOS, Server | 56 s | Start, Start ohne das erste Laufwerk | bestanden |
| `beside` | ext4 im freien Platz neben einem anderen System, UEFI mit Secure Boot | 32 s | Start | bestanden |
| `manual` | eigene Partitionen, vorhandenes /home bleibt, UEFI | 32 s | Start | bestanden |
| `desktop` | Desktop mit Orbit auf ZFS-Spiegel, Firefox, Chromium, LibreOffice, Thunderbird, VLC, GIMP, Drucken, MoritzEdit Neo, Werkzeuge | 152 s | Start, Start ohne das erste Laufwerk | bestanden |

### Vom USB-Stick, als Abbild und über Ventoy

- Als Abbild geschrieben (in QEMU als USB-Laufwerk angehängt): zwei Installationen, mit UEFI und mit BIOS, bei denen der Installer alle Dateien vom Stick liest und prüft. Beide bestanden.
- Über Ventoy 1.1.19 (Stick-Abbild mit Ventoy, die ISO als Datei darauf): zwei grafische Installationen, mit BIOS und mit UEFI, von der ersten Seite bis „PinkStarOS ist installiert“. Mit einem beschreibbaren Stick steht der Stick in der Laufwerksliste als „Von diesem Laufwerk läuft der Installer“ und lässt sich nicht wählen.

### Grafische Installation von Hand, mit Ton

Der grafische Installer wurde in der virtuellen Maschine mit Maus und Tastatur von der ersten Seite bis „PinkStarOS ist installiert“ bedient, während die virtuelle Soundkarte in eine Datei aufnahm: viermal, von der ISO und vom Ventoy-Stick, jeweils mit BIOS und UEFI. Jedes Mal dasselbe Bild: Stille vor der Installation, Musik währenddessen, Stille nach „Musik“ aus, Musik nach erneutem Einschalten, Stille nach dem Ende.

### Der installierte Desktop

In einer virtuellen Maschine installiert (Desktop, ext4, UEFI), danach am Anmeldebildschirm mit Maus und Tastatur angemeldet:

- Die Sitzung läuft: Compositor, Leiste, Benachrichtigungsdienst, Kryorbit. DayBreak öffnet sich bei der ersten Anmeldung.
- Der Ton „Willkommen“ wurde nach der Anmeldung erzeugt, „Auslöser“ nach dem ersten Bildschirmfoto.
- `starsnip --screen` nimmt auf und zeigt das Ergebnis; die Druck-Taste legt ein weiteres Bild ab.
- Komet, die Einstellungen und MoritzEdit Neo starten. `zenit diagnose`, `pinkpkg catalog` und `mzed --version` antworten.
- 35 Schnitte der Moritz Fonts sind installiert; `sans` ist Moritz Beat, `monospace` Moritz Code, `serif` Moritz Rhythm.
- Kein Dienst ist fehlgeschlagen, das System fährt sauber herunter.

### Wiederherstellungspunkte

In einem Debian 13 unter QEMU: Punkt anlegen, Punkt durch APT (einer pro Tag), täglicher Punkt, falsche Namen abgelehnt, Wiederherstellung vorgemerkt, APT währenddessen gesperrt, abgebrochen, neu vorgemerkt, Neustart. Danach waren die später angelegten Dateien und Pakete verschwunden und das System lief.

## Was nicht geprüft ist

- **Echte Hardware.** Diese ISO wurde nur in virtuellen Maschinen installiert. Orbit läuft im Alltag auf einem Laptop, die Installation von diesem Medium auf einem echten Rechner steht aus. Grafikkarten von NVIDIA, WLAN, Bluetooth, Akku, Standby, Drucker und externe Bildschirme sind mit dieser Version nicht durchgetestet.
- **Töne mit den Ohren.** Dass alle Klänge in einer Tonart stehen und wann sie gespielt werden, ist mit Tests belegt. Gehört hat sie in dieser Version noch niemand.
- **Der ISO-Modus von Rufus.** Geprüft sind das Schreiben als Abbild und Ventoy.
- **Die Musik auf echter Hardware.** In der virtuellen Maschine kommt sie aus der Soundkarte. Ob jede echte Soundkarte ohne Zutun klingt, ist offen; bleibt sie stumm, läuft die Installation trotzdem.
- **Kryorbit auf einem echten System:** Neuanmeldung nach der Umstellung, Programme mit eigenem Profil, ein echtes Flatpak. Zwei Tests brauchen den Dienst für Zugangsdaten von systemd und liefen hier nicht, einer braucht Google Chrome.
- **Die ARM-Programme und der Windows-Installer von mzed** wurden gebaut, aber nicht ausgeführt.

## Bekannte Grenzen

- Secure Boot geht mit ext4 und Btrfs, nicht mit ZFS.
- Es gibt kein Live-System: Das Medium startet nur den Installer.
- Es gibt kein eigenes Windows-Programm zum Beschreiben des Sticks.
- PinkStarOS hat keine eigene Paketquelle. Die eigenen Pakete kommen über PinkPkg aus den Releases auf GitHub, die von Debian aus den Quellen von Debian.
- StarSync (Android) ist nicht enthalten.
- Im Protokoll eines frischen Systems stehen in einer virtuellen Maschine ohne IPv6 Meldungen des Zeitdienstes, der `nts.moritzlabs.de` über IPv6 nicht erreicht; die Zeit kommt dann über IPv4.

## Lizenzen auf dem Medium

Die Pakete von Debian stehen unter ihren eigenen Lizenzen, jeweils in `/usr/share/doc/PAKET/copyright`. Zwei Punkte sind vor einer öffentlichen Verbreitung der ISO zu bedenken:

- **ZFS.** ZFS steht unter der CDDL, der Linux-Kernel unter der GPL-2.0. Debian liefert das Modul deshalb nur als Quelltext. Die ISO enthält es zusätzlich fertig gebaut, damit eine Installation ohne Netz auf ZFS möglich ist. Ob das zulässig ist, ist umstritten.
- **Firmware.** Die ISO enthält Firmware aus Debians Bereich `non-free-firmware` (Grafik, WLAN, Netzwerk, Mikrocode). Sie darf weitergegeben, aber nicht verändert werden.

Name, Logo und die übrigen Kennzeichen von PinkStarOS gehören nicht zur freien Nutzung nach der [Moritz Open License](../LICENSE): Wer die ISO verändert weitergibt, ersetzt sie.
