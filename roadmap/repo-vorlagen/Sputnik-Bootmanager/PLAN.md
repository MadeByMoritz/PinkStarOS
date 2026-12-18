# Sputnik Bootmanager — vollständiger Vorbereitungsplan

**Status:** Planung. Trotz des Produktnamens entsteht kein eigener Bootloader: Debian-GRUB und signierte Bootkomponenten bleiben Grundlage. Ziel sind ein GRUB-Theme und ein eigener früher Rust-Bootsplash statt Plymouth.

## Produktziel und Inspiration

- Retro-3D-Fünfzackstern mit Bevel, plastischer Beleuchtung und Rotation im 90er-/2000er-Look, dunklem Hintergrund und PinkStarOS-Logo.
- GRUB-Theme mit lesbarer Schrift, gutem Kontrast, Recovery-/älterem-Kernel-Eintrag und UEFI-Firmwareoption, falls verfügbar.
- Inspiration: GRUB-Theme-Dokumentation, Debian-initramfs/systemd und etablierte frühe Bootanzeigen; keine unlizenzierte Übernahme von Code oder Assets.
- Nichtziel: eigener Kernel, eigener Bootloader, Manipulation der Signaturkette oder ein Splash, der zwingend zum Start benötigt wird.

## GRUB und Fallback

- [ ] Auflösungen, Tastaturbedienung und verschiedene Ausgabewege prüfen; bei fehlender Grafik jederzeit lesbares Standard-Textmenü.
- [ ] Recovery, ältere Kernel und TTY bleiben nutzbar; Menüpunkte werden nicht durch Branding versteckt.
- [ ] Theme und Assets über ein Debian-Paket installieren und sauber aktualisieren/entfernen, ohne fremde GRUB-Konfiguration ungefragt zu überschreiben.
- [ ] Grafik-/Asset-Fehler dürfen den Boot nicht verzögern oder blockieren; Standardkonfiguration bleibt wiederherstellbar.

## Früher Rust-Bootsplash

- [ ] Kleiner Renderer und minimale Assets im initramfs; kein Netzwerk, kein Desktop, keine verpflichtende OpenGL-/Mesa-Installation.
- [ ] DRM/KMS, wo verfügbar; Framebuffer-/TTY- und headless-Fallback mit dokumentierter Gerätefreigabe.
- [ ] 3D-Stern per Software-Rasterisierung oder vorberechneten Assets; tatsächliche Performance und Größe messen, keine unbewiesenen Ziele behaupten.
- [ ] systemd-/initramfs-Integration für Start, Stop, Shutdown, Timeout und Esc zur Text-/Logansicht.
- [ ] Reale Statussignale statt erfundener Prozentwerte; sensible Daten niemals auf dem Splash protokollieren.
- [ ] LUKS-Passwortprompt über systemd ask-password/Konsole stets sichtbar und bedienbar; bei Fehler oder fehlendem Prompt sofort auf Textkonsole zurückfallen.
- [ ] DRM-Master und VT freigeben und ohne Deadlock an Greeter übergeben; keine unnötige zusätzliche Bootzeit.
- [ ] Systemklänge nur optional nach Login über bestehendes Soundsystem; kein erzwungener Bootsound.

## Sicherheit und Integration

- [ ] Debian-signierte Secure-Boot-Komponenten erhalten; Signaturmodell für initramfs/UKI prüfen, ohne Sicherheitsmechanismen für das Logo zu deaktivieren.
- [ ] Kosmos installiert nur abgenommene Komponenten; Sanctuary bietet Textboot/Recovery und älteren Kernel als Rettungsweg.
- [ ] Standard bleibt Textboot, bis Splash inklusive verschlüsseltem Boot und Fallback abgenommen ist.
- [ ] Versionierte Asset-Herkunft, Lizenzen und minimale Abhängigkeiten dokumentieren; Branding/Orbit ausschließlich lesend referenzieren.

## Abnahme

- [ ] QEMU UEFI und BIOS, fehlende Grafik, beschädigtes Asset, mehrere Auflösungen, HiDPI, mehrere Displays und headless.
- [ ] Verschlüsseltes Rootfs: Passwortprompt sichtbar; Escape, Timeout, Abbruch und falsches Passwort blockieren den Rettungsweg nicht.
- [ ] Start, Neustart, Shutdown, Bootfehler und Greeter-Übergabe; kein Hängenbleiben von DRM/VT.
- [ ] Intel/AMD/NVIDIA erst nach ausdrücklicher Freigabe auf realer Hardware testen; Ergebnisse und ungetestete Kombinationen festhalten.
- [ ] Debian-Paket Install/Upgrade/Remove/Purge und Wiederherstellung des normalen GRUB/Textboots nachweisen.
