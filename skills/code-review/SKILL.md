---
name: code-review
description: "Code prüfen vor dem Mergen oder Ausliefern: erst ein Programm laufen lassen, das Geheimnisse, eval, SQL-Zusammbau, XSS, verschluckte Fehler und abgeschaltete Tests mit Datei und Zeile findet, dann die zweite Runde über Absicht, Randfälle und Fehlerwege — mit Urteil. Grundlage ist Anthropics offizielles code-review-Skill (Apache-2.0). Gilt bei „prüf das\", „ist das sicher\", „vor dem Mergen\"."
---

# Code prüfen — zwei Durchgänge, nicht einer

Ein Review, das nur nach Sympathie urteilt, ist wertlos. Erst die Mechanik, dann das Urteil.

## 1. Mechanischer Durchgang
Das Programm liegt als Ressource `review.py` bei:
1. `cloud_read_skill(name="code-review", resource="review.py")`
2. nach `files/tools/review.py` schreiben
3. `python3 files/tools/review.py . --out REVIEW.md` (oder einen Ordner/eine Datei angeben)

Es findet mit Datei und Zeile: Geheimnisse im Code, private Schlüssel, eval, Shell-Aufrufe, SQL aus zusammengebautem Text, ungeprüftes HTML, abgeschaltete TLS-Prüfung, unsicheres Einlesen, verschluckte Fehler, abgeschaltete Tests, Debug-Modus, schwachen Zufall, sehr lange Zeilen und große Dateien.

Was es **nicht** kann: Absicht beurteilen, Architektur, fehlende Tests erkennen, Logikfehler. Dafür ist der zweite Durchgang da.

## 2. Zweiter Durchgang — lesen, nicht suchen
Die vier Blickwinkel aus Anthropics Skill (Ressource `references/anthropic-code-review.md`):

- **Sicherheit**: Injection, XSS, CSRF, Rechte, Geheimnisse, Pfadwechsel, SSRF
- **Leistung**: N+1-Abfragen, unnötige Kopien, O(n²) im heißen Pfad, fehlende Indizes, unbegrenzte Schleifen, Lecks
- **Korrektheit**: leere Eingabe, null, Überlauf, Wettläufe, Fehlerwege, Off-by-one, Typen
- **Wartbarkeit**: Namen, eine Aufgabe pro Funktion, Doppelung, Tests, Kommentar am unklaren Teil

## 3. Urteilsformat (aus dem offiziellen Skill)
```markdown
## Code Review: <Titel oder Datei>

### Zusammenfassung
[1-2 Sätze]

### Kritisch
| # | Datei | Zeile | Befund | Schwere |

### Vorschläge
| # | Datei | Zeile | Vorschlag | Kategorie |

### Was gut ist
- ...

### Urteil
Freigeben / Änderungen verlangen / Besprechen
```

## 4. Regeln für das Urteil
- Jeder Befund braucht Datei und Zeile. Ohne Stelle ist es ein Gefühl.
- Kein „sieht gut aus", wenn der mechanische Durchgang Treffer hatte.
- Nichts erfinden: was nicht geprüft wurde (keine Tests gelaufen, kein Browser), wird als ungeprüft benannt.
- Kritische Befunde zuerst, jeder einzeln — nicht blind ersetzen lassen.
- Bei Tests und Abdeckung: `references/testing-strategy.md` heranziehen.

## 5. Wenn der Nutzer nur einen Diff hat
Diff einfügen lassen, als Datei speichern, `review.py` darauf laufen lassen, dann Durchgang zwei. Ohne Kontext („das ist ein heißer Pfad", „hier geht es um personenbezogene Daten") vorher fragen — das ändert, worauf ich schaue.

## 6. Herkunft
Anthropics `code-review`-Skill aus `github.com/anthropics/knowledge-work-plugins` (engineering, Apache-2.0), übersetzt und auf diese Umgebung zugeschnitten (keine PR-/Ticket-Anbindung). Das Prüfprogramm ist eigenbau.
