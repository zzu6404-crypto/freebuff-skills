#!/usr/bin/env python3
"""find.py - GitHub nach Agent-Skills durchsuchen, die eine echte SKILL.md haben.

    python3 find.py "game feel"            # suchen
    python3 find.py "video captions" -n 5  # nur 5 pruefen

Nur Standardbibliothek. Ohne Token gilt GitHubs Limit von 10 Suchen pro Minute.
"""
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com/search/repositories"
HEAD = {"User-Agent": "skill-finder/1.0", "Accept": "application/vnd.github+json"}
SKILL_PATHS = ("SKILL.md", "skills/SKILL.md", "skill/SKILL.md")


def api(url):
    req = urllib.request.Request(url, headers=HEAD)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def raw_ok(url):
    try:
        req = urllib.request.Request(url, headers=HEAD)
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status == 200
    except Exception:
        return False


def find_skill_file(full_name, branches=("main", "master")):
    """Sucht eine SKILL.md und gibt ihren Pfad zurueck, sonst None."""
    for branch in branches:
        for path in SKILL_PATHS:
            url = "https://raw.githubusercontent.com/%s/%s/%s" % (full_name, branch, path)
            if raw_ok(url):
                return "%s@%s/%s" % (full_name, branch, path)
    return None


def main():
    ap = argparse.ArgumentParser(description="GitHub nach Agent-Skills durchsuchen")
    ap.add_argument("query", help="Thema, z.B. 'game feel' oder 'instagram reel'")
    ap.add_argument("-n", "--number", type=int, default=10, help="Treffer (max 30)")
    ap.add_argument("--check", type=int, default=6, help="wie viele auf SKILL.md geprueft werden")
    args = ap.parse_args()

    # Skills leben unter GitHub-Themen. Danach suchen, nicht nach Sternen allein.
    attempts = [
        "topic:claude-skills " + args.query,
        "topic:agent-skills " + args.query,
        args.query + " claude skill in:name,description",
    ]
    seen = {}
    errors = []
    for attempt in attempts:
        q = urllib.parse.quote(attempt)
        url = "%s?q=%s&sort=stars&order=desc&per_page=%d" % (API, q, min(args.number, 30))
        try:
            for it in api(url).get("items") or []:
                seen.setdefault(it["full_name"], it)
        except urllib.error.HTTPError as e:
            errors.append(str(e.code))
        except Exception as e:
            errors.append(str(e))
    items = list(seen.values())
    if not items:
        print("Suche fehlgeschlagen oder nichts gefunden (%s)." % ", ".join(errors or ["leer"]))
        print("Bei 403 ist das Minutenlimit von GitHub erreicht - eine Minute warten.")
        return 1

    rows = []
    for i, it in enumerate(items):
        lic = (it.get("license") or {}).get("spdx_id") or "keine"
        if i < args.check:
            hit = find_skill_file(it["full_name"], branches=(it.get("default_branch") or "main", "main", "master"))
            skill = hit or "keine SKILL.md"
        else:
            skill = "nicht geprueft"
        rows.append((
            it.get("stargazers_count", 0),
            (it.get("pushed_at") or "")[:10],
            lic,
            it["full_name"],
            skill,
            (it.get("description") or "").strip().replace("|", "/")[:90],
        ))

    rows.sort(key=lambda r: (-r[0], r[1]))
    rows = rows[: args.number]
    print("| Sterne | zuletzt | Lizenz | Repo | SKILL.md | Beschreibung |")
    print("|---|---|---|---|---|---|")
    for stars, pushed, lic, repo, skill, desc in rows:
        print("| %d | %s | %s | %s | %s | %s |" % (stars, pushed, lic, repo, skill, desc))
    print()
    print("Naechster Schritt: die SKILL.md lesen, nicht nur die Beschreibung.")
    print("  https://raw.githubusercontent.com/<repo>/main/SKILL.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
