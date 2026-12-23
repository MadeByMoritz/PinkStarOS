# PinkStarOS installieren

Es gibt zwei Abbilder. Beide enthalten alle Pakete, eine Internetverbindung ist nicht nötig.

| Abbild | Größe | Was es kann |
|---|---|---|
| `PinkStarOS-1.1.0-amd64.iso` | 1,9 GB | installieren |
| `PinkStarOS-1.1.0-live-amd64.iso` | 2,8 GB | PinkStarOS vom Stick ausprobieren, ohne etwas zu verändern, und von dort oder direkt installieren |

Diese Anleitung nennt das erste; mit dem zweiten geht alles genauso, nur der Name der Datei ist ein anderer. Was beim zweiten dazukommt, steht unter „Ausprobieren ohne Installation“.

## Voraussetzungen

| | Server | Desktop |
|---|---|---|
| Prozessor | 64 Bit (amd64) | 64 Bit (amd64) |
| Platz für das System | 5 GB | 14 GB |
| Arbeitsspeicher | 2 GB | 4 GB |

Dazu ein USB-Stick ab 4 GB. UEFI und BIOS gehen beide. Mit eingeschaltetem Secure Boot startet das Medium ebenfalls; installieren lässt sich dann auf ext4 und Btrfs, nicht auf ZFS.

## 1. ISO laden und prüfen

`PinkStarOS-1.1.0-amd64.iso` und `PinkStarOS-1.1.0-amd64.iso.sha256` aus dem [Release](https://github.com/MadeByMoritz/PinkStarOS/releases/tag/v1.1.0) in denselben Ordner laden.

```sh
sha256sum -c PinkStarOS-1.1.0-amd64.iso.sha256
```

Unter Windows in der PowerShell, die ausgegebene Zeichenfolge muss mit der in der `.sha256`-Datei übereinstimmen:

```powershell
Get-FileHash .\PinkStarOS-1.1.0-amd64.iso -Algorithm SHA256
```

## 2. Auf einen USB-Stick schreiben

**Alles auf dem Stick wird gelöscht.** Die ISO muss als Abbild geschrieben werden; die Datei nur auf den Stick zu kopieren reicht nicht.

### Linux

`/dev/sdX` ist der Stick, nicht eine Partition darauf. `lsblk` zeigt, welches Laufwerk es ist.

```sh
sudo dd if=PinkStarOS-1.1.0-amd64.iso of=/dev/sdX bs=4M conv=fsync status=progress
```

### Windows

Mit [Rufus](https://rufus.ie): Stick und ISO wählen, auf „Start“ klicken und bei der Nachfrage **„Im DD-Abbild-Modus schreiben“** nehmen. Der ISO-Modus von Rufus baut den Stick um; mit ihm ist PinkStarOS nicht getestet.

Ein eigenes Windows-Programm von PinkStarOS zum Beschreiben des Sticks gibt es nicht.

### macOS

`diskutil list` zeigt die Nummer des Sticks, hier `N`.

```sh
diskutil unmountDisk /dev/diskN
sudo dd if=PinkStarOS-1.1.0-amd64.iso of=/dev/rdiskN bs=4m
```

### Ventoy

Auf einen Stick mit [Ventoy](https://www.ventoy.net) wird die ISO einfach als Datei kopiert; im Menü von Ventoy wählt man sie dann aus. Geprüft mit Ventoy 1.1.19.

Wichtig ist, dass die Datei ganz auf dem Stick ankommt: Nach dem Kopieren `sync` abwarten oder den Stick über „Auswerfen“ entfernen, nicht einfach abziehen. Eine große Datei steht sonst nur zum Teil auf dem Stick, und der Installer bricht später bei „Medium und Laufwerke prüfen“ ab. Ob die Datei stimmt, zeigt nach erneutem Einstecken:

```sh
cd /media/$USER/Ventoy
sha256sum PinkStarOS-1.1.0-amd64.iso
```

Die Zeichenfolge muss mit der in `PinkStarOS-1.1.0-amd64.iso.sha256` übereinstimmen.

## 3. Vom Stick starten

Beim Einschalten das Startmenü des Rechners öffnen (meist F12, F10, F9 oder Esc) und den Stick wählen. Das Menü von PinkStarOS bietet:

- **PinkStarOS installieren** und **Install PinkStarOS (English)**: der grafische Installer.
- **(Text)**: derselbe Installer als Textoberfläche. Er öffnet sich auch von selbst, wenn die grafische Version nicht startet.
- Nur beim Abbild zum Ausprobieren: **PinkStarOS ausprobieren, ohne zu installieren** und **Try PinkStarOS without installing (English)**.
- Unter **Mehr**: ein einfacher Grafikmodus, die Installation über die serielle Konsole, die Firmware-Einstellungen.

## Ausprobieren ohne Installation

Das Abbild `PinkStarOS-1.1.0-live-amd64.iso` liegt im Release in zwei Teilen, weil eine Datei dort höchstens 2 GiB groß sein darf. Beide Teile und die Prüfsumme in denselben Ordner laden und zusammenfügen:

```sh
cat PinkStarOS-1.1.0-live-amd64.iso.part1 PinkStarOS-1.1.0-live-amd64.iso.part2 > PinkStarOS-1.1.0-live-amd64.iso
sha256sum -c PinkStarOS-1.1.0-live-amd64.iso.sha256
```

Unter Windows in der Eingabeaufforderung: `copy /b PinkStarOS-1.1.0-live-amd64.iso.part1 + PinkStarOS-1.1.0-live-amd64.iso.part2 PinkStarOS-1.1.0-live-amd64.iso`. Danach wie jede ISO auf den Stick schreiben (ab 4 GB).

Der Eintrag **PinkStarOS ausprobieren** startet den fertigen Desktop mit den Programmen der Vorauswahl (Firefox, LibreOffice, VLC und die Programme von PinkStarOS). Er läuft im Arbeitsspeicher: Am Rechner ändert sich nichts, und nach dem Ausschalten ist alles wieder weg. Der Rechner sollte mindestens 4 GB Arbeitsspeicher haben.

- Angemeldet ist der Benutzer `pinkstar`, sein Passwort ist `pinkstar`; `sudo` fragt nicht danach. Der Bildschirm sperrt sich nicht von selbst.
- **PinkStarOS installieren** im Startmenü startet Kosmos, denselben Installer wie vom Bootmenü aus.
- Was in diesem System eingestellt oder gespeichert wird, kommt nicht in die Installation.

## 4. Den Seiten folgen

Kosmos fragt nacheinander nach Sprache, Tastatur, Region, Netzwerk, Art des Systems (Desktop mit Orbit oder Server), Programmen, Dateisystem, Laufwerken, Benutzer und Diensten. Erst nach dem Haken und „Jetzt installieren“ in der Zusammenfassung wird etwas verändert.

- **Dateisystem:** ext4, Btrfs oder ZFS. ZFS geht auf einem Laufwerk oder als Spiegel, RAID 10, RAIDZ1 und RAIDZ2; jedes Laufwerk eines Spiegels startet allein.
- **Verschlüsselung:** LUKS2 bei ext4 und Btrfs, bei ZFS die eigene Verschlüsselung.
- **Laufwerke:** ein ganzes Laufwerk, freier Platz neben einem anderen System oder eigene Partitionen.
- **Programme zur Auswahl:** Firefox, Chromium, LibreOffice, Thunderbird, VLC, GIMP, Drucken, MoritzEdit Neo, StarSync, Docker und Werkzeuge.
- **Dienste zur Auswahl:** SSH-Server mit Passwort oder Schlüssel, automatische Sicherheitsupdates.

Am Ende neu starten und den Stick abziehen.

## Nach der Installation

- Bei der ersten Anmeldung am Desktop öffnet sich **DayBreak** und führt durch die Einrichtung. Später steht es als „Ersteinrichtung“ im Startmenü.
- Updates für Debian und PinkStarOS zusammen: Einstellungen › Aktualisierung, oder im Terminal `sudo pinkpkg update && sudo pinkpkg upgrade`. Die Leiste zeigt ein Zeichen, wenn etwas bereitsteht. `apt` funktioniert daneben wie gewohnt.
- Bildschirmfotos: Druck, Umschalt+Druck, Super+Druck oder **Starsnip** im Startmenü. Starsnip nimmt den Bildschirm auch als Video auf; Super+Umschalt+R startet und beendet eine Aufnahme ohne Fenster.
- Fenster wechseln: Alt+Tab. Emoji und Sonderzeichen: Super+Punkt.
- Telefon: **StarSync** im Startmenü, wenn es bei der Installation gewählt blieb; sonst `sudo pinkpkg install starsync`.
- Wiederherstellungspunkte und Recovery: **Recovery** im Startmenü (Sanctuary). Der Eintrag „Sanctuary Recovery“ im Bootmenü startet die Rettungsumgebung direkt von der Platte.
- Treiber und Firmware: Einstellungen › Zenit, oder `zenit diagnose` im Terminal.

## Wenn etwas nicht geht

- **Abbruch bei „Medium und Laufwerke prüfen“:** Dateien auf dem Stick stimmen nicht mit ihren Prüfsummen überein. An den Laufwerken ist dann nichts verändert. Fast immer wurde der Stick nicht vollständig beschrieben oder die ISO unvollständig geladen: Prüfsumme der ISO vergleichen und den Stick neu beschreiben, bei Ventoy die Datei neu kopieren und das Schreiben abwarten.
- **Kein Bild im grafischen Installer:** im Bootmenü „(Text)“ oder unter „Mehr“ den einfachen Grafikmodus wählen.
- **Der Rechner startet nicht vom Stick:** Stick neu als Abbild schreiben und die Prüfsumme der ISO kontrollieren; im Firmware-Menü den Start von USB erlauben.
- **Secure Boot und ZFS:** Für ZFS Secure Boot in der Firmware abschalten oder ext4 beziehungsweise Btrfs wählen.
- Das Protokoll der Installation liegt während der Installation in `/run/kosmos/install.log` und danach im neuen System unter `/var/log/kosmos/`.

Was mit Version 1.1.0 geprüft ist und was nicht, steht in [Stand und Prüfungen von 1.1.0](RELEASE-1.1.0.md).
