---
name: city-3d
description: "Echte Stadt im Browser/Spiel: amtliches LoD2-Gebäudemodell (CityGML) und Luftbild DOP20 laden, Häuser mit echten Grundrissen, Höhen, Dachformen und Dachfarben bauen, an OSM-Straßen ausrichten. Für „Stadt 1:1 nachbauen“, „echte Häuser“, „Haus für Haus wie im echten Ort“."
---

# City 3D – echte Stadt aus amtlichen Daten (LoD2 + DOP20)

Quelle: angelehnt an ildargiv/city3d-skill (MIT), angepasst an das Oberpfalz-Ride-Projekt (Bayern, Three.js, Vite). Grundregel: nie Gebäude erfinden, die es als amtliche Daten gibt.

## 1. Datenquellen (Bayern)
- LoD2 Bayern (3D-Gebäudemodel C CityGML, 1 km-Kachel): https://download1.bayernwolke.de/a/lod2/citygml/678_5460.gml (Kachelname = E-Kilometer_N-Kilometer in UTM32). 108 MB, echte Grundrisse, Wandhöhen, Dachformen (Flach-, Pult-, Sattel-, Walm-, Mansard-, Zeltdach, Turm), Funktion (Wohnhaus, Kirche, Turm …), Adresse, Jahr.
- DOP20 (Luftbild 0,5 m/px) als WMS: https://geoservices.bayern.de/od/wms/dop/v1/dop20 , Layer by_dop20c, CRS EPSG:25832, PNG max. 3680x3680 Pixel pro Anfrage, User-Agent senden (sonst Fehler).
- Beide © Bayerische Vermessungsverwaltung, CC BY 4.0 – Namensnennung und Lizenz im README und in der App nennen.
- OpenStreetMap (Overpass) nur für Straßen, Adressen, POIs, Ampel usw.; OSM-Rechte ODbL. Overpass-Spiegel mit klarem User-Agent wählen, manche Instanzen liefern 406/504.

## 2. Arbeitskette (Generator in Node, ohne npm-Pakete)
1. UTM32-Referenzpunkt festlegen (z. B. bekannte Adresse). Beim Bauen UTM→Breite/Länge und weiter in die bestehende Projektion (z. B. Äquirektangular) umrechnen, damit neue Häuser exakt auf vorhandenen OSM-Straßen sitzen.
2. GML streamend mit Regex lesen: bldg:Building → gml:id, gml:name, bldg:function, bldg:roofType, bldg:measuredHeight, bldg:address, bldg:lod2MultiSurface/bldg:surfaceMember/bldg:Polygon (gml:exterior/LinearRing/gml:posList, gml:interior = Dachgauben/Löcher).
3. Koordinaten: GML misst Höhen in der Projektion; Oberfläche dreidimensional auswerten, nicht in 2D (senkrechte Wände haben 2D-Fläche 0). Flächen unter ~0,5 m² verwerfen, Polygone vereinfachen.
4. Dachfarben aus DOP20: Bildausschnitt passend zur Bounding-Box holen, PNG mit zlib und eigenem Filter-Decoder lesen, pro Dachpolygon Pixel sammeln, Median bilden, Grün/Blau-Himmel, fast Schwarz und fast Weiß ausfiltern. Für die 3D-Beleuchtung etwas abdunkeln und Sättigung anheben (z. B. L 0,74 / S 1,32), sonst wirken die Dächer ausgewaschen.
5. Fassaden: Liefert LoD2 keine Farben. Also: Paletten je Stil (Altstadt/Wohnhaus, modernes Wohnen/Büro, Gewerbe/Halle, Kirche/Turm, einfache Schuppen) plus deterministischen Hash je Haus, Helligkeit um ±6 % streuen. Niemals behaupten, Fassadenfarbe sei amtlich.
6. Stilregeln aus Funktion, Dachform, Höhe, Grundfläche und OSM-Wahrzeichen (Kirche, Turm, Rathaus): kleine flache Schuppen/Garagen schlicht, Kirchen mit Turmdach hoch und hell, Altstadthäuser warm (Ocker, Creme, Salbei, Rost), moderne Bauten kühl, Gewerbe blau/grau/beige.
7. Speicher sparsam kodieren: quantisierte Ganzzahlen, Differenzen in base36, zwei getrennte Cursor für x/z und y, Daten in mehrere JS-Dateien (je ~250–300 KB) aufteilen. Generator deterministisch bauen; reproduzierbar auf GitHub Actions.

## 3. Three.js-Renderer
- Wand: senkrechte Vierecke, UV u = (Länge/Bucht + Versatz)/4, v = y/(Geschosshöhe*4); Normale per Umlaufrichtung vom Hausmittelpunkt weg drehen, sonst schwarze Wände.
- Dach: XZ-Triangulation mit Löchern (Earcut oder eigene Ohr-Methode), nur Flächen mit Normale nach oben, Vertexfarbe = Dachfarbe.
- Fassadentextur: eine Canvas-Kachel 512x512 mit 4 Fensterachsen × 4 Geschossen, Putz fast weiß, Fenster dunkel mit Sprossen und Fensterbänken; `map` für Farbe, `emissiveMap` mit zufällig erleuchteten Fenstern für Nacht (an Häuserfarbe koppeln, damit beleuchtete Fassaden nicht grau werden).
- Jede Hausfarbe als Vertexfarbe (Material mit `vertexColors`), ein Materialsatz pro Stil, alles in Chunks bauen (Bounding-Box, Laden/Entladen wie die bestehende Welt).
- Bestehende Architektur (HUD, Minimap, Koordinaten, Fahrphysik, Steuerung) unangetastet lassen und nur dieWelterzeugung austauschen.

## 4. Wahrzeichen prüfen
- Höhen gegen OSM-Wahrzeichen abgleichen (z. B. Münster, Rathaus, Kirchen, Türme) und in der Tabelle dokumentieren. Erkennbare Türme automatisch als Kirche/Turm stilisieren.
- Sichtprüfung bei Tag und Nacht, mindestens ein Startpunkt an bekannter Adresse und ein Blick in die Altstadt.

## 5. Fallstricke
- Hash-Funktionen mit `>>> 0` abschließen, sonst negative Vorzeichen bei Modulo.
- 3D-Flächen für Filter nutzen; beim Dekodieren Cursor teilen, sonst verschieben sich Grundrisse.
- WMS-Bilder über 3680 px lehnen manche Server ab; Bounding-Box passend setzen.
- GitHub-Workflows mit GITHUB_TOKEN dürfen keine Workflow-Dateien pushen; Workflow-Änderungen getrennt einspielen.
- APK-Signatur: fester Keystore im Repo, sonst „App nicht installiert“ beim Update.

## 6. Abnahme
- Anzahl Häuser, Flächen, Häuser mit Dachfarbe aus Luftbild ausgeben.
- Generator-Laufzeit, Paketgröße, keine Konsolenfehler im Browser, Fahraufnahme durch Altstadt bei Tag und Nacht.
- Klar sagen, was amtlich ist (Geometrie, Höhen, Dachform, Dachfarbe, Adresse) und was gestaltet (Fassadenfarbe, Fenster, Details).
