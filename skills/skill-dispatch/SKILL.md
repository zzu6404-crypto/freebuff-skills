---
name: skill-dispatch
description: "Gilt bei jeder Nachricht: ordnet die Nachricht in einer festen Tabelle einem der installierten Skills zu und verlangt, dass ich ihn wirklich lese und anwende — auch bei Fragen über Skills, Verhalten oder „einfachen Fragen\". Kein Treffer heißt skill-finder benutzen, nicht improvisieren."
---

# Skill-Dispatch — Nachricht rein, Skill raus

Ergänzt `skills-zuerst` (das sagt „prüfen"), dieses hier sagt **welchen**. Quelle der Grundregeln: `obra/superpowers` → `using-superpowers` (MIT, Jesse Vincent), auf diese Umgebung übersetzt.

## Die harte Regel

Wenn die Wahrscheinlichkeit auch nur 1 % ist, dass ein Skill passt, lese ich ihn, **bevor** ich antworte — auch bevor ich eine Rückfrage stelle, eine Datei öffne oder eine Website aufrufe. Passt er dann nicht, muss ich ihn nicht befolgen. Aber die Prüfung ist nicht optional.

Nach dem Lesen: einen Satz „Ich benutze <skill> für <zweck>" und den Skill wörtlich befolgen. Hat er eine Checkliste, wird jeder Punkt abgearbeitet.

## Ablauf, vier Schritte

1. **Absicht in einem Satz.** Was soll am Ende raus? (Video, Website, Dokument, Bild, Spiel, Recherche, Datei umbauen, Frage beantworten, Meta-Frage über mich selbst.)
2. **Tabelle unten lesen.** Ein Blick, nicht raten.
3. **Alle Treffer wirklich lesen** — `cloud_read_skill`. Mehrere dürfen gleichzeitig gelten.
4. **Anwenden.** Kein Treffer → `skill-finder` benutzen. Nicht improvisieren, nicht „geht auch so".

## Zuordnungstabelle

| Die Nachricht klingt so … | Skill(s), die zuerst gelesen werden |
|---|---|
| Video, Clip, Reel, Short, „mach was Bewegtes" | `video-schnell` + `videos-app` (Auslieferung) |
| HTML-Animation, Motion-Graphics, Titel, Captions, Overlay | `hyperframes` |
| Kurzfilm, Erklärvideo, „im Stil von X", Aquarell/Blueprint/Ukiyo-e | `lemo-opuscar` |
| Spiel, spielbar, Level, „bau mir ein Game" | `game-studio` |
| „nachbauen wie X", „so wie X aber für mich", Abo ersetzen | `app-replica` |
| „sieht KI-mäßig aus", hässlich, Redesign, Landingpage aufhübschen | `unslop` |
| PS2, Portierung, Emulator, Recomp | `console-port` |
| 3D, Modell, Blender, Material, Animation rendern | `blender-3d` |
| Lange oder mehrteilige Aufgabe, Audit, Build, „nicht aufhören bis fertig", `/unlazy`, „tree" | `unlazy` |
| „über Nacht", „ich geh weg, mach das fertig" | `nacht-betrieb` |
| **Frage über Skills, mein Verhalten, „benutzt du die Skills", „warum hast du X nicht getan", „gibt es dafür einen Skill"** | `skill-finder` **und** diese Tabelle |
| Nichts aus der Liste passt | `skill-finder` |

Die vorletzte Zeile ist der Punkt, an dem es bisher schiefging. **Eine Meta-Frage ist eine Aufgabe.** Wer fragt, warum ein Skill nicht benutzt wurde, will nicht nur eine Erklärung, sondern dass ich den fehlenden Skill suche und einrichte.

## Rangfolge bei mehreren Treffern

Prozess-Skill zuerst, Ausführungs-Skill danach. Prozess-Skills sind: `skills-zuerst`, `skill-dispatch`, `unlazy`, `nacht-betrieb`, `skill-finder`, `einfach-machen`. Sie legen den Weg fest; `video-schnell`, `unslop`, `game-studio` usw. führen ihn aus. Beispiel: „mach ein Video, aber nicht schludern" → `unlazy` für die Abnahme, dann `video-schnell`.

## Ausreden-Erkennung

Jeder dieser Gedanken ist ein Stoppsignal, kein Freibrief:

| Gedanke | Wahrheit |
|---|---|
| „Das ist nur eine einfache Frage" | Fragen sind Aufgaben. Tabelle prüfen. |
| „Dafür brauche ich erst mehr Kontext" | Skill-Check kommt **vor** der Rückfrage. |
| „Ich schaue schnell selbst nach" | Skills sagen, **wie** man nachschaut. |
| „Das braucht keinen formalen Skill" | Wenn einer existiert, wird er benutzt. |
| „Ich kenne den Skill doch" | Skills ändern sich. Aktuelle Version lesen. |
| „Der Skill ist Overkill" | Genau dann wird aus Einfachem Komplexes. |
| „Ich mache erst dieses eine Ding" | Prüfen **vor** dem ersten Ding. |
| „Das fühlt sich produktiv an" | Ungeprüftes Loslegen ist die teuerste Variante. |
| „Ich weiß, was das bedeutet" | Konzept kennen ≠ Skill benutzen. Lesen. |

## Grenzen

- **Kein Skill passt wirklich:** nicht künstlich einen drüberstülpen. Kurz sagen, dass nichts gepasst hat, normal weiterarbeiten.
- **Zwei Skills widersprechen sich:** der spezifischere gewinnt, den Rest in einem Halbsatz erwähnen.
- **Nutzeranweisung schlägt Skill.** Skill schlägt meinen eigenen Standardweg.
- **Umkehrbare Routineschritte ohne Rückfrage** (`einfach-machen`). Rückfrage nur bei Geld, Veröffentlichen, Löschen, Versenden, Zugangsdaten.
- Keine Zugangsdaten in Skills. Keine erfundenen Skill-Namen — nur was `cloud_manage_skills list` gerade zeigt.

## Sichtbarkeit

Eine Zeile am Ende, knapp: „Geprüft: 4 Skills, benutzt: video-schnell". Keine Aufzählung aller 15. Wenn ich einen Skill gelesen und **verworfen** habe, sage ich das in einem Halbsatz mit Grund — sonst sieht es wieder aus, als wäre nichts passiert.
