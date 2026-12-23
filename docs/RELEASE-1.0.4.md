# PinkStarOS 1.0.4 · Stand und Prüfungen

Erschienen am 23. Dezember 2026. Grundlage ist Debian 13 „trixie“ für amd64.

## Neu gegenüber 1.0.3

- **Moritz Groove ist die Ausweichschrift.** Zeichen, die Moritz Beat, Code, Pulse und Rhythm nicht haben, kommen aus [Moritz Groove 1.1](https://github.com/MadeByMoritz/fonts/releases/tag/groove-v1.1): andere Schriften der Welt (darunter Kyrillisch, Griechisch, Arabisch, Hebräisch, Japanisch, Chinesisch, Koreanisch, Thai, Devanagari), Mathematik und Symbole. Das gilt für alle Programme von Orbit, für Fenstertitel, das Terminal Komet, den Installer, DayBreak und das Fenster von Sanctuary, über fontconfig auch für die übrigen Programme.
- **Zwölf neue Profilbilder.** Astronaut, Bär, Hund, Fuchs, Frosch, Koala, Löwe, Eule, Panda, Pinguin, Hase und Tiger, alle selbst gezeichnet. Ein neues Konto bekommt eines davon; die acht bisherigen bleiben wählbar.
- **Sicherheit: das Terminal.** In Komet und im eingebauten Terminal von MoritzEdit Neo konnte eine Datei, die jemand nur ansieht (`cat`, `curl`, `git log`), Text in die Befehlszeile schreiben und ausführen lassen. Behoben in Orbit 1.3.0 und MoritzEdit Neo 1.0.3. **Wer 1.0.0 bis 1.0.3 installiert hat, sollte aktualisieren**, siehe unten.
- **Korrekturen aus einem Fehlerlauf** über alle Projekte, siehe „Der Fehlerlauf“.

Die Versionen aller Bestandteile stehen in [Was drin ist](KOMPONENTEN.md). Neu sind Orbit 1.3.0, Kosmos 1.0.4, DayBreak 1.0.5, PinkPkg 1.1.3, Zenit 1.3.4, Sanctuary 1.4.3, MoritzEdit 0.3.5 und MoritzEdit Neo 1.0.3; Sputnik 1.2.0 ist unverändert.

### Von 1.0.0 bis 1.0.3 aktualisieren

Eine Neuinstallation ist nicht nötig:

```sh
sudo pinkpkg update && sudo pinkpkg upgrade
```

Danach einmal ab- und wieder anmelden. Wer von 1.0.0 bis 1.0.2 kommt und noch das blaue Bootmenü sieht: `sudo sputnik-grub-theme install`.

## Seit dem Erscheinen

Diese Änderungen kommen über `sudo pinkpkg update && sudo pinkpkg upgrade`; die ISO 1.0.4 selbst ist unverändert.

- **[Orbit 1.3.1](https://github.com/MadeByMoritz/orbit/releases/tag/v1.3.1), 23. Dezember 2026.** Komet behält seinen Prompt nach `su`, `sudo` und `bash` (der Haken dafür war seit Orbit 1.1 im Paket, wurde aber nie eingeschaltet; aufgefallen auf echter Hardware). Und der oben als offen genannte Fall „Rechner mit falscher Hardware-Uhr“ ist gelöst: `orbit-clock-rescue` stellt eine Uhr, die hinter den Zertifikaten aller Nameserver liegt, auf den Beginn des jüngsten Zertifikats vor; danach lösen Namen auf und der Zeitdienst holt die genaue Zeit. In einer virtuellen Maschine mit Hardware-Uhr im Jahr 2001 stimmte die Uhr 13 Sekunden nach dem Start. Ein frisch von dieser ISO installiertes System hat das erst nach dem ersten Update; ein Rechner mit leerer Uhrenbatterie braucht dafür einmal `sudo date -s "JJJJ-MM-TT HH:MM"`.
- **[StarSync 1.0.0](https://github.com/MadeByMoritz/StarSync/releases/tag/v1.0.0), 23. Dezember 2026.** StarSync lief zum ersten Mal auf einem echten Telefon, über Kabel und über Bluetooth. Neu: Die schwarze Entsperrseite (Android gibt sie an keine Kopie des Bildschirms) wird im Fenster erklärt, die PIN lässt sich auf der Tastatur des Rechners tippen; die Knöpfe unter dem Bild stehen in einer Reihe.
- **Entschieden:** Das fertig gebaute ZFS-Modul bleibt auf der ISO (siehe „Lizenzen auf dem Medium“).

## Die ISO

| | |
|---|---|
| Datei | `PinkStarOS-1.0.4-amd64.iso` |
| Größe | 1.921.693.696 Byte (1,79 GiB) |
| SHA-256 | `3456bc1b9ef55a213277088389cde086ed05bd6b8a3f4f443456f117955ccd65` |
| Gebaut aus | [Kosmos 1.0.4](https://github.com/MadeByMoritz/Kosmos/releases/tag/v1.0.4), Commit `69d34f8` |

Die ISO enthält das Grundsystem von Debian, die Pakete aller Programme, die der Installer anbietet, und die Pakete von PinkStarOS in den Versionen aus [Was drin ist](KOMPONENTEN.md). Sie ist nicht signiert; die Prüfsumme steht im Release neben der Datei.

## Der Fehlerlauf

In der Nacht zum 23. Dezember wurde PinkStarOS 1.0.3 in virtuellen Maschinen mit wechselnder Hardware gezielt an die Grenzen gebracht: mehrere Platten und Grafikkarten, alte Reste auf den Platten (Software-RAID, LVM, LUKS, ZFS), volle Laufwerke, abgebrochene Abläufe, beendete Dienste, überlange und kaputte Eingaben, Dateinamen ohne gültiges UTF-8, dazu eine Durchsicht der Rechte (polkit, Dienste) und aller Lizenzangaben. Ergebnis: 36 Befunde, davon 23 behoben, einer ein Fehlalarm, 12 offen.

### Behoben

| Projekt | Was |
|---|---|
| Orbit, MoritzEdit Neo | Terminal: angezeigter Text konnte als Eingabe ausgeführt werden (kritisch) |
| Orbit, MoritzEdit Neo | Ein Fenstertitel über rund 4000 Byte beendete das Programm, im Terminal samt Inhalt |
| Orbit | In Netzen ohne IPv6 wurde die Uhr nie gestellt |
| Orbit | Endete das Sperrprogramm, blieb der Bildschirm für immer schwarz gesperrt; es wird jetzt neu gestartet |
| Orbit | Endete die Sitzung unerwartet, lief ihr Rest weiter und die nächste Anmeldung kam ohne Leiste |
| Orbit | Eine Benachrichtigung mit erfundener Bildgröße oder mit 500 kB Text beendete den Benachrichtigungsdienst oder blähte ihn auf |
| Orbit | Umschalt+Druck mit einem Klick ohne Ziehen speicherte ein Bild von 1×1 Pixel |
| Orbit, MoritzEdit, MoritzEdit Neo, Zenit | Datei- und Argumentnamen ohne gültiges UTF-8 beendeten die Programme |
| Kosmos | Eine Platte mit altem Software-RAID ließ sich nicht als Ziel wählen („Wird gerade benutzt“) |
| Kosmos | Ein zweiter Versuch nach einem Fehler scheiterte ohne verständliche Meldung; zwei falsche Hinweise in der Oberfläche |
| Zenit | Die Zuordnung der Kernelmodule zu Paketen fand auf Debian 13 nie etwas |
| MoritzEdit | Speichern auf einem vollen Laufwerk zerstörte die Datei |
| MoritzEdit, MoritzEdit Neo | `/dev/zero` oder eine Pipe zu öffnen füllte den Speicher oder blieb hängen |
| Sanctuary | Ein Wiederherstellungspunkt ohne Archiv legte Liste und Anlegen aller Punkte lahm; abgebrochene Läufe ließen ihre Reste liegen |
| mehrere | fehlende Lizenzvermerke in Skripten, ein fehlender Lizenztext in Kosmos |

Zur Uhr: Die Zeitquellen von PinkStarOS nannten `nts.moritzlabs.de` (gesicherte Zeit) und `1.ntp.moritzlabs.de` in zwei Zeilen; beide Namen führen zum selben Rechner. Der Zeitdienst nutzt eine Adresse nur einmal: Die einfache Zeile bekam die IPv4-Adresse, der gesicherten Quelle blieb nur IPv6, und in einem Netz ohne IPv6 wurde die Uhr nie gestellt. Die Zeile für `1.ntp.moritzlabs.de` ist entfernt; es bleiben `nts.moritzlabs.de` und `2.ntp.moritzlabs.de`.

### Offen

| Schwere | Was |
|---|---|
| hoch | Rechner mit falscher Hardware-Uhr (leere Uhrenbatterie): Die Namensauflösung über TLS und die gesicherte Zeit brauchen beide eine ungefähr richtige Uhr, also geht keines von beiden. Abhilfe von Hand: `sudo date -s "2026-12-23 12:00"`, danach stellt sich die Uhr selbst. |
| mittel | Eine zweite Grafikkarte wird nicht angesteuert; Bildschirme daran bleiben dunkel. |
| mittel | Nach einem gescheiterten Installationsversuch müssen die Passwörter neu eingegeben werden; der Installer sagt das jetzt, behält sie aber nicht. |
| mittel | DayBreak, der Installer, der Bootsplash und das Fenster von Sanctuary enden bei einem Argument ohne gültiges UTF-8 mit einer Fehlermeldung statt einem Hinweis. |
| niedrig bis mittel | Alt+F4 und Alt+Tab sind nicht belegt (Schließen: Super+Q). |
| niedrig bis mittel | Netzwerkeinstellungen ändert jeder angemeldete Nutzer ohne Passwort. |
| niedrig bis mittel | Das Mausrad über einem Schieberegler verstellt ihn beim Scrollen der Seite. |
| niedrig bis mittel | `mzed` überschreibt beim Speichern ohne Rückfrage, wenn die Datei inzwischen von außen geändert wurde. |
| niedrig | Englische Texte an einzelnen Stellen der deutschen Oberfläche (Zenit, Fehler des Installationsdienstes, Zeitzonenliste). |
| niedrig | Nach dem Verkleinern der Auflösung ragen Fenster über den Rand; die Uhr der Leiste ist bei 640 Pixel Breite abgeschnitten und folgt einer Zeitumstellung erst zur nächsten Minute. |
| niedrig | `/etc/os-release` nennt keine Versionsnummer; „Über PinkStarOS“ zeigt nur den Namen und die Version von Orbit. |
| Lizenzfrage | Das fertig gebaute ZFS-Modul auf der ISO, siehe „Lizenzen auf dem Medium“. |

## Was geprüft wurde

Alles Folgende lief am 23. Dezember 2026 mit genau dieser ISO und den veröffentlichten Paketen.

### Die Projekte

Für jedes Projekt: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, alle Tests, mit der festgelegten Rust-Version 1.100.1 in Debian 13. Die Pakete wurden mit lintian geprüft; es meldet für keines der Pakete auf der ISO einen Fehler.

| Projekt | Tests | Dazu |
|---|---|---|
| Orbit 1.3.0 | 1975 | Aktualisierung von 1.2.0 auf einem installierten PinkStarOS 1.0.3: Moritz Groove für Japanisch, Arabisch, Thai und andere in Komet, Fenstertiteln und Leiste; neues Profilbild am Anmeldebildschirm; Uhr nach der Aktualisierung gestellt |
| MoritzEdit Neo 1.0.3 | 499 | |
| Kosmos 1.0.4 | 86 | die Installationen unten |
| Zenit 1.3.4 | 51 | |
| MoritzEdit 0.3.5 | 47 | fünf davon neu |
| Sanctuary 1.4.3 | 27 | Start des Fensters in einer Orbit-Sitzung; Recovery-ISO unter QEMU gestartet |
| StarSync 0.3.0 | 19 | siehe „StarSync“ |
| PinkPkg 1.1.3 | 17 | die 82 Fälle von `tests/cli_test.py` |
| Sputnik 1.2.0 | 15 | unverändert seit dem 21.12. |
| DayBreak 1.0.5 | 6 | Start in einer Orbit-Sitzung |

### Installation in virtuellen Maschinen

`tests/install_test.py` aus Kosmos installiert mit der ISO in eine virtuelle Maschine (QEMU/KVM), startet das Ergebnis von den eigenen Laufwerken und prüft es über SSH: Name des Systems, Sprache, Tastatur, Dateisystem, fehlgeschlagene Dienste, Paketzustand, Bootmenü samt dem Design von Sputnik (auch nach einem erneuten `update-grub`), bei Spiegeln der Start von jedem Laufwerk allein und der Tausch eines Laufwerks.

| Fall | Was installiert wurde | Installation | Danach geprüft | Ergebnis |
|---|---|---|---|---|
| `ext4-uefi` | ext4, UEFI mit Secure Boot, Server | 46 s | Start | bestanden |
| `ext4-bios` | ext4, BIOS, Server, Auslagerungsdatei | 43 s | Start | bestanden |
| `btrfs-uefi` | Btrfs, UEFI, Server | 70 s | Start | bestanden |
| `luks-uefi` | ext4 in LUKS2, UEFI mit Secure Boot, Server | 45 s | Start | bestanden |
| `zfs-uefi` | ZFS-Spiegel aus 2 Laufwerken, UEFI, Server | 58 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-bios` | ZFS-Spiegel aus 2 Laufwerken, BIOS, Server | 57 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-crypt` | ZFS-Spiegel, verschlüsselt, UEFI, Server | 58 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-raid10` | ZFS RAID 10 aus 4 Laufwerken, UEFI, Server | 58 s | Start, Start ohne das erste Laufwerk | bestanden |
| `zfs-raidz1` | ZFS RAIDZ1 aus 3 Laufwerken, BIOS, Server | 59 s | Start, Start ohne das erste Laufwerk | bestanden |
| `beside` | ext4 im freien Platz neben einem anderen System, UEFI mit Secure Boot | 32 s | Start | bestanden |
| `manual` | eigene Partitionen, vorhandenes /home bleibt, UEFI | 32 s | Start | bestanden |
| `old-raid` | ext4 auf einer Platte, auf der noch ein altes Software-RAID liegt, UEFI, Server (neuer Fall) | 31 s | das Medium startet das alte Array nicht, Start | bestanden |
| `desktop` | Desktop mit Orbit auf ZFS-Spiegel, Firefox, Chromium, LibreOffice, Thunderbird, VLC, GIMP, Drucken, MoritzEdit Neo, Werkzeuge | 152 s | Start, Start ohne das erste Laufwerk | bestanden |

### Vom USB-Stick, als Abbild und über Ventoy

- Als Abbild geschrieben (in QEMU als USB-Laufwerk angehängt): zwei Installationen, mit UEFI und mit BIOS, bei denen der Installer alle Dateien vom Stick liest und prüft. Beide bestanden.
- Über Ventoy 1.1.19 (Stick-Abbild mit Ventoy, die ISO als Datei darauf): zwei grafische Installationen, mit BIOS und mit UEFI, von der ersten Seite bis „PinkStarOS ist installiert“.

### Grafische Installation von Hand, danach das Bootmenü

Der grafische Installer wurde in der virtuellen Maschine mit Maus und Tastatur von der ersten Seite bis „PinkStarOS ist installiert“ bedient: viermal, von der ISO und vom Ventoy-Stick, jeweils mit BIOS und UEFI. Danach startete jede Maschine von ihrer eigenen Platte; vom Bootmenü und vom Anmeldebildschirm wurde ein Bildschirmfoto gemacht. Alle vier zeigen das Menü von Sputnik mit Stern, den Moritz Fonts und deutschen Hinweisen, danach den Anmeldebildschirm von Orbit mit einem der neuen Profilbilder. Die virtuelle Soundkarte nahm währenddessen auf: Der Installer gibt keinen Ton von sich.

Auf der Tastaturseite wurde zusätzlich die Belegung Arabisch gewählt und ins Probefeld getippt: Die Zeichen erscheinen, verbunden und von rechts nach links, aus Moritz Groove. Mit der Belegung Japanisch liefern die Tasten lateinische Buchstaben, siehe „Bekannte Grenzen“.

Mit Secure Boot (Fall `ext4-uefi`) erscheint das Menü ebenfalls, aber mit GRUBs eingebauter Schrift, siehe „Bekannte Grenzen“.

### Aktualisierung von 1.0.3

Ein frisch installiertes PinkStarOS 1.0.3 (Desktop, ext4, UEFI) wurde mit `sudo pinkpkg update && sudo pinkpkg upgrade` aus den Releases auf GitHub aktualisiert. Danach waren alle Pakete auf dem Stand von 1.0.4, kein Dienst war fehlgeschlagen, die Uhr war gestellt (vorher nicht: die Maschine hat kein IPv6), fontconfig wählte für Japanisch Moritz Groove. Nach einem Neustart zeigte der Anmeldebildschirm das neue Profilbild, die Anmeldung gelang, die Sitzung lief ohne Fehlermeldung im Protokoll.

### Der installierte Desktop

In einer virtuellen Maschine installiert (Desktop, ext4, UEFI), danach am Anmeldebildschirm mit Maus und Tastatur angemeldet:

- Der Anmeldebildschirm zeigt für das neue Konto eines der neuen Profilbilder.
- Die Sitzung läuft: Compositor, Leiste, Benachrichtigungsdienst, Kryorbit. DayBreak 1.0.5 öffnet sich bei der ersten Anmeldung.
- Der Ton „Willkommen“ wurde nach der Anmeldung erzeugt, „Auslöser“ nach dem ersten Bildschirmfoto.
- `starsnip --screen` nimmt auf und zeigt das Ergebnis; die Druck-Taste legt ein weiteres Bild ab.
- Komet, die Einstellungen und MoritzEdit Neo starten. `zenit diagnose` ordnet Kernelmodule ihren Paketen zu, `pinkpkg catalog` nennt alle Projekte mit den neuen Versionen, `mzed --version` antwortet.
- 41 Schnitte sind installiert: 35 der Moritz Fonts und 6 von Moritz Groove.
- Die Sicherheitskorrektur am Terminal wurde auf einem zweiten frisch installierten System nachgestellt (nach Erscheinen dieser Version): Eine Datei mit der Abfrage, die in 1.0.3 einen Befehl ausführen ließ, wurde in Komet 1.3.0 und im eingebauten Terminal von MoritzEdit Neo 1.0.3 mit `cat` angezeigt. In beiden wird nichts ausgeführt.
- Kein Dienst ist fehlgeschlagen, das System fährt sauber herunter.

## StarSync

[StarSync 0.3.0](https://github.com/MadeByMoritz/StarSync/releases/tag/v0.3.0) ist nicht auf der ISO; `sudo pinkpkg install starsync` installiert es. Es verbindet ein Android-Gerät (ab Android 10) über USB oder Bluetooth: Benachrichtigungen in beide Richtungen, gemeinsame Zwischenablage, Dateien in beide Richtungen, Gerät klingeln lassen, Medientasten, Akkustand, und über USB der Bildschirm des Geräts als Fenster mit Ton, Maus und Tastatur. Für den Bildschirm braucht das Gerät nur USB-Debugging.

Geprüft mit emulierten Geräten (Android 10 bis 15) über die USB-Strecke: Koppeln, Benachrichtigungen, Zwischenablage, Dateien, Klingeln, Bildschirm mit Bedienung auf allen Versionen, Ton ab Android 11. Auf einem installierten PinkStarOS 1.0.3 mit Orbit 1.3.0: Installation über PinkPkg, Start mit der Sitzung, Benachrichtigungen des Geräts auf dem Desktop, das Fenster mit dem Bildschirm, Steuerung eines Medienprogramms vom Gerät aus.

**Nicht geprüft:** ein echtes Telefon, Bluetooth über echten Funk (nur gegen einen nachgebauten BlueZ-Dienst), Anrufe, der Ton aus echten Lautsprechern.

## Was nicht geprüft ist

- **Echte Hardware.** Diese ISO wurde nur in virtuellen Maschinen installiert. Version 1.0.2 wurde einmal auf einem echten Rechner installiert. Grafikkarten von NVIDIA, WLAN, Bluetooth, Akku, Standby, Drucker und externe Bildschirme sind mit dieser Version nicht durchgetestet.
- **Töne mit den Ohren.** Dass alle Klänge in einer Tonart stehen und wann sie gespielt werden, ist mit Tests belegt. Gehört hat sie in dieser Version noch niemand.
- **Der ISO-Modus von Rufus.** Geprüft sind das Schreiben als Abbild und Ventoy.
- **Kryorbit auf einem echten System:** Neuanmeldung nach der Umstellung, Programme mit eigenem Profil, ein echtes Flatpak.
- **Die ARM-Programme und der Windows-Installer von mzed** wurden gebaut, aber nicht ausgeführt.

## Bekannte Grenzen

- Secure Boot geht mit ext4 und Btrfs, nicht mit ZFS.
- Mit Secure Boot zeigt das Bootmenü das Design von Sputnik, aber GRUBs eingebaute Schrift statt der Moritz Fonts: Der signierte GRUB von Debian lädt keine eigenen Schriften.
- Die Einträge des Bootmenüs („Advanced options for PinkStarOS“) sind englisch, auch auf einem deutschen System: Debians deutsche Übersetzung von GRUB enthält diese Texte nicht. Die Hinweise von Sputnik darunter sind deutsch.
- Japanisch, Chinesisch und Koreanisch werden dargestellt, lassen sich aber nicht eingeben: Eine Eingabemethode bringt PinkStarOS nicht mit. Mit der Tastaturbelegung „Japanisch“ liefern die Tasten deshalb lateinische Buchstaben, im Installer wie im System.
- Es gibt kein Live-System: Das Medium startet nur den Installer.
- Es gibt kein eigenes Windows-Programm zum Beschreiben des Sticks.
- PinkStarOS hat keine eigene Paketquelle. Die eigenen Pakete kommen über PinkPkg aus den Releases auf GitHub, die von Debian aus den Quellen von Debian.
- Nach einer Aktualisierung von StarSync läuft der alte Dienst bis zur nächsten Anmeldung weiter.

## Lizenzen auf dem Medium

Die Pakete von Debian stehen unter ihren eigenen Lizenzen, jeweils in `/usr/share/doc/PAKET/copyright`. Die Lizenzangaben aller Projekte wurden im Fehlerlauf erneut durchgesehen: Jede Quelldatei der Projekte oben trägt den Vermerk der Moritz Open License, jedes Paket bringt die Lizenztexte der eingebundenen Rust-Bibliotheken mit. Offen sind die Bau-Skripte von Moritz Groove im Repository der Schriften; die fertigen Schriftdateien betrifft das nicht. Zwei Punkte sind vor einer öffentlichen Verbreitung der ISO zu bedenken:

- **ZFS.** ZFS steht unter der CDDL, der Linux-Kernel unter der GPL-2.0. Debian liefert das Modul deshalb nur als Quelltext. Die ISO enthält es zusätzlich fertig gebaut, damit eine Installation ohne Netz auf ZFS möglich ist. Ob das zulässig ist, ist umstritten.
- **Firmware.** Die ISO enthält Firmware aus Debians Bereich `non-free-firmware` (Grafik, WLAN, Netzwerk, Mikrocode). Sie darf weitergegeben, aber nicht verändert werden.

Name, Logo und die übrigen Kennzeichen von PinkStarOS gehören nicht zur freien Nutzung nach der [Moritz Open License](../LICENSE): Wer die ISO verändert weitergibt, ersetzt sie.
