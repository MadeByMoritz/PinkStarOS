# Zenit — Hardware und Treiber

Arbeitsname Repo MadeByMoritz/moritz-zenit. Rust CLI/Orbit-Settings-Modul, kein eigener Treiber. Nutzt udev/sysfs, lspci/lsusb, fwupd, APT, UPower und etablierte Dienste.

- [ ] Geräteinventar CPU/GPU/RAM/Disk/PCI/USB, WLAN/BT, Audio, Display, Touchpad, Sensoren; keine Seriennummern ungefragt extern übermitteln.
- [ ] Intel/AMD Mesa, VA-API, NVIDIA Nouveau/proprietär, Hybrid-GPU-Offloading; Kernel/DKMS-Kompatibilität prüfen.
- [ ] Empfohlene verfügbare Firmware/Driver-Pakete aus vertrauenswürdigen Debian/Nebel-Quellen, Gründe, Lizenz, Speicher, Neustartbedarf; explizite Bestätigung über polkit/Apsis.
- [ ] WLAN-Firmware, Bluetooth, Microcode, Drucker/Scanner, Touchscreen/Stift, fprintd, Thunderbolt/bolt, iio-sensor-proxy.
- [ ] fwupd/LVFS prüfen, AC-/Batterieanforderungen, keine Firmwareinstallation ohne Zustimmung; Herstellerhinweise.
- [ ] Secure Boot/DKMS-Signierung/MOK korrekt erklären, nicht automatisch abschalten; unpassende Treiber blockieren.
- [ ] Treiberwechsel und Rollback via vorheriger Kernel/Recovery soweit möglich; TTY und Software-Rendering als Notweg.
- [ ] Hardware-Testmatrix mit realen Geräten und dokumentierten unbekannten/ungeeigneten Kombinationen; Netzwerk-/Grafikdienst auf laufendem Entwicklerlaptop nicht unaufgefordert neu starten.
