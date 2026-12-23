# PinkStarOS 1.1.0 · Stand und Prüfungen

Erschienen am 23. Dezember 2026. Grundlage ist Debian 13 „trixie“ für amd64.

## Neu gegenüber 1.0.4

1.1 macht aus den einzelnen Programmen mehr ein Ganzes: Das Telefon, die Updates und die Aufnahme des Bildschirms sind dort, wo man sie sucht, statt in eigenen Fenstern.

### Desktop

- **Fenster wechseln mit Alt+Tab.** Alt halten, mit Tab durch die Fenster gehen, loslassen. Die Mitte des Bildschirms zeigt dabei die Fenster mit Symbol und Titel. Alt+F4 schließt das aktive Fenster.
- **Updates im Desktop.** Die Leiste zeigt ein Zeichen, wenn Updates bereitstehen. Die Einstellungen haben die neue Seite „Aktualisierung“: was von PinkStarOS und was von Debian bereitsteht, suchen und einspielen. Die Listen holt das System von selbst, kurz nach dem Start und danach dreimal am Tag; eingespielt wird nur auf Wunsch.
- **Emoji und Sonderzeichen: Super+Punkt.** Eine Auswahl über dem Desktop mit 1906 Emoji und 317 Sonderzeichen (Satzzeichen, Pfeile, Mathematik, Währungen, Buchstaben). Tippen sucht in deutschen und englischen Namen, Eingabe tippt das Zeichen ins Fenster davor, in jedem Programm und bei jeder Tastaturbelegung. Mit Umschalt sammelt sie mehrere, Strg+C kopiert. Hauttöne und zuletzt Benutztes bleiben erhalten.
- **Bildschirm als Video aufnehmen.** Starsnip fragt jetzt nach Bild oder Video und beim Video nach dem Ton (ohne, Rechner, Mikrofon, beides). Aufgenommen wird ein Bereich, ein Fenster oder der Bildschirm, als MP4 nach `Videos/Bildschirmaufnahmen`. Super+Umschalt+R startet und beendet eine Aufnahme auch ohne Starsnip; das Zeichen für das Teilen in der Leiste beendet sie ebenfalls.
- **Versionsnummer sichtbar.** Das System nennt sich „PinkStarOS 1.1.0“: in den Einstellungen unter „Über“, in `/etc/os-release`, bei `hostnamectl`.

### Telefon

- **StarSync ist bei der Installation vorausgewählt** und liegt auf der ISO. Bisher musste es nachinstalliert werden.
- **In der Leiste:** Solange ein Telefon verbunden ist, zeigt die Leiste ein Zeichen dafür; sein Menü öffnet den Bildschirm des Telefons, schickt eine Datei oder lässt es klingeln.
- **„Ans Telefon senden“** steht im Dateimanager im Menü einer Datei, in Starsnip unter dem Bildschirmfoto und in der Benachrichtigung nach einer Bildschirmaufnahme.
- **Nach einem Update** übernimmt der neue Dienst von selbst; eine Neuanmeldung ist dafür nicht mehr nötig.

### System

- **Bildschirme an einer zweiten Grafikkarte.** Bisher blieb ein Bildschirm dunkel, der an einer zweiten Karte hing (bei vielen Laptops die HDMI-Buchse, manche Docks). Jetzt zeigt er den Desktop. Siehe „Was nicht geprüft ist“.
- **PinkStarOS ausprobieren, ohne zu installieren.** Neben der ISO zum Installieren gibt es ein zweites, größeres Abbild, das den fertigen Desktop auch direkt vom Stick startet. Siehe „Die Abbilder“.

Die Versionen aller Bestandteile stehen in [Was drin ist](KOMPONENTEN.md). Neu sind Orbit 1.4.1, Kosmos 1.1.0, PinkPkg 1.2.0, Zenit 1.3.5 und StarSync 1.1.0.

### Von 1.0.x aktualisieren

Eine Neuinstallation ist nicht nötig:

```sh
sudo pinkpkg update && sudo pinkpkg upgrade
```

Danach einmal ab- und wieder anmelden. Das bringt alle Programme auf den Stand von 1.1, und das System nennt sich danach PinkStarOS 1.1.0. Nur StarSync kommt so nicht von selbst dazu, wenn es noch nicht installiert ist: `sudo pinkpkg install starsync`.

## Die Abbilder

| | Installieren | Ausprobieren und installieren |
|---|---|---|
| Datei | `PinkStarOS-1.1.0-amd64.iso` | `PinkStarOS-1.1.0-live-amd64.iso` |
| Größe | 1.934.063.616 Byte | 2.781.712.384 Byte |
| SHA-256 | `3c52257ebd9806ad941659a72996f16629af339c7d42e79dd7e1807603b55c85` | `5d1af00d6d27a0592a5429e677f097952876295668bd358bfce9bb5981513aab` |
| Im Release | eine Datei | zwei Teile, `.part1` und `.part2` |

Gebaut aus [Kosmos 1.1.0](https://github.com/MadeByMoritz/Kosmos/releases/tag/v1.1.0), Commit `6f4c14a`.

Beide enthalten das Grundsystem von Debian, die Pakete aller Programme, die der Installer anbietet, und die Pakete von PinkStarOS. Das zweite enthält zusätzlich den fertig eingerichteten Desktop (rund 850 MB) und bietet im Startmenü „PinkStarOS ausprobieren, ohne zu installieren“, auf Deutsch und auf Englisch. Das System läuft dann im Arbeitsspeicher, verändert nichts am Rechner und ist nach dem Ausschalten wieder weg; „PinkStarOS installieren“ im Startmenü startet von dort denselben Installer. Der Benutzer heißt `pinkstar`, sein Passwort ebenso, `sudo` fragt nicht danach. Gedacht ist es für Rechner mit mindestens 4 GB Arbeitsspeicher.

Zwei Abbilder, weil eine Datei in einem Release höchstens 2 GiB groß sein darf und der Desktop neben den Paketen nicht mehr hineinpasst. Das zweite liegt deshalb in zwei Teilen im Release und wird so zusammengefügt:

```sh
cat PinkStarOS-1.1.0-live-amd64.iso.part1 PinkStarOS-1.1.0-live-amd64.iso.part2 > PinkStarOS-1.1.0-live-amd64.iso
sha256sum -c PinkStarOS-1.1.0-live-amd64.iso.sha256
```

Unter Windows: `copy /b PinkStarOS-1.1.0-live-amd64.iso.part1 + PinkStarOS-1.1.0-live-amd64.iso.part2 PinkStarOS-1.1.0-live-amd64.iso`.

Die Abbilder sind nicht signiert; die Prüfsummen schützen vor Übertragungsfehlern.

## Was geprüft wurde

Alles Folgende lief am 23. Dezember 2026 mit genau diesen Abbildern und den veröffentlichten Paketen; wo ein früherer Stand benutzt wurde, steht es dabei.

### Die Projekte

Für jedes geänderte Projekt: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, alle Tests, mit Rust 1.100.1 in Debian 13. Die Pakete wurden mit lintian geprüft; es meldet für keines einen Fehler.

| Projekt | Tests | Dazu |
|---|---|---|
| Orbit 1.4.1 | 2014 | neue Tests für den Fensterwechsler mit einzeln gedrückten Tasten, für getippten Text, für die Tastatur nach einem Klick auf eine Auswahl über dem Desktop, für die Bereichswahl ohne Foto |
| Kosmos 1.1.0 | 87 | die Installationen unten |
| Zenit 1.3.5 | 51 | |
| StarSync 1.1.0 | 28 | siehe „Telefon“ |
| PinkPkg 1.2.0 | 18 | die 85 Fälle von `tests/cli_test.py`, auch mit dem Programm aus dem Paket |

Unverändert seit 1.0.4: DayBreak 1.0.5, Sanctuary 1.4.3, Sputnik 1.2.0, MoritzEdit 0.3.5, MoritzEdit Neo 1.0.3.

### Installation in virtuellen Maschinen

`tests/install_test.py` aus Kosmos installiert mit der ISO in eine virtuelle Maschine (QEMU/KVM), startet das Ergebnis von den eigenen Laufwerken und prüft es über SSH: Name und Version des Systems, Sprache, Tastatur, Dateisystem, fehlgeschlagene Dienste, Paketzustand, Bootmenü samt dem Design von Sputnik, bei Spiegeln der Start von jedem Laufwerk allein und der Tausch eines Laufwerks.

| Fall | Was installiert wurde | Installation | Danach geprüft | Ergebnis |
|---|---|---|---|---|
| `ext4-uefi` | ext4, UEFI mit Secure Boot, Server | 49 s | Start | bestanden |
| `ext4-bios` | ext4, BIOS, Server, Auslagerungsdatei | 47 s | Start | bestanden |
| `btrfs-uefi` | Btrfs, UEFI, Server | 42 s | Start | bestanden |
| `luks-uefi` | ext4 in LUKS2, UEFI mit Secure Boot, Server | 48 s | Start | bestanden |
| `zfs-uefi` | ZFS-Spiegel aus 2 Laufwerken, UEFI, Server | 58 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-bios` | ZFS-Spiegel aus 2 Laufwerken, BIOS, Server | 57 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-crypt` | ZFS-Spiegel, verschlüsselt, UEFI, Server | 64 s | Start, Start ohne das erste Laufwerk, Start vom getauschten Laufwerk | bestanden |
| `zfs-raid10` | ZFS RAID 10 aus 4 Laufwerken, UEFI, Server | 59 s | Start, Start ohne das erste Laufwerk | bestanden |
| `zfs-raidz1` | ZFS RAIDZ1 aus 3 Laufwerken, BIOS, Server | 57 s | Start, Start ohne das erste Laufwerk | bestanden |
| `beside` | ext4 im freien Platz neben einem anderen System, UEFI mit Secure Boot | 33 s | Start | bestanden |
| `manual` | eigene Partitionen, vorhandenes /home bleibt, UEFI | 32 s | Start | bestanden |
| `old-raid` | ext4 auf einer Platte, auf der noch ein altes Software-RAID liegt, UEFI, Server | 33 s | das Medium startet das alte Array nicht, Start | bestanden |
| `desktop` | Desktop mit Orbit auf ZFS-Spiegel, Firefox, Chromium, LibreOffice, Thunderbird, VLC, GIMP, Drucken, MoritzEdit Neo, StarSync, Werkzeuge | 154 s | Start, Start ohne das erste Laufwerk | bestanden |

Die ersten sechs Fälle und die übrigen sieben liefen in zwei Durchgängen: Beim ersten Durchgang war nach dem sechsten Fall die Platte des Prüfrechners voll. Das betraf nur die Prüfumgebung; die sieben Fälle wurden danach vollständig wiederholt.

### Das Abbild zum Ausprobieren

`PinkStarOS-1.1.0-live-amd64.iso` in einer virtuellen Maschine (UEFI, 4 GB Arbeitsspeicher, ohne Netz):

- Das Startmenü zeigt die beiden Einträge zum Ausprobieren unter den vier zum Installieren.
- Der englische Eintrag startet bis zum Desktop; der Benutzer ist angemeldet, DayBreak öffnet sich. Der Hinweis auf das System vom Stick kommt als Benachrichtigung und liegt nach einer halben Minute im Verlauf der Benachrichtigungen. Das laufende System meldet über die serielle Leitung: gestartet mit `module=desktop`, „PinkStarOS 1.1.0“, Benutzer `pinkstar`, Zustand `running` ohne fehlgeschlagenen Dienst, Sprache Englisch, rund 580 MB Arbeitsspeicher belegt.
- „Install PinkStarOS“ aus dem Startmenü startet Kosmos; damit wurde auf eine leere Platte installiert (Desktop mit der Vorauswahl, darunter StarSync). Das installierte System startet von seiner Platte bis zum Anmeldebildschirm mit dem angelegten Benutzer; vom Benutzer des Sticks ist dort nichts.
- Der deutsche Eintrag (BIOS) startet den Desktop auf Deutsch; die Suche im Startmenü findet „PinkStarOS installieren“.
- Mit einem früheren Stand dieses Abbilds sperrte sich der Bildschirm nach zehn Minuten ohne Eingabe, mitten in der Installation. Seitdem sperrt sich das System zum Ausprobieren nicht mehr von selbst.

### Grafische Installation, vom Stick

Der grafische Installer wurde in der virtuellen Maschine mit Maus und Tastatur von der ersten Seite bis „PinkStarOS ist installiert“ bedient, danach startete jede Maschine von ihrer eigenen Platte, und vom Bootmenü und vom Anmeldebildschirm wurde ein Bildschirmfoto gemacht:

- von `PinkStarOS-1.1.0-amd64.iso`, mit BIOS und mit UEFI;
- über Ventoy 1.1.19 (Stick-Abbild mit Ventoy, die ISO als Datei darauf), mit BIOS und mit UEFI;
- von `PinkStarOS-1.1.0-live-amd64.iso` über den Eintrag „PinkStarOS installieren“, mit UEFI.

Alle fünf zeigen das Menü von Sputnik mit Stern und Moritz Fonts und danach den Anmeldebildschirm mit dem angelegten Benutzer. Der Installer blieb bei allen stumm (Tonmitschnitt).

Als Abbild geschrieben (in QEMU als USB-Laufwerk angehängt): zwei Installationen, mit UEFI und mit BIOS, bei denen der Installer alle Dateien vom Stick liest und prüft. Beide bestanden.

Dazu eine Installation mit Anmeldung am Anmeldebildschirm (`desktop_session`): alle Pakete in den Versionen dieser Seite, 41 Schriftschnitte, kein fehlgeschlagener Dienst, Compositor, Leiste, Benachrichtigungsdienst, Kryorbit und DayBreak laufen, Starsnip nimmt auf, Komet, Einstellungen und MoritzEdit Neo starten.

### Aktualisierung von 1.0.4

Ein frisch installiertes PinkStarOS 1.0.4 (Desktop, ext4, UEFI) wurde mit `sudo pinkpkg update && sudo pinkpkg upgrade` aus den Releases auf GitHub aktualisiert: 29 Pakete von PinkStarOS. Danach standen Orbit 1.4.1, PinkPkg 1.2.0, Zenit 1.3.5 und `pinkstaros-base` 1.1.0 da, kein Dienst war fehlgeschlagen, `dpkg --audit` war leer, der Timer für die Listen war eingeschaltet. Nach einem Neustart und der Anmeldung nennt `hostnamectl` „PinkStarOS 1.1.0“, die Leiste läuft, Super+Punkt öffnet die Emoji-Auswahl, und `pinkpkg pending` meldet nichts mehr.

### Die neuen Funktionen auf einem installierten System

Auf einer frischen Installation (Desktop, ext4, UEFI), nach der Anmeldung, mit echten Tastendrücken und Mausbewegungen der virtuellen Maschine. Diese Prüfung lief mit dem Stand der ISO vom frühen Abend, der Orbit 1.4.0 trug; Orbit 1.4.1 ändert daran nur die Texte gescheiterter Aufnahmen und Lizenzvermerke. Mit der endgültigen ISO wurden danach die Sitzung (oben) und auf dem aktualisierten 1.0.4 die Emoji-Auswahl noch einmal angesehen.

- „Über“ in den Einstellungen nennt PinkStarOS 1.1.0 und die Version von Orbit; kein Dienst ist fehlgeschlagen.
- **Alt+Tab** mit gehaltenem Alt zeigt die Übersicht und wechselt beim Loslassen; geprüft in beiden Reihenfolgen des Loslassens.
- **Super+Punkt** öffnet die Auswahl nach etwa einer halben Sekunde; „hund“ und Eingabe tippt 🐕 in Komet. Per Mausklick gewählt kommt das Zeichen ebenfalls an.
- **Super+Umschalt+R** startet eine Aufnahme (das Zeichen für das Teilen erscheint in der Leiste) und beendet sie; die Benachrichtigung nennt Datei und Dauer.
- **Starsnip › Video › Bereich:** Bereich mit der Maus aufgezogen, 400 × 300 Pixel, sieben Sekunden aufgenommen; die Datei ist ein MP4 mit H.264 in genau dieser Größe.
- Aufnahmen mit Ton des Rechners, mit Mikrofon und mit beidem (auf einem installierten 1.0.4 mit dem neuen Programm): Bild und Ton sind gleich lang, ein abgespielter Testton ist in der Datei (gemessen). Die virtuelle Maschine hat keine Soundkarte und kein Mikrofon; aufgenommen wurde die Ersatzausgabe.
- Die Seite „Aktualisierung“ liest den Stand von PinkPkg 1.2.0; der Timer für die Listen ist eingeschaltet.
- StarSync: mit `pinkpkg install starsync` nachinstalliert, der Dienst meldet sich bei der Leiste an. Das Zeichen in der Leiste und sein Menü wurden mit einem emulierten Telefon (Android 15) in einer Orbit-Sitzung geprüft, nicht auf dieser Installation.

### Bildschirme an einer zweiten Grafikkarte

In einer virtuellen Maschine mit zwei Grafikkarten (Standard-VGA und bochs-display), auf einem installierten 1.0.4 mit dem neuen Compositor: Der Bildschirm an der zweiten Karte zeigt den Desktop, Fenster lassen sich dorthin schieben und bedienen, Auflösung und Skalierung lassen sich ändern, Bildschirme aus und an, Wechsel auf eine Textkonsole und zurück, Abziehen und Wiederanstecken der Karte im Betrieb (die Fenster wandern auf den ersten Bildschirm und zurück).

## Telefon

[StarSync 1.1.0](https://github.com/MadeByMoritz/StarSync/releases/tag/v1.1.0) liegt auf der ISO und ist im Installer vorausgewählt. Die App für das Telefon liegt dem Paket bei und im Release.

Geprüft mit emulierten Geräten: wie bei 1.0.0 (Android 10 bis 15), dazu in einer Orbit-Sitzung mit Leiste das Zeichen mit Menü, `starsync --send` mit der Benachrichtigung danach und `starsync --mirror`. Auf einem echten Telefon lief zuletzt Version 0.3.0 (Rückmeldung vom 23. Dezember: Erkennung, Kopplung, Bluetooth und Bildschirm funktionieren); 1.0.0 und 1.1.0 liefen dort noch nicht.

## Was nicht geprüft ist

- **Echte Hardware.** Beide Abbilder wurden nur in virtuellen Maschinen gestartet und installiert.
- **Die zweite Grafikkarte auf echten Geräten.** Geprüft ist der Weg, bei dem das Bild über den Arbeitsspeicher zur zweiten Karte geht; den nehmen virtuelle Karten und Docks. Wo zwei echte Karten ihre Bildspeicher teilen können (etwa Intel mit AMD oder NVIDIA), malt die erste direkt in die Speicher der zweiten. Dieser Weg ist ungeprüft. Zeigt ein solcher Bildschirm Unsinn: `ORBIT_COPIED_SCREENS=1` in der Umgebung des Compositors erzwingt den geprüften Weg. HDR und das direkte Anzeigen von Vollbildfenstern gibt es nur an der ersten Karte.
- **Video mit der Grafikkarte kodiert (VA-API).** In der virtuellen Maschine kodiert der Prozessor (OpenH264). Meldet der Kodierer der Grafikkarte in den ersten Sekunden einen Fehler, übernimmt von selbst der andere; ob er auf jeder Karte ein richtiges Bild liefert, ist ungeprüft.
- **Ton aus echten Geräten** bei der Aufnahme: echte Lautsprecher, echtes Mikrofon.
- **Das Abbild zum Ausprobieren auf Rechnern mit wenig Arbeitsspeicher.** Geprüft mit 4 GB.
- **StarSync 1.1.0 auf einem echten Telefon.**
- Was schon bei 1.0.4 ungeprüft war und es geblieben ist: Töne mit den Ohren, der ISO-Modus von Rufus, Kryorbit auf einem echten System.

## Bekannte Grenzen

- Secure Boot geht mit ext4 und Btrfs, nicht mit ZFS.
- Mit Secure Boot zeigt das Bootmenü das Design von Sputnik, aber GRUBs eingebaute Schrift statt der Moritz Fonts.
- Japanisch, Chinesisch und Koreanisch werden dargestellt, lassen sich aber nicht eingeben: Eine Eingabemethode bringt PinkStarOS nicht mit.
- Im System zum Ausprobieren begrüßt DayBreak mit „Danke, dass du PinkStarOS installiert hast“, obwohl nichts installiert ist. Der Hinweis, dass dieses System vom Stick läuft, erscheint als Benachrichtigung und verschwindet nach einer halben Minute.
- Das Zeichen von StarSync steht nur in der Leiste, solange ein Telefon verbunden ist.
- Aufnahmen entstehen mit höchstens 3840 × 2160 Pixeln; größere Bildschirme werden für das Video verkleinert. Wird der Rechner während einer Aufnahme hart ausgeschaltet, ist die Datei nicht abspielbar.
- Die Aufnahme eines Fensters behält die Größe, die das Fenster beim Start hatte. Wird es danach größer oder kleiner, soll das Video Ränder bekommen; ausprobiert wurde das nicht.
- Es gibt kein eigenes Windows-Programm zum Beschreiben des Sticks.
- PinkStarOS hat keine eigene Paketquelle. Die eigenen Pakete kommen über PinkPkg aus den Releases auf GitHub, die von Debian aus den Quellen von Debian.
- Korrekturen in DayBreak, Sanctuary und Sputnik (kein Abbruch mehr bei Argumenten, die kein gültiges UTF-8 sind) liegen in den Repositories, sind aber noch nicht als Version erschienen.

## Lizenzen auf dem Medium

Alle Programme von PinkStarOS stehen unter der [Moritz Open License 1.0](../LICENSE); jede Quelldatei trägt den Vermerk, auch die neuen. Mit 1.1 kam keine neue Rust-Bibliothek dazu. Neu von außen:

- **Die Emoji-Tabelle** in Orbit ist aus Daten des Unicode-Konsortiums gemacht (`emoji-test.txt` und die deutschen und englischen Namen aus CLDR), unter der Unicode License v3. Der Vermerk steht in der Datei, der Lizenztext liegt jedem Paket bei, `debian/copyright` nennt die Datei einzeln.
- **Noto Color Emoji** (SIL OFL 1.1) zeichnet die Emoji. Die Schrift kommt als Paket von Debian und war schon in 1.0.4 dabei.
- **GStreamer** mit seinen Erweiterungen (LGPL, einzelne Teile BSD und Apache-2.0) kodiert die Bildschirmaufnahmen. Auch das sind Pakete von Debian, die schon für die Übertragung auf Fernseher dabei waren. H.264 und AAC sind patentbehaftete Formate; die Kodierer dafür liefert Debian (OpenH264, vo-aacenc, VA-API der Grafikkarte).

Unverändert gilt: Die Pakete von Debian stehen unter ihren eigenen Lizenzen (`/usr/share/doc/PAKET/copyright`). Das fertig gebaute ZFS-Modul liegt auf dem Medium (CDDL neben GPL-2.0, ob zulässig, ist umstritten). Die Firmware aus `non-free-firmware` darf weitergegeben, aber nicht verändert werden. Name, Logo und die übrigen Kennzeichen von PinkStarOS gehören nicht zur freien Nutzung nach der Moritz Open License: Wer die Abbilder verändert weitergibt, ersetzt sie.
