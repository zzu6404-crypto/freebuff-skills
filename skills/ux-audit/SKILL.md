---
name: ux-audit
description: "Heuristische UX-Prüfung eines Screenshot-Ablaufs (Nielsen, WCAG, Fitts, Hick, Fogg u. a.) mit Schweregrad-Findings, Belegregeln, Berichtsvorlage und Markierungs-Skript. Quelle: EliaAlberti/ux-audit-skill (MIT), für diese Umgebung gekürzt."
---

# UX Audit (Kurzfassung für diese Umgebung)
Quelle: github.com/EliaAlberti/ux-audit-skill (MIT, Elia Alberti). Auf Deutsch/Englisch gekürzt, Methodik unverändert. Skript: scripts/annotate.py (braucht Pillow: python3 -m pip install --user --break-system-packages pillow; sonst Fallback annotated.html).

## Ablauf
1. Screenshots sammeln, in Ablauf-Reihenfolge sortieren.
2. Auftrag klären: Produkt, Ziel des Nutzers, Plattform, Nutzertyp, Tiefe, Reihenfolge. Annahmen, die aus dem Auftrag hervorgehen, nicht erneut fragen; fehlende Annahmen kurz benennen und weiterarbeiten, wenn der Nutzer nicht antworten kann.
3. Jeden Screenshot ansehen: Schritt, Hauptaktion, sichtbare Zustände, Unlesbares als unleserlich markieren (nichts erfinden).
4. Vier Durchgänge:
   - A Ziel-Pfad: Wo entstehen Reibung, Zweifel, Sackgassen? Das verankert den Schweregrad.
   - B Framework-Prüfung: Jeder Fund zitiert eine Quelle (Nielsen #N, Shneiderman #N, WCAG 1.4.3 usw.).
   - C Wiederkehrende Checks (IDs unten).
   - D Ablauf-Ebene: Konsistenz, Fortschritt, Merklast, Peak-End (schlechtester Moment + Endbild), Fogg B=MAP für die Schlüsselaktion.
5. Kalibrieren: Schweregrad 4 kritisch / 3 schwer / 2 gering / 1 kosmetisch / ✓ positiv. Doppelte zusammenführen, IDs F-01… nach Schweregrad, 2–5 positive Funde P-01…. Lieber 8 starke belegte Funde als 25 aufgeblähte. Nicht belegbare Interaktion (Fokus, Tastatur, Screenreader, Tempo) kommt in „Nicht aus Standbild prüfbar".
6. Markieren: annotations.json (image, out, marks je {id, sev, x, y, w, h} als Bruchteile 0–1), dann `python3 scripts/annotate.py annotations.json`, Ergebnisse ansehen und einmal korrigieren. Ohne Pillow: annotated.html mit absolut positionierten Markern.
7. Bericht report.md schreiben (Vorlage unten), im Chat die drei wichtigsten Korrekturen nennen.

## Schweregrade (Nielsen 0–4)
4 = blockiert Ziel/löst Schaden aus; 3 = deutliche Reibung, viele geben auf; 2 = bemerkbar, leicht erholbar; 1 = Kosmetik; ✓ = funktioniert gut.

## Belegregeln (verbindlich)
- Jeder Fund zeigt auf etwas Sichtbares in einem genannten Screenshot. Keine vermutete Interaktion als Tatsache.
- Sev 3–4 brauchen ausdrücklich Framework-Zitat UND sichtbaren Beleg.
- Grenzfälle bei Kontrast als „mit Kontrastprüfer verifizieren" markieren statt Quote zu behaupten (oder Quote im Browser messen und nennen).
- Unleserliches nie erfinden.

## Frameworks (Kurzliste, zum Zitieren)
- Nielsen #1–#10: Sichtbarkeit des Status; Sprache des Nutzers; Kontrolle/Freiheit; Konsistenz; Fehlervermeidung; Wiedererkennen statt Erinnern; Effizienz; minimalistisches Design; Fehlererholung; Hilfe/Doku.
- Shneiderman #1–#8: Konsistenz; universelle Nutzbarkeit; informatives Feedback; Dialoge mit Abschluss; Fehlervermeidung; einfache Umkehr; Kontrolle beim Nutzer; kurze Merklast.
- Gerhardt-Powals G-P #1–#10 (Automatisieren, Unsicherheit senken, Daten bündeln, vertraute Rahmen, sprechende Namen, Gruppierung, nichts rechnen lassen, nur Nötiges, mehrfache Kodierung, sinnvolle Redundanz).
- B&S: Guidance (Prompting, Gruppierung, sofortiges Feedback, Lesbarkeit) · Workload (Kürze, Dichte) · explizite Kontrolle · Anpassbarkeit · Fehlermanagement (Schutz, Meldungsqualität, Korrektur) · Konsistenz · Signifikanz der Codes · Kompatibilität.
- Gesetze: Hick (Entscheidungszeit wächst mit ungruppierten Optionen, >ca. 7 flaggen), Fitts (Primäraktionen groß und daumen-erreichbar; kleine/gedrängte Ziele flaggen), Miller (7±2 Einheiten; Codes sichtbar halten), Jakob (Konventionen), Peak-End (schlechtester Moment + Endscreen).
- Fogg B=MAP: Prompt sichtbar? Fähigkeit: Zeit, Geld, Aufwand, Denkarbeit, Akzeptanz, Routine? Motivation: Wert, Fortschritt, Sicherheit?
- Cialdini: Vertrauenssignale fehlen an Entscheidungspunkten; künstliche Knappheit/usw. = DARK-PATTERN (Sev 3+).
- Gestalt: Gruppierung = Funktion? Norman: Affordance, Signifier, Mapping, Feedback, Constraints, Modell, Auffindbarkeit. Tog: Antizipation, Autonomie, Farbe nie allein, smarte Defaults, Auffindbarkeit, Effizienz, explorierbar, wahrgenommene Geschwindigkeit, Arbeit schützen, Lesbarkeit, sichtbare Navigation.
- WCAG 2.1 (statisch prüfbar): 1.4.1 Farbe nie allein; 1.4.3 Kontrast ≥4,5:1 (≥3:1 großer Text); 1.4.11 Nicht-Text-Kontrast ≥3:1; 1.3.3 nicht nur Form/Position/Farbe; 2.4.6 sprechende Überschriften/Labels; 2.5.5 Zielgröße (~44–48dp, absolutes Minimum 24px, Abstand); 3.2.3/3.2.4 Konsistenz; 3.3.1–3.3.3 Fehler/Labels. Nicht statisch prüfbar: Fokus, Tastatur, Screenreader, Reflow/Zoom, Bewegung, Timing.
- Content #1–#10: Wichtiges zuerst; einfache Sprache; Aktionen als Verben (nie nacktes „OK“); scanbar; ein Begriff pro Konzept; Fehler mit Ursache + Lösung; ehrliche Microcopy (Zeiten, Kosten, Folgen); Ton passt zum Moment; jedes Wort zählt; inklusiv/übersetzbar.

## Wiederkehrende Checks (IDs)
CTA-AMBIGUITY · DEAD-END · FAKE-AFFORDANCE · CONTRAST-FAIL · TOUCH-TARGET · JARGON-LEAK · PROGRESS-BLIND · ERROR-VAGUE · FORM-FRICTION · OVERLOAD · PATTERN-DRIFT · TRUST-GAP · DARK-PATTERN · STATE-GAP · HIERARCHY-FLAT · RECALL-TAX

## Berichtsvorlage (report.md)
```
---
type: ux-audit
date: {YYYY-MM-DD}
product: {Produkt}
journey: {Ablauf}
platform: {android|ios|mobile-web|desktop-web}
screens: {n}
findings-critical: {n}
findings-major: {n}
findings-minor: {n}
findings-cosmetic: {n}
---
# UX Audit, {Produkt}: {Ablauf}
## Executive Summary (3–5 Sätze: Gesamtbild, größte Risiken, Top 3)
## Scope & Method (Ziel, Plattform, Screens-Tabelle, Frameworks, nicht aus Standbild prüfbar)
## Findings Overview (Tabelle ID | Sev | Screen | Check | Fund | Heuristik, absteigend)
## Screen-by-Screen (je Screen: Bild, dann F-IDs mit Check, Heuristik, Beleg, Wirkung aufs Ziel, Empfehlung, Aufwand S/M/L)
## Journey-Level Findings
## What Works (keep) (P-01…)
## Prioritised Recommendations (Quick wins / Geplant / Politur)
## Framework Coverage (Framework → Findings oder „keine Probleme gefunden“)
## Sources
```
Output-Regeln: markierte Screenshots `{datei}-annotated.png` in assets/ (Farben: 4 rot, 3 orange, 2 bernstein, 1 blau, positiv grün); überall nach Schweregrad sortiert; IDs stabil; Bericht in der Sprache des Nutzers; Ordner in sich geschlossen (Originale + markierte Kopien).
