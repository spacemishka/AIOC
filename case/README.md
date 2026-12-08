# Gehäuse für die AIOC (Variante k1-aioc-sgm2036)

Neu gebaut am 08.12.2026, weil die Platine durch die SGM2036/TLV73333-Umstellung auf
**26,07 × 31,60 mm** gewachsen ist. Das vorhandene Gehäuse (`AIOC_BOTTOM.stl`,
`AIOC_TOP.stl`) stammt aus einem Fusion-360-Entwurf für die schmalere Ursprungsplatine
(25,5 × 34 × 11 mm) und passt in der Breite nicht mehr – deshalb kein Flickwerk am Mesh,
sondern ein parametrisches Modell.

## Dateien

| Datei | Inhalt |
|---|---|
| `gehaeuse.py` | Quelle: parametrisches FreeCAD-Skript (alle Maße oben im Kopf) |
| `AIOC_CASE_BOTTOM.stl` | Unterschale, binaeres STL, 2.519 mm³ |
| `AIOC_CASE_TOP.stl` | Deckel, binaeres STL, 1.521 mm³ |
| `AIOC_CASE.FCStd` | FreeCAD-Datei zum Weiterbearbeiten |
| `vorschau_*.png` | Vorschaubilder (Renderer ohne externe 3D-Bibliothek) |
| `AIOC_BOTTOM.stl`, `AIOC_TOP.stl` | altes Gehäuse für die schmalere Platine – passt nicht mehr |

## Maße

    Außenmaß                 29,00 × 34,50 × 12,10 mm
                             (Höhe hängt an den Klinkensteckern, siehe unten)
    Wandstärke                1,50 mm
    Bodenplatte               1,40 mm
    Platinenauflage           2,00 mm über Boden (0,60 mm Luft unter der Platine)
    Innenhöhe über Platine    7,10 mm  (USB-C braucht 3,40; TRS-Stecker mehr)
    Spiel Platine/Wand        0,30 mm
    Auflagekante             0,80 mm breit, ringsum
    Deckel                    1,40 mm Platte + 1,60 mm umlaufender Rand
    Deckelrand/Innenwand      0,10 mm Spiel, vier Rastrippen mit 0,10 mm Presssitz

Der Gehäuseumriss folgt exakt dem Platinenumriss aus `Edge.Cuts` (versetzt um die
Wandstärke): 26 mm breit am unteren Teil, 21 mm an der USB-Stirnseite, mit der
45°-Schräge und den beiden Radius-Ecken. Damit schließt das Gehäuse überall mit der
Platine ab, statt als Rechteck überzustehen.

## Öffnungen

| Öffnung | Lage | Zweck |
|---|---|---|
| USB-C-Fenster | Stirnseite, u 8,30–17,70, ab z 4,05 | J1 durchstecken |
| Klinkenöffnungen | rechte Längsseite, v 12,0 und v 28,0, Ø 6,2 | TRS-Stecker 2,5 mm + 3,5 mm |
| LED-Fenster | Deckel, u 6,05–7,95, v 22,75–25,55 | D1 grün / D2 rot sichtbar |
| Diffusor-Aussparung | Deckelunterseite, 4,2 × 4,2 × 0,7 mm | optional Milchglas-/Klebeband-Scheibe einkleben |

**Alle Wandöffnungen sind nach oben offen** (Schlitze bis zur Deckelkante). Das ist keine
Kosmetik: die TRS-Stecker sind auf die Platine gelötet und stehen seitlich heraus, also
muss die bestückte Platine von oben in die Schale fallen können. Der Deckel schließt die
Schlitze anschließend ab.

Der Programmierstecker **J2 bleibt ohne Öffnung**. Zum Flashen den Deckel abnehmen
(er ist nur gesteckt) oder die DFU-Runtime über USB benutzen.

## Drucken

* 0,4 mm Düse, 0,20 mm Schicht, 3 Perimeter, 15–20 % Infill
* **keine Stützen nötig**: Unterschale mit dem Boden nach unten, Deckel mit der
  Deckfläche nach unten drucken (Rand und Rastrippen zeigen dann nach oben)
* PLA oder PETG; PETG rastet etwas satter
* Material: Unterschale ≈ 2,5 cm³, Deckel ≈ 1,5 cm³ – zusammen rund 10 g

## Montage

1. Platine mit den bereits angelöteten TRS-Steckern von oben einlegen: Stecker in die
   beiden Klinkenschlitze, USB-C-Buchse in das Stirnfenster, dann auf die Auflagekante
   absenken.
2. Deckel aufsetzen, vorne zuerst, hinten eindrücken – die vier Rastrippen halten ihn.
3. Nur wenn es dauerhaft zu sein soll: Deckel zusätzlich mit einem Tropfen Kleber sichern.

## Modell ändern

Alle Maße stehen als Konstanten am Anfang von `gehaeuse.py`. Nach einer Änderung:

    "C:/Program Files/FreeCAD 1.1/bin/FreeCADCmd.exe" D:/Hamradio/AIOC/case/gehaeuse.py

Das Skript schreibt die STLs und die FCStd-Datei neu.

## Klinkenöffnungen einstellen

Oben im Skript:

    JACKS = [
        (12.0, 6.2),        # (v-Mitte ab USB-Kante, Bohrungsdurchmesser)
        (28.0, 6.2),
    ]
    JACK_AXIS = 2.5         # Höhe der Steckerachse über der Platinenoberkante
    JACK_BODY_D = 8.0       # größter Durchmesser des Steckerkörpers (Platz im Gehäuse)

`v` wird von der USB-Stirnkante nach hinten gemessen. Aus `JACK_AXIS`, `JACK_BODY_D` und
dem größten Durchmesser berechnet das Skript die Gehäusehöhe automatisch: es muss der
Steckerkörper hineinpassen und über der oberen Bohrungskante noch Wand stehen bleiben.

## Prüfungen (08.12.2026)

* 26 Punkt-in-Körper-Tests gegen das FreeCAD-Modell: alle bestanden
  (Boden, Auflagekante, Wände, alle drei Öffnungen inkl. Gegenprobe, dass USB-Fenster
  und Kabelschlitz nicht vertauscht sind, Deckelrand, Rastrippen)
* beide STLs geschlossen: 0 nicht-manifold Kanten, Volumen stimmt mit FreeCAD überein
* Klinkenbohrungen je 21 Punkte im Querschnitt geprüft: durchgehend offen, keine Reste
* Innenhöhe 4,40 mm gegen 3,40 mm höchste Bauteilkante (USB-C) → 1,0 mm Luft
