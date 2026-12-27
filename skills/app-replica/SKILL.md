---
name: app-replica
description: "Eine App-Funktion sauber nachbauen statt blind kopieren: Recon-Map, Architektur, Design-Tokens, Build, Test, Parity-Score, Rebranding und Launch in elf Schritten. Gilt bei „App nachbauen\", „so wie X, aber für mich\", „Abo ersetzen\"."
---

# App-Replica — nachbauen, was eine App tut, nicht was sie besitzt

Grundlage: `Jakeschincariol/replica-skill`, MIT, elf Skills. Reihenfolge, Werkzeuge und Grenzen sind übernommen und auf diese Umgebung übersetzt.

## Die eine Regel

Nachgebaut werden **Funktionen und Abläufe**, clean-room. Nicht der Quellcode, nicht Logo, Name, Marke, Texte, Assets oder private APIs. Nur öffentliche Seiten und das eigene Konto des Nutzers. Nie hinter einem fremden Login, nie an einer Paywall vorbei, nie per Crawler oder Massendownload. Stehen die AGB des Kontos einem Konkurrenzprodukt entgegen: sagen und auf öffentliche Quellen beschränken.

## Ablauf, in dieser Reihenfolge

Jeder Schritt schreibt in einen Ordner `replica/`; der nächste liest daraus.

```
recon → architect → design → build → backend → test → diff → entrepreneur → brand → launch → deploy
```

**1. Recon** — Eingrenzen: welche App, welche Plattform, welcher Ausschnitt, für wen. „Ganz Notion" ist kein Projekt, „Notions Seiten, Blöcke und Teilen" ist eins. Quellen mit URL in einer Tabelle, in dieser Güte: Hilfe-Center, Preisseite, Changelog, Store-Eintrag, öffentliche Walkthroughs, Marketing-Seite, eigenes Konto, öffentliche API-Docs.
Ergebnis `replica/recon.md`: Bildschirme als `S01…` mit Zuständen (leer, ladend, gefüllt, Fehler, verweigert, mobil), Abläufe als `F01…` mit Klickzahl auf dem glücklichen Pfad, Komponenten mit Varianten, abgeleitetes Datenmodell mit Beleg und Konfidenz, plus `features.csv` (feature, area, priority must/should/could, original, clone, notes). Dazu eine ehrliche „nicht klonbar"-Liste: lizenzierte Inhalte, das Netzwerk und seine Nutzer, Partnerschaften, Hardware, regulierte Lizenzen.

**2. Architektur** — Stack, Schema, API. Randfälle als Constraint in die Datenbank, nicht in die Erinnerung (niemand bucht denselben Slot zweimal). Reihenfolge des Baus festlegen: Kernablauf zuerst, Ende zu Ende.

**3. Design** — aus Screenshots Tokens messen: Farbrollen, Typo-Skala, 8-px-Raster, Komponenten-Specs. Offene Icons, offene Schriften, eigene Worte.

**4. Build** — Hülle, dann Kernablauf, dann jeder Bildschirm mit allen Zuständen; `features.csv` dabei abhaken.

**5. Backend** — Anmeldung, Datenbank, Zahlungen, Integrationen. Externe Keys gehören dem Nutzer, nicht in den Code.

**6. Test** — aus den Abläufen einen Testplan, Playwright für glückliche Pfade und Randfälle (Zeitzonen, Slot während des Ausfüllens weg, Doppelklick), Bugs nach Schwere; kein offener S1/S2.

**7. Diff** — Paritätswert statt Gefühl: `features.csv` gewichten (must zählt voll, partial halb), fehlende Muss-Features heißen „nicht auslieferbar".

**8. Entrepreneur** — echte Bewertungen auswerten (App Store, G2, Capterra, Reddit). Jede Aussage mit Link und Stichprobe; Themen unter drei Bewertungen oder aus einer Quelle als dünn markieren. **Keine erfundenen Zitate, Zahlen oder Bewertungen.** Ergebnis: die drei häufigsten Beschwerden und ein Positionierungswinkel.

**9. Brand** — eigener Name, eigene Palette, eigenes Logo-Briefing, eigene Stimme. Trademark- und Domain-Prüfung als Aufgabe an den Nutzer. Danach der Sweep: kein Rest des Originals im Code, auch nicht in Bezeichnern.

**10. Launch** — Landingpage um den Winkel, Preis gegen die öffentliche Preisseite, Store-Listing innerhalb der Zeichenlimits und ohne den Originalnamen.

**11. Deploy** — Preflight: Tests grün, Parität dokumentiert, Sweep sauber, Listing geprüft. Veröffentlichen nur mit ausdrücklicher Freigabe des Nutzers.

## Werkzeuge (Python 3.8+, Standardbibliothek, kein Netz)

```
python3 replica-diff/imgdiff.py original.png clone.png --out diff.png
python3 replica-diff/parity.py replica/features.csv
python3 replica-entrepreneur/reviews.py replica/reviews.csv
python3 replica-design/contrast.py replica/design/tokens.json
python3 replica-brand/sweep.py . --avoid "Original App"
python3 replica-launch/listing.py replica/launch/listing.json
```

Einmal klonen: `git clone --depth 1 https://github.com/Jakeschincariol/replica-skill`. Einzelne Schritte gehen auch allein — `replica-entrepreneur` auf eine App, die man nur erwägt, ist die billigste Vorabprüfung.

## Größe ehrlich ansagen

Ein Buchungstool sind Wochen. Eine Tabellenkalkulation nicht. Nach dem Recon eine Größe nennen (S ein Wochenende, M wenige Wochen, L ein Quartal, XL neu zuschneiden) und **keinen perfekten Klon versprechen**. Der Diff liefert später eine Zahl, keine Stimmung.

## Grenzen hier

- „Klicke durch dein Konto" kann ich nicht selbst: Screenshots oder Beschreibungen muss der Nutzer liefern, oder ich arbeite aus öffentlichen Quellen und Store-Bildern.
- Kein stilles Veröffentlichen: Deploy und Domain sind Freigabe-Sachen.
- Rechtliches ist keine Rechtsberatung. Vor dem Verkauf: Trademark prüfen, AGB lesen, im Zweifel Anwalt.

## Melden

Fünf Zeilen nach dem Recon: Kernablauf, Anzahl Bildschirme und Abläufe, die drei schwierigsten Teile, was außerhalb bleibt, nächster Schritt. Nach dem Diff: Paritätswert und was fehlt.
