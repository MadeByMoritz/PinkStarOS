# Styleguide-for-all

Dieses Dokument hält lokale Vorschläge für PinkStarOS-Komponenten fest. Das bestehende Repository `styleguide-for-all` ist ausschließlich lesbar; es ist unter [MadeByMoritz/Styleguide-for-all](https://github.com/MadeByMoritz/Styleguide-for-all) erreichbar und privat. Es wird nicht beschrieben; ein Pull Request dorthin setzt ausdrückliche vorherige Zustimmung voraus. Diese lokale Planung ist nicht der autoritative Styleguide.

## Orbit-Schnittstelle

Orbit bleibt eigenständiges Projekt und readonly technische Referenz:

- [`MadeByMoritz/orbit`](https://github.com/MadeByMoritz/orbit)
- Keine neuen Orbit-Fork-Repositorys.
- Keine Implementierungsdetails aus dem Compositor in Netzwerkdienste kopieren.
- Orbit wird für UI, Portale, Greeter, Panel und Shell-Schnittstellen referenziert.
- StarSync besitzt keinen Netzwerkparser im Compositor.
- Portale werden von Orbit als Sicherheitsschnittstelle behandelt.

## Markenfarben

Bestehende `branding/logos/10-brand/farben.css` und `farben.json` bleiben führende temporäre Quelle. Das gemeinsame Repository darf versionierte PinkStarOS-Assets synchronisieren, aber keine visuelle Großbaustelle erzwingen.

Anforderungen:

- Dunkle graphitfarbene Oberfläche.
- Pink als Akzent.
- Klare Lesbarkeit.
- Hoher Kontrast.
- Keine runde/UVP/Brandfarben-Überladung.
- Moritz Beat für normale UI.
- Moritz Code für Terminal und Code.
- Moritz Pulse nur für passende Display-/Markenanwendungen.
- Kein helles Default-Theme.

## UI/UX

- DE/EN müssen vollständig behandelt werden.
- Tastaturnavigation ist Standard, nicht Optional.
- Fokus, Tab-Reihenfolge und Screenreader-Erkennung sind Pflicht.
- Kleine Fenster dürfen keine unbrauchbare Oberfläche erzeugen.
- Jede destruktive Aktion erhält Vorschau und ausdrückliche Bestätigung.
- Fehler enthalten konkrete nächsten Schritte.
- Keine erzwungenen Konten, Stores oder Cloud-Dienste.
- Keine Telemetrie ohne klare Opt-in-Entscheidung.
- Statuszustände sind textlich und visuell erkennbar.
- Sperrbildschirm zeigt keine privaten Geräte-/Dateiinhalte.

## Rust

- Edition und Toolchain je Repository pinnen.
- `cargo fmt --check`, `cargo clippy -- -D warnings`, Unit-/Integrationtests und cargo-deny.
- Keine Panics aus externem Input oder Broken-Pipe-Fällen.
- Keine beliebigen Shell-Kommandos aus UI-Eingaben.
- Keine unsicheren `unsafe`-Blöcke ohne Kommentar und Absicherung.
- Keine unbegrenzten Buffers und Dateigrößen.
- Timeouts, Cancel und Backpressure vorsehen.
- Logging darf keine Schlüssel, Dateien mit sensiblen Pfaden oder Passwortdaten enthalten.
- Fehler typenbasiert modellieren.
- Versionierte Wire-Formate und Capability-Negotiation.

## Paketierung

- Debian-Policy einhalten.
- Kein proprietäres `preinst`-/`postinst`-Blindoverride.
- `Depends`, `Recommends`, `Conflicts`, `Replaces` minimal halten.
- Upgrade, Remove, Purge und Downgrade testen.
- DEB- und SBOM-Dateien mit License/Notice bereitstellen.
- Kein Root-Dienst ohne polkit-/D-Bus-/AppArmor-Abgrenzung.
- Kein GUI-Updater mit freien Root-Argumenten.
- Keine systemweiten Environment-Variablen aus Einzelanwendungen.

## Dokumentation

- Deutsch als Hauptsprache.
- Englisch für technische Schnittstellen und internationale Repositories.
- Jede Architekturentscheidung enthält Status, Kontext, Entscheidung und Konsequenzen.
- Jede `TODO`-/Checkbox-Aufgabe benötigt Akzeptanzkriterium, Test und Abnahme.
- Keine Behauptung einer implementierten Funktion ohne Commit-, Test- und Ergebnisnachweis.
- README pro Repository enthält:
  - Rolle
  - PinkStarOS-Bezug
  - Architektur
  - Abhängigkeiten
  - lokale Entwicklung
  - Tests
  - Pakete
  - Sicherheit
  - Support
  - bekannte Grenzen

## Sicherheit

- Minimalrechte.
- Keine Secrets.
- Signierte Artefakte.
- Versionierte und wiederwiderrufbare Schlüssel.
- No-Trust-Fallback.
- Keine standardmäßig offenen sensiblen Ports.
- Fuzzing für Netzwerk-, Dateiname-, QR-/CBOR-/Handshake- und Protokolldaten.
- Lock-/Suspend-/Logout-/Crash-/Disconnect-Schnittstellen immer testen.

## Barrierefreiheit

- Tastatur-only.
- Screenreader.
- Hoher Kontrast.
- Skalierung.
- Inputmethod/IME.
- RTL-Fallback.
- Kleinfenster.
- Fehlermeldungen.
- Keine reine Farbcodierung.
