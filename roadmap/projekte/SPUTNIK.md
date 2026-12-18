# Sputnik Bootmanager — Bootdesign und Rust-Bootsplash

Geplantes Repo MadeByMoritz/Sputnik-Bootmanager; Name und Zugriff müssen bestätigt werden. Eigenes GRUB-Theme und eigener Bootsplash statt Plymouth als Ziel. Kein eigener Bootloader. Retro-3D-Stern im Stil der 90er/2000er, PinkStarOS-Logo, dunkle Farben, dezenter Glanz.

- [ ] GRUB-Theme mit eigenem Hintergrund, Logo, Menü, Recovery/älterer Kernel, UEFI-Einstellungen falls verfügbar, lesbare Schrift und Kontrast.
- [ ] Fallback auf normales GRUB-Textmenü bei unsupported Grafik, unterschiedliche Auflösungen und Tastaturbedienung.
- [ ] Rust-Renderer: drehender plastischer Fünfzackstern mit Bevel, Beleuchtung/Verlauf, optional Software-Rasterisierung oder vorberechnete Assets; nicht von OpenGL/Desktop/Mesa abhängig im frühen Boot.
- [ ] DRM/KMS sofern verfügbar; framebuffer/TTY-Fallback; kleine statische Binary und minimale Assets im initramfs, keine Netzabhängigkeit.
- [ ] systemd/initramfs-Integration, echte Statussignale statt erfundener Prozentwerte; Start/Stop/Shutdown, Timeout, Esc für Logs.
- [ ] Kritisch: LUKS-Passwortprompt muss sichtbar und bedienbar bleiben; systemd ask-password/Console-Integration, keine Passwörter loggen; Fehler oder fehlender Prompt -> sofort Textkonsole.
- [ ] Freigabe DRM-Master/VT und saubere Übergabe an Greeter; kein GPU-/Boot-Deadlock, keine unerwünschte zusätzliche Bootzeit.
- [ ] Secure Boot: Debian-signierte Komponenten beibehalten, Initramfs-/UKI-Signaturmodell prüfen; kein Abschalten von Sicherheitsmechanismen für Logo.
- [ ] Tests mit UEFI/BIOS, QEMU, Intel/AMD/NVIDIA, verschlüsseltem Rootfs, HiDPI, mehreren Displays, headless, fehlerhaftem Boot, Reboot/Shutdown.
- [ ] Optional Systemklänge nach Login/USB/Fehler in bestehendem Orbit-Soundsystem; Bootsound nicht erzwingen.
- [ ] Erst nach sicherem Fallback als Default; bis dahin normaler Textboot statt Abhängigkeit von unfertigem Splash.
