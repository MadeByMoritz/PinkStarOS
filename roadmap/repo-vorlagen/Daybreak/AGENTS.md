# Arbeitsanweisungen

Dieses Repository ist Teil von PinkStarOS. `PLAN.md` enthält geplante Anforderungen, keine Behauptung fertiger Funktionen. Vor Änderungen zuerst README, Plan und vorhandenen Code lesen; bestehendes Verhalten und Nutzeränderungen respektieren.

## Gemeinsame Grenzen

- Debian 13 (Trixie), zunächst amd64; APT und dpkg bleiben vollständig benutzbar. Keine eigenen Kernel, Paketformate oder Dependency Resolver.
- Kein Software Store, kein Kontozwang, keine verpflichtende Cloud und keine ungefragte Telemetrie.
- [Orbit](https://github.com/MadeByMoritz/orbit) und Orbit Kit sind externe Referenzen: nur lesen; Änderungen an Orbit separat abstimmen. Technische Verfügbarkeit und Lizenz des Kit vor Nutzung prüfen.
- `styleguide-for-all` ist ausschließlich lesbar. **Niemals dorthin pushen oder Änderungen vornehmen; selbst einen Pull Request nur nach ausdrücklicher vorheriger Zustimmung erstellen.** Die korrekte Adresse und Zugänglichkeit vor Verlinkung verifizieren.
- Design: vorhandene PinkStarOS-/Orbit-Assets und dunkles Theme respektieren; keine Assets ohne Lizenzprüfung kopieren.
- Eingaben validieren; keine Shell-Strings aus Benutzereingaben, keine Secrets oder Passwörter loggen; Fehler sichtbar behandeln. Keine produktiven Dienste oder reale Datenträger ohne ausdrückliche Freigabe verändern.
- Destruktive oder privilegierte Vorgänge benötigen klare Vorschau, enge Autorisierung und explizite Bestätigung; Sicherheitsmechanismen nie für Komfort deaktivieren.
- DE/EN, Tastatur, Screenreader, Skalierung und kleine Fenster bei GUI-Projekten berücksichtigen.
- Dokumentierte Optionen, Paketnamen und Schnittstellen sind Planungsziele; vor Implementierung Machbarkeit, Lizenzen und tatsächliche Abhängigkeiten prüfen.
- Funktionsänderungen mit gezielten Tests und Dokumentation begleiten. Vor Freigabe reproduzierbare Builds, Lizenzinventar und Security-Prüfung nachweisen.
- Kein Produktcode ist in diesen Vorbereitungsunterlagen enthalten. Bei späterer Implementierung klein beginnen, Tests zuerst planen und offene Architekturentscheidungen dokumentieren.
