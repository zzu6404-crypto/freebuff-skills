---
name: dokumente
description: "Word-, Excel-, PowerPoint- und PDF-Dateien wirklich auslesen statt raten: ein Programm nennt Struktur (Absätze, Blätter, Folien) und Text, ohne Zusatzpakete für Word/Excel/PowerPoint. Gilt immer, wenn der Nutzer Dokumente in den Chat legt."
---

# Dokumente auslesen, statt zu raten

Der Nutzer legt Dateien in `files/`. Nie behaupten, etwas gelesen zu haben, ohne den Text wirklich extrahiert zu haben.

## 1. Erst Struktur, dann Inhalt
Das Programm liegt als Ressource `docs.py` bei:
1. `cloud_read_skill(name="dokumente", resource="docs.py")`
2. nach `files/tools/docs.py` schreiben
3. `python3 files/tools/docs.py info files/*`
4. `python3 files/tools/docs.py text files/bericht.xlsx --limit 4000`

Es erkennt Word, Excel, PowerPoint, PDF, CSV, Text. Word/Excel/PowerPoint liest es **ohne Zusatzpakete** (die Formate sind ZIP-Archive mit XML); sind `python-docx`, `openpyxl`, `python-pptx` vorhanden, nimmt es die.

## 2. PDF
Braucht `pypdf` oder `pdftotext`. Wenn beides fehlt, sagt das Programm es klar — dann nicht so tun, als wäre der Inhalt bekannt. Weg zum Nachinstallieren:
```
python3 -m venv .venv && .venv/bin/pip install pypdf
.venv/bin/python files/tools/docs.py text datei.pdf
```

## 3. Was das Programm nicht kann
- **Eingescannte PDFs ohne Textebene**: liefert nichts. Dann sagen, dass es ein Bild ist, und anbieten, es als Bild anzusehen.
- **Formeln in Excel**: gelesen werden Werte, nicht die Rechenwege. `data_only` liefert bei nie geöffneten Dateien nichts.
- **Layout, Farben, Grafiken**: nur Text. Aussehen nicht behaupten.

## 4. Arbeiten mit dem Inhalt
- Große Dateien zuerst mit `--limit` ansehen, dann gezielt nachladen.
- Zahlen aus Tabellen wörtlich übernehmen, nicht neu schätzen.
- Beim Zusammenfassen sagen, aus welcher Datei und welchem Blatt/Absatz etwas stammt.

## 5. Neue Dateien schreiben
Word/Excel/PowerPoint **erzeugen** braucht die Bibliotheken. Rezept:
```
python3 -m venv .venv && .venv/bin/pip install python-docx openpyxl python-pptx
```
Dann mit `.venv/bin/python` arbeiten. Ohne Bibliotheken nur Text, CSV oder Markdown anbieten — nicht so tun, als entstünde eine .docx.

## 6. Herkunft
Nach dem Vorbild der offiziellen Dokument-Skills von Anthropic (`github.com/anthropics/skills`, skills/pdf, docx, xlsx, pptx) — aber neu gebaut, damit es hier ohne Installation läuft. Deren Fassung ist ausführlicher (Gestaltung, Vorlagen) und lohnt sich, wenn die Bibliotheken installiert sind.
