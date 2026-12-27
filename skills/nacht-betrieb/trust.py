#!/usr/bin/env python3
"""trust.py - Vertrauen pro Aufgabentyp verwalten (20 Laeufe / 95 %).

    python3 trust.py init
    python3 trust.py record "doku-schreiben" pass
    python3 trust.py tier "doku-schreiben"
    python3 trust.py render

Ablage: agent-os/trust.tsv  (Aufgabentyp <TAB> Laeufe <TAB> Treffer)
Stufen: watch (alles pruefen) / review (entwerfen, Mensch nickt) / auto (allein).
"""
import argparse
import os
import sys

PATH = os.path.join("agent-os", "trust.tsv")


def load():
    rows = []
    if os.path.exists(PATH):
        with open(PATH, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 3:
                    continue
                try:
                    rows.append([parts[0], int(parts[1]), int(parts[2])])
                except ValueError:
                    continue
    return rows


def save(rows):
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        for task, runs, passes in sorted(rows, key=lambda r: r[0]):
            f.write("%s\t%d\t%d\n" % (task, runs, passes))


def tier_of(runs, passes):
    rate = (passes / runs) if runs else 0.0
    if runs >= 20 and rate >= 0.95:
        return "auto"
    if runs >= 10 and rate >= 0.90:
        return "review"
    return "watch"


def find(rows, task):
    for r in rows:
        if r[0] == task:
            return r
    return None


def main():
    ap = argparse.ArgumentParser(description="Vertrauen pro Aufgabentyp")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="Ablage anlegen")
    sub.add_parser("render", help="Tabelle zeigen")
    p = sub.add_parser("record", help="Ergebnis eines Laufs eintragen")
    p.add_argument("task")
    p.add_argument("result", choices=["pass", "fail"])
    t = sub.add_parser("tier", help="Stufe eines Aufgabentyps")
    t.add_argument("task")
    args = ap.parse_args()

    rows = load()

    if args.cmd == "init":
        save(rows)
        print("Bereit: %s" % PATH)
        return 0

    if args.cmd == "record":
        row = find(rows, args.task)
        if row is None:
            row = [args.task, 0, 0]
            rows.append(row)
        row[1] += 1
        row[2] += 1 if args.result == "pass" else 0
        save(rows)
        print("%s: %d Laeufe, %d Treffer, Stufe %s"
              % (row[0], row[1], row[2], tier_of(row[1], row[2])))
        return 0

    if args.cmd == "tier":
        row = find(rows, args.task)
        print("watch" if row is None else tier_of(row[1], row[2]))
        return 0

    if args.cmd == "render":
        if not rows:
            print("Noch keine Laeufe. Erst arbeiten, dann eintragen.")
            return 0
        print("%-28s %6s %6s %8s %s" % ("Aufgabentyp", "Laeufe", "Treffer", "Quote", "Stufe"))
        for task, runs, passes in sorted(rows, key=lambda r: r[0]):
            rate = (passes / runs * 100) if runs else 0
            print("%-28s %6d %6d %7.0f%% %s" % (task, runs, passes, rate, tier_of(runs, passes)))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
