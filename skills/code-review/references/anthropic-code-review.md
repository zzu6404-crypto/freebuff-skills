# Code Review (Anthropic, engineering plugin)

Quelle: github.com/anthropics/knowledge-work-plugins, engineering/skills/code-review/SKILL.md
Lizenz: Apache-2.0. Uebersetzt und auf diese Umgebung zugeschnitten; die
Anbindungen an Pull Requests, Tickets und Wissensdatenbanken entfallen hier.

## Zweck
Aenderungen mit festem Blick pruefen: Sicherheit, Leistung, Korrektheit,
Wartbarkeit. Ausloesen bei "pruef das vor dem Merge", "ist das sicher?",
bei N+1-Abfragen, Injection-Risiken, fehlenden Randfaellen, Fehlerwegen.

## Vier Blickwinkel

### Sicherheit
- SQL-Injection, XSS, CSRF
- Fehler in Anmeldung und Rechten
- Geheimnisse oder Zugangsdaten im Code
- Unsicheres Einlesen von Daten
- Pfadwechsel (path traversal)
- SSRF

### Leistung
- N+1-Abfragen
- Unnoetige Speicherkopien
- Aufwandsklasse (O(n^2) im heissen Pfad)
- Fehlende Datenbank-Indizes
- Unbegrenzte Abfragen oder Schleifen
- Nicht freigegebene Ressourcen

### Korrektheit
- Randfaelle (leere Eingabe, null, Ueberlauf)
- Wettlaeufe und Nebenlaeufigkeit
- Fehlerbehandlung und Weitergabe
- Off-by-one
- Typsicherheit

### Wartbarkeit
- Klarheit der Namen
- Eine Aufgabe pro Einheit
- Doppelung
- Testabdeckung
- Kommentar fuer nicht offensichtliche Logik

## Ausgabeformat

```markdown
## Code Review: [Titel oder Datei]

### Zusammenfassung
[1-2 Saetze zu Aenderung und Gesamtqualitaet]

### Kritische Punkte
| # | Datei | Zeile | Problem | Schwere |
|---|------|------|-------|----------|

### Vorschlaege
| # | Datei | Zeile | Vorschlag | Kategorie |
|---|------|------|------------|----------|

### Was gut aussieht
- [positive Beobachtungen]

### Urteil
[Freigeben / Aenderungen verlangen / Besprechen]
```

## Tipps aus dem Original
1. Kontext geben: "das ist ein heisser Pfad" oder "hier gehen personenbezogene Daten durch".
2. Sorgen benennen: "Fokus auf Sicherheit" verengt die Pruefung.
3. Tests mitgeben: Abdeckung und Qualitaet werden mitgeprueft.
