#!/usr/bin/env python3
"""Holt die vorhandenen Videos aus der Video-App in diesen Projektordner.

Wichtig: Erst aufrufen, bevor aus einem neuen/leeren Workspace deployed wird —
sonst ersetzt der Deploy die Seite und alle alten Videos sind weg.

Das Passwort wird nicht gespeichert: entweder per Umgebungsvariable
VIDEO_APP_PASSWORD übergeben oder beim Start eingegeben.
"""
import argparse
import getpass
import http.cookiejar
import json
import os
import sys
import urllib.request

BASE = "https://meine-videos-70875c-preview.freebuff.site"


def opener_with_login(base, user, password):
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    body = json.dumps({"username": user, "password": password}).encode()
    req = urllib.request.Request(base + "/api/login", data=body, method="POST",
                                 headers={"content-type": "application/json",
                                          "origin": base})
    with opener.open(req, timeout=30) as res:
        data = json.load(res)
    print("Angemeldet als", data.get("user", {}).get("username"))
    return opener


def fetch(opener, url, out, expected=None):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with opener.open(url, timeout=120) as res, open(out, "wb") as f:
        while True:
            chunk = res.read(1 << 16)
            if not chunk:
                break
            f.write(chunk)
    size = os.path.getsize(out)
    if expected and size != expected:
        print(f"  WARNUNG {out}: {size} Bytes, erwartet {expected}")
    return size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--user", default="Zaher")
    ap.add_argument("--password", default=os.environ.get("VIDEO_APP_PASSWORD"))
    ap.add_argument("--skip-apk", action="store_true")
    args = ap.parse_args()

    password = args.password or getpass.getpass("Passwort der Video-App: ")
    base = args.base.rstrip("/")
    opener = opener_with_login(base, args.user, password)

    with opener.open(base + "/api/videos", timeout=30) as res:
        videos = json.load(res).get("videos", [])
    print(f"{len(videos)} Video(s) in der App")

    for v in videos:
        slug = v["slug"]
        name = slug.replace("-", "_") + ".mp4"
        size = fetch(opener, f"{base}/media/{slug}", name, v.get("size"))
        print(f"  {name} ({size/1e6:.1f} MB, {v.get('duration')}s)")

    if not args.skip_apk:
        try:
            fetch(opener, base + "/apk/videos-app.apk", "site/apk/videos-app.apk")
            print("  APK geholt")
        except Exception as exc:  # APK ist optional
            print("  APK nicht geholt:", exc)

    for icon in ("icon-192.png", "icon-512.png"):
        try:
            fetch(opener, f"{base}/{icon}", f"site/{icon}")
        except Exception as exc:
            print(f"  {icon} nicht geholt:", exc)

    print("\nDiese Einträge in META in build_site.py übernehmen:")
    print("META = {")
    for v in videos:
        key = v["slug"].replace("-", "_")
        print(f'    "{key}": (')
        print(f'        {json.dumps(v["title"], ensure_ascii=False)},')
        print(f'        {json.dumps(v.get("description", ""), ensure_ascii=False)},')
        print("    ),")
    print("}")
    print("\nDanach: ./.venv/bin/python build_site.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
