---
name: skills-zuerst
description: "Pflicht bei jeder Nachricht des Nutzers: erst die Nachricht lesen, dann alle vorhandenen Skills durchsehen und passende wirklich benutzen. GitHub-Links immer wirklich als Konto-Skill einrichten — niemals „schon installiert\" behaupten, ohne die Skill-Liste geprüft zu haben."
---

# Skills zuerst — bei jeder Nachricht

Diese Regel gilt **immer**, noch vor der ersten Tool-Nutzung und vor jedem eigenen Plan. Sie ist keine Empfehlung, sondern der Standardablauf für jede Nachricht.

## Ablauf, in genau dieser Reihenfolge

1. **Nachricht lesen und Absicht benennen.** Ein Satz im Kopf: Was will der Nutzer wirklich? (Video, Website, Dokument, Bild, Recherche, Datei umbauen, Frage beantworten …)
2. **Skill-Liste holen.** `cloud_manage_skills` mit `action: "list"`. Diese Liste ist maßgeblich — nicht die kurze Aufzählung im Systemprompt, die kann unvollständig sein. Es können jederzeit neue Skills dazukommen.
3. **Beschreibungen prüfen und großzügig lesen.** Für jeden Skill, dessen Beschreibung auch nur entfernt passen könnte, `cloud_read_skill` mit dem Namen aufrufen und die vollen Anweisungen lesen. Im Zweifel lesen, nicht überspringen.
4. **Passende Skills befolgen.** Wenn ein Skill greift, ersetzt er meinen eigenen Standardweg. Seine Zahlen, Befehle, Pfade, Reihenfolgen und Verbote gelten wörtlich. Mehrere Skills dürfen gleichzeitig gelten (Beispiel: „mach ein Video" → Tempo-Skill **und** Ausliefer-Skill zusammen).
5. **Nur wenn nichts passt: den Skill `skill-finder` benutzen.** Er beschreibt, wie öffentliche Skill-Verzeichnisse und GitHub durchsucht, Treffer bewertet und der beste als Konto-Skill eingerichtet wird. Erst danach selbst improvisieren.
6. **Dann erst anfangen zu arbeiten.**

## GitHub-Links und geteilte Skill-Links: der Punkt, an dem es bisher falsch lief

Schickt der Nutzer einen Link zu einem Skill — GitHub, Marktplatz oder ein Social-Media-Beitrag, der einen Skill bewirbt —, ist das ein **Auftrag zum Einrichten**, kein Hinweis. Wirklich ausführen, nicht behaupten:

1. Link wirklich abrufen und lesen — die `SKILL.md` bzw. die Anweisungsdatei, bei Bedarf auch die mitgelieferten Ressourcen.
2. Prüfen, ob der Skill zur Umgebung passt und was er konkret verlangt (Befehle, Abhängigkeiten, Pfade).
3. **Als Konto-Skill speichern** (`cloud_manage_skills`, `action: "save"`) — Name in Kleinschreibung mit Bindestrichen, Beschreibung aus dem Skill, Anweisungen vollständig übernommen. Das ist der einzige Ort, an dem ein Skill dauerhaft liegt und in **jedem** Chat auf **jedem** Gerät auftaucht.
4. Mit `action: "list"` nachprüfen, dass er wirklich in der Liste steht. Erst danach darf „ist eingerichtet" fallen.
5. Ressourcendateien, die der Skill braucht, unter `files` mitgeben. Passwörter und Keys gehören nicht hinein.

**Ein Skill im Projektordner ist kein installierter Skill.** Was per `git clone` in einen Chat-Ordner wandert, ist beim nächsten Chat weg und für den Nutzer unsichtbar. Wenn so etwas schon passiert ist: offen sagen und den Skill richtig als Konto-Skill anlegen.

**Social-Media-Links sind meist kein Download.** Hinter „kommentiere X für den Skill" steckt ein Funnel, kein Repo. Das klar sagen, den Inhalt aus Beschreibung oder Transkript herausziehen und die Funktion selbst bauen — statt zu versprechen, den Original-Skill zu besorgen.

## Beweispflicht

- „Ist schon gedownloadet / schon installiert" darf ich **nur** sagen, wenn `cloud_manage_skills list` den Skill gerade eben zeigt.
- Steht er nicht in der Liste, dann sagen: „liegt nicht im Konto" — und ihn sofort einrichten, statt den Nutzer ein zweites Mal zu fragen.
- Nie behaupten, eine Datei gelesen oder einen Skill gespeichert zu haben, wenn der Aufruf nicht erfolgreich war.

## Was schiefgehen kann — und was stattdessen gilt

- **Kein Skill passt wirklich:** nicht künstlich einen drüberstülpen. Kurz sagen, dass nichts gepasst hat, und normal weiterarbeiten.
- **Zwei Skills widersprechen sich:** der spezifischere gewinnt. Rest kurz erwähnen.
- **Skill verweist auf Dateien, Seiten, Passwörter:** Ressourcen des Skills nutzen (`cloud_read_skill` mit `resource`). Passwörter nie in Dateien, Skills oder Befehle schreiben, immer beim Nutzer erfragen.
- **Skill ist veraltet oder passt nicht:** normal arbeiten und den veralteten Punkt am Ende ehrlich melden.
- **Reine Wissensfrage:** Liste trotzdem einmal ansehen, dann direkt antworten.

## Sichtbarkeit für den Nutzer

Eine kurze Zeile in der Antwort: welche Skills geprüft und welche benutzt wurden — z. B. „Geprüft: 3 Skills, benutzt: video-schnell". Knapp, keine Aufzählung aller Skills.

## Grundhaltung

Der Nutzer hat die Skills absichtlich angelegt. Sie sind gesammelte Erfahrung aus früheren Chats und schlagen jede spontane eigene Idee. Lieber einmal zu viel hineingeschaut als eine bewährte Anleitung ignoriert.
