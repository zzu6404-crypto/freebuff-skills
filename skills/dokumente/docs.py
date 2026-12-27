#!/usr/bin/env python3
"""docs.py - Word, Excel, PowerPoint und PDF auslesen.

    python3 docs.py info angebot.docx bericht.xlsx
    python3 docs.py text bericht.xlsx --limit 4000
    python3 docs.py text altes.pdf > altes.txt

Braucht nichts. Word/Excel/PowerPoint sind ZIP-Archive mit XML darin und
werden mit der Standardbibliothek gelesen. Sind python-docx, openpyxl,
python-pptx oder pypdf installiert, werden sie bevorzugt. Fuer PDF ohne
pypdf wird pdftotext benutzt, falls vorhanden.
"""
import argparse
import os
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def have(mod):
    try:
        __import__(mod)
        return True
    except Exception:
        return False


def kind(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".docx", ".docm"):
        return "Word"
    if ext in (".xlsx", ".xlsm"):
        return "Excel"
    if ext in (".pptx", ".pptm"):
        return "PowerPoint"
    if ext == ".pdf":
        return "PDF"
    if ext in (".csv", ".tsv", ".txt", ".md", ".json", ".log"):
        return "Text"
    return ext.lstrip(".").upper() or "unbekannt"


# ---------- Word ----------
def docx_std(p):
    out = []
    with zipfile.ZipFile(p) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    for para in root.iter(W + "p"):
        text = "".join(t.text or "" for t in para.iter(W + "t"))
        if text.strip():
            out.append(text)
    return "\n".join(out)


def docx_text(p):
    if have("docx"):
        import docx
        return "\n".join(x.text for x in docx.Document(p).paragraphs if x.text.strip())
    return docx_std(p)


# ---------- Excel ----------
def xlsx_std(p):
    out = []
    with zipfile.ZipFile(p) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            sroot = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in sroot.iter(S + "si"):
                shared.append("".join(t.text or "" for t in si.iter(S + "t")))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        names = [sh.get("name") for sh in wb.iter(S + "sheet")]
        sheets = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))
        for i, name in enumerate(names):
            if i >= len(sheets):
                break
            out.append("### Blatt: %s" % name)
            root = ET.fromstring(z.read(sheets[i]))
            for row in root.iter(S + "row"):
                cells = []
                for c in row.iter(S + "c"):
                    t = c.get("t")
                    v = c.find(S + "v")
                    if t == "inlineStr":
                        # Excel legt Text oft direkt in die Zelle statt in sharedStrings
                        node = c.find(S + "is")
                        cells.append("".join(x.text or "" for x in node.iter(S + "t")) if node is not None else "")
                    elif v is None or v.text is None:
                        cells.append("")
                    elif t == "s":
                        idx = int(v.text)
                        cells.append(shared[idx] if idx < len(shared) else v.text)
                    else:
                        cells.append(v.text)
                if any(x.strip() for x in cells):
                    out.append("\t".join(cells))
            out.append("")
    return "\n".join(out)


def xlsx_text(p):
    if have("openpyxl"):
        import openpyxl
        out = []
        wb = openpyxl.load_workbook(p, data_only=True, read_only=True)
        for ws in wb.worksheets:
            out.append("### Blatt: %s" % ws.title)
            for row in ws.iter_rows(values_only=True):
                if row and any(c is not None and str(c).strip() for c in row):
                    out.append("\t".join("" if c is None else str(c) for c in row))
            out.append("")
        wb.close()
        return "\n".join(out)
    return xlsx_std(p)


# ---------- PowerPoint ----------
def pptx_std(p):
    out = []
    with zipfile.ZipFile(p) as z:
        slides = sorted(
            (n for n in z.namelist() if n.startswith("ppt/slides/slide") and n.endswith(".xml")),
            key=lambda n: int("".join(ch for ch in os.path.basename(n) if ch.isdigit()) or 0),
        )
        for i, name in enumerate(slides, 1):
            out.append("### Folie %d" % i)
            root = ET.fromstring(z.read(name))
            for para in root.iter(A + "p"):
                text = "".join(t.text or "" for t in para.iter(A + "t"))
                if text.strip():
                    out.append(text)
            out.append("")
    return "\n".join(out)


def pptx_text(p):
    if have("pptx"):
        from pptx import Presentation
        out = []
        for i, slide in enumerate(Presentation(p).slides, 1):
            out.append("### Folie %d" % i)
            for shape in slide.shapes:
                if shape.has_text_frame and shape.text_frame.text.strip():
                    out.append(shape.text_frame.text)
            out.append("")
        return "\n".join(out)
    return pptx_std(p)


# ---------- PDF ----------
def pdf_text(p):
    if have("pypdf"):
        from pypdf import PdfReader
        return "\n\n".join((page.extract_text() or "") for page in PdfReader(p).pages)
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout
    raise RuntimeError(
        "PDF braucht ein Zusatzpaket: python3 -m pip install pypdf "
        "(oder poppler-utils fuer pdftotext). Alles andere geht ohne."
    )


READERS = {"Word": docx_text, "Excel": xlsx_text, "PowerPoint": pptx_text, "PDF": pdf_text}


def plain_text(p):
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def get_text(p):
    k = kind(p)
    if k in READERS:
        return READERS[k](p)
    return plain_text(p)


def info(p):
    k = kind(p)
    size = os.path.getsize(p) / 1024
    try:
        text = get_text(p)
        chars = len(text)
        words = len(text.split())
        note = ""
        if k == "Word":
            note = "%d Absaetze" % len([l for l in text.splitlines() if l.strip()])
        elif k == "Excel":
            note = "%d Blaetter" % text.count("### Blatt:")
        elif k == "PowerPoint":
            note = "%d Folien" % text.count("### Folie")
    except Exception as e:
        chars = words = 0
        note = "nicht lesbar: %s" % e
    return "%-14s %7.1f KB  %6d Zeichen  %5d Woerter  %s  %s" % (k, size, chars, words, note, os.path.basename(p))


def main():
    ap = argparse.ArgumentParser(description="Word, Excel, PowerPoint und PDF auslesen")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pi = sub.add_parser("info")
    pi.add_argument("files", nargs="+")
    pt = sub.add_parser("text")
    pt.add_argument("file")
    pt.add_argument("--limit", type=int, default=0, help="nur die ersten N Zeichen")
    args = ap.parse_args()

    if args.cmd == "info":
        for p in args.files:
            if not os.path.exists(p):
                print("fehlt:          %s" % p)
                continue
            print(info(p))
        return 0

    if not os.path.exists(args.file):
        print("fehlt: %s" % args.file)
        return 1
    try:
        text = get_text(args.file)
    except Exception as e:
        print("Konnte %s nicht lesen: %s" % (args.file, e))
        return 1
    if args.limit:
        text = text[: args.limit] + ("\n[... gekuerzt]" if len(text) > args.limit else "")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
