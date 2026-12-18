# Zenit — vollständiger Vorbereitungsplan

**Status:** Planung. Zenit integriert Hardware, Treiber und Firmware in PinkStarOS; es entwickelt keine eigenen Treiber.

## Architektur und Datenschutz

- Rust-CLI und spätere Orbit-Settings-Integration; Lesezugriffe und privilegierte Änderungen getrennt.
- Bestehende APIs/Werkzeuge nutzen: udev/sysfs, lspci/lsusb, fwupd/LVFS, APT, UPower und polkit.
- Inventar lokal halten; Seriennummern und andere Identifikatoren nicht ungefragt übertragen oder in Exporten offenlegen.
- Inspiration: fwupd/LVFS, Debian Driver-/Firmwarepakete und etablierte Distributionstreiberverwaltung. Keine Kompatibilität versprechen, die nicht getestet wurde.

## Funktionsumfang

- [ ] CPU, GPU, RAM, Datenträger, PCI/USB, WLAN/BT, Audio, Display, Touchpad und Sensoren anzeigen; unbekannte Geräte als unbekannt kennzeichnen.
- [ ] Intel/AMD Mesa und VA-API, NVIDIA Nouveau/proprietär, Hybrid-GPU-Offloading und Kernel-/DKMS-Kompatibilität bewerten.
- [ ] WLAN-/Bluetooth-Firmware, CPU-Microcode, Drucker/Scanner, Touch/Stift, fprintd, Thunderbolt/bolt und iio-sensor-proxy erfassen.
- [ ] Für jede Empfehlung Quelle, Paket, Lizenz, Kompatibilität, Speicherbedarf, Risiken, Abhängigkeiten und Neustartbedarf zeigen.
- [ ] Nur vertrauenswürdige Debian-/Eclipse-Quellen verwenden; Installation über eng autorisierte PinkPkg/APT-Transaktion nach ausdrücklicher Bestätigung.
- [ ] fwupd/LVFS-Updates, Herstellerhinweise, AC-/Akkubedingungen und Neustart beachten; niemals unbeaufsichtigt flashen.
- [ ] Secure Boot, DKMS und MOK verständlich erklären; Secure Boot nicht automatisch abschalten, unpassende Treiber blockieren.
- [ ] Vorheriger Kernel, TTY, Software-Rendering und Sanctuary als Rettungsweg anbieten; kein garantiertes Rollback behaupten.

## Sicherheit und Tests

- [ ] Kein generisches Root-Kommando aus UI oder frei formatierten Paketnamen; polkit-Aktion mit minimaler Berechtigung.
- [ ] Offline, unbekanntes Gerät, fehlendes Paket, Konflikt, fehlende Rechte, abgebrochener Download, ungeeigneter Akku und fehlende Firmware klar anzeigen.
- [ ] Geräteerkennung mit Fixtures/Mocks testen; tatsächlich installierte Treiber nicht als verfügbar behaupten.
- [ ] Hardwarematrix Intel/AMD/NVIDIA, Hybridgrafik, WLAN/BT, Druck/Scanner und Sensoren mit realen Geräten nach Freigabe dokumentieren.
- [ ] Keine Netzwerk-/Grafikdienste auf dem laufenden Entwicklungsrechner ohne ausdrückliche Freigabe neustarten.
- [ ] Install/Upgrade/Remove/Purge, Debian-Policy, DE/EN und Barrierefreiheit abnehmen.
