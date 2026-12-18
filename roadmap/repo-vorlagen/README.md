# Vorlagen für die Komponenten-Repositories

Diese Dateien sind **lokale Vorbereitungen**. Sie wurden noch nicht in den Ziel-Repositories veröffentlicht: Der Git-Push nach `MadeByMoritz/Kosmos` wurde vom aktiven Session-Zugang mit HTTP 403 abgelehnt. Die tatsächliche Schreibfreigabe muss vor der Veröffentlichung geprüft werden.

| Ziel | Inhalt | Besonderheiten |
|---|---|---|
| Kosmos, Eclipse, PinkPkg, Sanctuary, Zenit, Daybreak, StarSync | `README.md`, `PLAN.md`, `AGENTS.md` | Neue Repositories sind derzeit leer; vor Veröffentlichung erneut prüfen. |
| Sputnik-Bootmanager | `README.md`, `PLAN.md`, `AGENTS.md` | Repository war für die Session nicht auffindbar; exakten Namen und Zugriff prüfen. |
| MoritzEdit-Neo | `NEO-PLAN.md`, `AGENTS.md`, `README-ERGAENZUNG.md` | Bestehender Fork mit Code; nichts überschreiben. Plan als `docs/NEO-PLAN.md` ergänzen und README-Hinweis integrieren. Bestehende Lizenz, Historie und Dateien erhalten. |

`styleguide-for-all` und Orbit sind ausschließlich Referenzen und **keine Veröffentlichungsziele**. Das Styleguide-Repository darf nicht beschrieben werden; ein Pull Request dort nur nach vorheriger ausdrücklicher Zustimmung.

Vor Veröffentlichung:

1. Ziel-Repository, Branch, Inhalt, Benutzeränderungen und Schreibrechte prüfen.
2. Plan mit den Quell-Roadmaps abgleichen; keine privaten Informationen oder unbestätigten Lizenzen veröffentlichen.
3. Projektbezogene Dateien einfügen, ohne bestehende Inhalte zu überschreiben.
4. Links und Statushinweise prüfen. Änderungen mit Co-authored-by-Trailer committen.
5. Nur in das jeweils autorisierte Ziel pushen und den Remote-Stand verifizieren.

Die Projekte sind Planung, nicht implementiert; deren Lizenzen und konkrete technische Entscheidungen bleiben offen, sofern nicht bereits durch vorhandenen Code festgelegt.
