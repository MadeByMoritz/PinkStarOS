<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="branding/logos/03-logo/png/pinkstaros-logo-farbig-fuer-dunkel-1024px.png">
    <img src="branding/logos/03-logo/png/pinkstaros-logo-farbig-fuer-hell-1024px.png" width="420" alt="PinkStar Operating System">
  </picture>
</p>

# PinkStarOS

PinkStarOS ist das Betriebssystem von [MoritzLabs](https://moritzlabs.de): Debian 13 für amd64 mit dem eigenen Desktop Orbit, eigenem Installer, eigenem Bootmenü und eigenen Schriften. Alles, was PinkStarOS selbst beisteuert, ist in Rust geschrieben. Pakete und Sicherheitsupdates kommen unverändert von Debian.

[Version 1.1.0 herunterladen](https://github.com/MadeByMoritz/PinkStarOS/releases/tag/v1.1.0) · [Installieren](docs/INSTALLATION.md) · [Was drin ist](docs/KOMPONENTEN.md) · [Stand und Prüfungen von 1.1.0](docs/RELEASE-1.1.0.md)

## Was man bekommt

- **Orbit**, den Desktop: Wayland-Compositor, Leiste, Anmeldung, Sperrbildschirm, Einstellungen, das Terminal Komet, Dateimanager, Systemmonitor, Rechner, Bildbetrachter, Starsnip für Bildschirmfotos und Bildschirmvideos, die Auswahl für Emoji und Sonderzeichen (Super+Punkt), den Fensterwechsler (Alt+Tab) und den Schlüsselbund Kryorbit. Bildschirme an einer zweiten Grafikkarte werden mitbenutzt.
- **Kosmos**, den Installer: grafisch oder als Textoberfläche, für Desktop oder Server, mit ext4, Btrfs oder ZFS (auch als Spiegel, RAID 10, RAIDZ), auf Wunsch verschlüsselt, mit UEFI und BIOS.
- **Sputnik** beim Start: Bootmenü und ein Bootsplash mit dem drehenden Stern.
- **DayBreak** nach der ersten Anmeldung: führt durch Aussehen, Leiste, Bildschirme und Geräte.
- **PinkPkg** für Programme und Updates: ein Befehl für die Pakete von Debian und die Projekte von PinkStarOS. Die Leiste zeigt, wenn Updates bereitstehen; die Einstellungen spielen sie ein.
- **Zenit** für Hardware: Treiber, Firmware und BIOS-Updates mit Vorschau und Weg zurück.
- **Sanctuary** für den Notfall: Wiederherstellungspunkte, Abbilder ganzer Laufwerke und ein startfähiges Recovery-Medium.
- **MoritzEdit** im Terminal (`mzed`) und **MoritzEdit Neo** als grafischer Editor.
- Die **Moritz Fonts** 1.3: Moritz Beat, Moritz Pulse, Moritz Code und Moritz Rhythm. Dahinter **Moritz Groove** für alles, was ihnen fehlt: andere Schriften der Welt, Mathematik und Symbole.
- **StarSync** für das Telefon, bei der Installation vorausgewählt: verbindet ein Android-Gerät über USB oder Bluetooth, mit Benachrichtigungen, gemeinsamer Zwischenablage, Dateien und dem Bildschirm des Geräts als Fenster. Ist ein Telefon verbunden, sitzt es in der Leiste; Dateimanager, Starsnip und die Bildschirmaufnahme schicken Dateien direkt dorthin.

Die Versionen, Repositories und Pakete stehen in [Was drin ist](docs/KOMPONENTEN.md).

## Installieren

Die ISO enthält alle Pakete, eine Internetverbindung ist für die Installation nicht nötig.

| | Server | Desktop |
|---|---|---|
| Prozessor | 64 Bit (amd64) | 64 Bit (amd64) |
| Platz für das System | 5 GB | 14 GB |
| Arbeitsspeicher | 2 GB | 4 GB |

1. `PinkStarOS-1.1.0-amd64.iso` und `PinkStarOS-1.1.0-amd64.iso.sha256` aus dem [Release](https://github.com/MadeByMoritz/PinkStarOS/releases/tag/v1.1.0) laden und prüfen: `sha256sum -c PinkStarOS-1.1.0-amd64.iso.sha256`.
2. Die ISO auf einen USB-Stick schreiben. **Alles auf dem Stick wird gelöscht.** Unter Linux, `/dev/sdX` ist der Stick:

   ```sh
   sudo dd if=PinkStarOS-1.1.0-amd64.iso of=/dev/sdX bs=4M conv=fsync status=progress
   ```

   Mit einem Ventoy-Stick reicht es, die ISO darauf zu kopieren. Unter Windows und macOS steht der Weg in [Installieren](docs/INSTALLATION.md).
3. Vom Stick starten, im Menü die grafische oder die Textversion wählen und den Seiten folgen. Bis zur Bestätigung in der Zusammenfassung wird nichts verändert.

Wer PinkStarOS erst **ausprobieren** will, ohne zu installieren, nimmt das zweite Abbild `PinkStarOS-1.1.0-live-amd64.iso`: Es startet den fertigen Desktop vom Stick und kann von dort auch installieren. Es liegt in zwei Teilen im Release; wie sie zusammengefügt werden, steht in [Installieren](docs/INSTALLATION.md).

## Dieses Repository

| Ordner | Inhalt |
|---|---|
| [`docs/`](docs) | Installation, Bestandteile, Stand der Versionen 1.1.0 bis 1.0.0, die ursprüngliche [Spezifikation](docs/spezifikation.md) |
| [`branding/`](branding/README.md) | Logo, Farben, Favicons, App-Icons, Hintergründe und die Skripte, die sie bauen |
| [`fonts/`](fonts/README.md) | die fertigen Dateien der Moritz Fonts 1.3 |
| [`roadmap/`](roadmap/README.md) | die Planung vom Dezember 2026 mit dem Stand von heute |
| [`HANDOFF-20-12-2026.md`](HANDOFF-20-12-2026.md) | Übergabe zu Orbit, Zenit und DayBreak vom 20. Dezember 2026 |

Der Code liegt in den Repositories der einzelnen Projekte. Hier entsteht nichts davon; dieses Repository hält zusammen, was zu einer Version von PinkStarOS gehört, und trägt die ISO als Release.

## Verhältnis zu Debian

PinkStarOS baut auf Debian auf, gehört aber nicht zum Debian-Projekt und wird von ihm weder unterstützt noch empfohlen. **Debian** ist eine eingetragene Marke von Software in the Public Interest, Inc. Die Debian-Pakete und ihre Lizenztexte bleiben unverändert.

## Lizenz

Alles, was von PinkStarOS selbst stammt, steht unter der [Moritz Open License 1.0](LICENSE): nutzen, ändern und weitergeben ist erlaubt, auch kommerziell. Name, Logo und die übrigen Kennzeichen gehören nicht dazu; wer PinkStarOS verändert weitergibt, ersetzt sie durch eigene. Die Pakete von Debian und die Bibliotheken anderer behalten ihre eigenen Lizenzen; auf dem installierten System stehen sie unter `/usr/share/doc`.

PinkStarOS ist ein Projekt von [MadeByMoritz](https://madebymoritz.de).
