---
name: blender-3d
description: "3D mit Blender auf Kommando: Modell, Material, Licht, Animation und Export über bpy-Skripte im Hintergrund. Nutzt die Rollenlogik des 94-Skill-Pakets blender-skills, ohne dessen MCP-Brücke."
---

# Blender 3D — Modell, Material, Render, Export

Grundlage: `arjun988/blender-skills`, MIT — 94 Spezial-Skills und ein Leitskill `blender-director`, der Aufgaben an Spezialisten weiterreicht. Diese Fassung übernimmt die Rollenlogik und ersetzt die Ausführung: das Paket steuert Blender über BlenderMCP (offenes Blender, Socket 9876, `uv`), hier läuft Blender **headless** per `bpy`-Skript.

## Umgebung zuerst prüfen

1. `blender --version`. Fehlt Blender: Tarball von `download.blender.org/release/` holen, entpacken, verlinken. Nötige Bibliotheken: `libgl1 libgomp1 libxi6 libxrender1` (plus `xz-utils`, `wget`). Rund 300 MB — das wird ohne Rückfrage gemacht, ist aber der erste Schritt.
2. **Rendering-Engine:** EEVEE braucht OpenGL und scheitert auf einem Server ohne GPU oft. Headless also **Cycles auf CPU** (langsam, aber zuverlässig) oder **Workbench** (sofort, flach). EEVEE nur versuchen, wenn GL nachweislich da ist.
3. Testlauf vor jedem großen Auftrag: eine Würfel-Szene, 1 Frame, 64×64. Daran zeigt sich in einer Minute, ob Blender, Engine und Ausgabepfad stimmen.

## Arbeitsweise

```
blender -b -P build.py                  # Szene bauen, .blend speichern
blender -b scene.blend -f 1 -o out/f_####   # Einzelframe
blender -b scene.blend -s 1 -e 120 -a -o out/f_####   # Animation
blender -b --python-exit-code 1 -P build.py   # Fehler wirklich als Fehler
```

`--python-exit-code 1` immer setzen, sonst endet ein fehlgeschlagenes Skript mit 0.

## Rollen aus dem Paket (Auswahl der Routen)

| Anliegen | Rolle |
|---|---|
| Alltagsrequisite, Möbel, Kitbash | prop-artist |
| Waffe, Maschine, Hartkante | hard-surface + blender-modeler |
| Fahrzeug, Mech | vehicle-artist |
| Gebäude, Gelände, modulare Kits | environment-artist |
| Pflanze, Baum, Gras | vegetation-artist |
| Mensch, Kleidung | character-artist + retopology + rigging |
| Monster, Kreatur | creature-artist + sculpting |
| UVs, Texeldichte | uv-workflow |
| PBR, prozedurale Shader | materials + texture-workflow |
| Licht, Stimmung, Kino | lighting + camera-cinematography |
| Endrender, Passes | rendering + compositing |
| Polycount, LOD, Kollision | asset-optimization + lod-pipeline + collision-proxy |
| Export Unity/Unreal/Godot | export-pipeline + passender Engine-Skill |
| Foto oder Concept als Vorlage | reference-image-match |

Braucht eine Aufgabe echte Details, das Repo einmal klonen und die passende Datei lesen: `git clone --depth 1 https://github.com/arjun988/blender-skills`, dann `.claude/skills/<rolle>/SKILL.md`. Nicht alle 94 auf Vorrat lesen.

## Pflichtschritte, die Qualität machen

1. **Brief vor dem Modellieren:** Typ, Ziel (Spiel/Film/Portfolio), Stil, Poly-Budget, Texturauflösung, Exportformat, Pivot, Animation. Ohne Budget wird nicht angefangen.
2. **Sammlungen mit Präfix** (`COL_…`) ab dem ersten Objekt, sprechende Namen, echte Maßeinheiten. Ein Würfel ohne Maßstab ist kein Modell.
3. **Silhouette zuerst**, dann Panels, dann Details. Nie Mikro-Details vor der Grundform.
4. **Referenz als Bild:** erst Analyse schreiben (Kamera, Licht, Palette, Materialien), dann Kamera matchen, dann modellieren. Vergleichsschleife: rendern, Lücke notieren, korrigieren, maximal drei Runden.
5. **Validieren vor „fertig":** Objektanzahl, Polycount gegen Budget, keine losen Kanten, Materialien zugewiesen, Export getestet.

## Ausgabe

- Modell: `.blend` plus `.glb` (Allzweck) oder `.fbx` (Engine). Beim Export prüfen, dass Mesh, Material und Skalierung ankommen — Export ohne Test ist kein Export.
- Bild: PNG, `-F PNG -o out/frame_####`.
- Video: Frames rendern, dann mit `ffmpeg` zusammensetzen (`-framerate 30 -i out/frame_%04d.png -c:v libx264 -pix_fmt yuv420p`). Für Reels danach `video-schnell` / `videos-app` für die Auslieferung.
- Renderzeit ist bei Cycles auf CPU real. Vorher sagen, was ein Testframe gekostet hat, damit die Erwartung stimmt.

## Grenzen

- Kein Viewport, keine Screenshots aus der Oberfläche. Beurteilt wird über Testrender, nicht über „sieht im Editor gut aus".
- BlenderMCP und seine Zusatzdienste (Sketchfab, Hyper3D) werden hier nicht benutzt; Asset-Downloads nur, wenn ausdrücklich gewünscht und lizenzklar.
- Fremde `.blend`-Dateien nicht blind öffnen: `--enable-autoexec` nur bei eigener, geprüfter Datei.

## Melden

Objekt, Polycount, Renderzeit des Testframes, Dateipfade, was geprüft wurde. Ehrlich sagen, wenn das Ergebnis nur als Testrender beurteilt wurde.
