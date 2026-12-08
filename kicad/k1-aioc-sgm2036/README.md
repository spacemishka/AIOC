# k1-aioc-sgm2036 — Variante mit 2 × SGM2036-3.3

Zweiter Entwurf von `k1-aioc`, weil **MIC5330-SSYML-TR (C144168) und die ganze
MIC5330/MIC5332-Familie bei JLCPCB nicht lieferbar** ist.

## Bestückung

| Referenz | Bauteil | Gehäuse | LCSC | Bestand (18.11.2026) |
|---|---|---|---|---|
| U1, U3 | TLV73333PDBVR | SOT-23-5 | C32445874 | 475 (JLC), 300 mA |

- **U1** = digitale Schiene (+3V3, 300 mA), **U3** = analoge Schiene (über FB1 → +3.3VA).
- Pins (UDFN-1×1-4L): 1 = OUT, 2 = GND, 3 = EN, 4 = IN, 5 = EP (GND).
- C3 war der BYP-Kondensator des MIC5330/5332 und liegt jetzt als zusätzlicher
  Eingangskondensator an /VIN.
- Beide Regler sitzen am alten U1-Platz (105,5 / 93,9 mm und 105,5 / 95,5 mm), U1 auf
  F.Cu, 180° gedreht; kurze Wege zu C6 (Eingang), C4 (+3V3) und C5/FB1 (analog).

## Entwurfsregeln: 0,15 mm statt 0,2 mm

Der Slot zwischen C3/C6, C5/FB1 und C4 ist 2,6 × 3,4 mm groß. Zwei Bausteine mit
0,65-mm-Raster passen dort nur hinein, wenn Abstand und Leiterbahnbreite auf **0,15 mm**
gesetzt werden (`kicad_pro` → `net_settings.classes[0].clearance` und
`board.design_settings.rules.min_clearance/min_track_width`).
JLCPCB kann 0,127 mm — 0,15 mm liegt sicher darüber. Das Original lief mit 0,2 mm.

## Stand der Prüfung

- **ERC**: 94 Verletzungen — identisch zur Ausgangsdatei (Basis 93, +1 zusätzliches
  GND-Symbol, das dieselbe Lib-Mismatch-Warnung erzeugt wie alle anderen GND-Symbole).
- **Netzliste**: 50 statt 49 Bauteile; /VIN an U1.4/3 und U3.4/3, +3V3 an U1.1,
  V3V3A (= FB1.2 + C5.1) an U3.1, GND an U1.2/5 und U3.2/5. Footprint UDFN überall.
- **DRC**: 0 unconnected, keine Kurzschlüsse, keine Clearance-Fehler.
  Gegenüber dem Original (84 Verletzungen): −1 Clearance (Verbesserung),
  +3 starved_thermal (EP-Pads der 1×1-Regler, gleiche Klasse wie 10 bestehende),
  +2 solder_mask_bridge (Artefakt des Zone-Refills durch KiCad 10 auf der B-Seite),
  +2 track_dangling (kurze Stiche im Reglerbereich ohne Funktion).
- **BOM/CPL**: `jlcpcb/production_files/` neu erzeugt (U1/U3 als eine BOM-Zeile,
  CPL-Zeilen aus dem Board gerechnet, Mid-X/Y im Montagerahmen).

## Fertigungsdaten (`jlcpcb/production_files/`)

| Datei | Inhalt |
|---|---|
| `GERBER-k1-aioc-sgm2036.zip` | 2× Cu, 2× Paste, 2× Silkscreen, 2× Mask, Edge_Cuts, Job, PTH/NPTH-Bohrung |
| `BOM-k1-aioc-sgm2036.csv` | 17 Zeilen, **45 Designatoren — deckungsgleich mit der CPL** |
| `CPL-k1-aioc-sgm2036.csv` | 45 SMD-Bauteile, mm vom Nullpunkt unten links, Top/Bottom |
| `PRODUCTION-k1-aioc-sgm2036.zip` | alles zusammen für die Ablage (JLC lädt getrennt hoch) |

Regel für den JLC-Upload: **jeder Designator der BOM muss in der CPL stehen** — sonst
bricht der Bestückungsdialog mit „data missing" ab. Deshalb sind die nicht bestückten
und die handgelöteten Teile bewusst aus der BOM entfernt:

| Referenz | Teil | Grund |
|---|---|---|
| J2 | Stiftleiste 1×07 RM 1,27 THT | Handlötung, SMT-Bestückung unmöglich |
| D3, D4 | LED 0603 | N.M., nicht bestückt |
| H1, H2 | Tooling-Holes | keine Bauteile |

Diese Teile stehen weiterhin im Schaltplan und auf dem Board — sie fehlen nur in der
Bestückungs-BOM. U2 wurde auf **C1337334 (STM32F373CBT6)** korrigiert; die alte Nummer C94046 war der
STM32F302CBT6. D1 (grüne LED) war mit C72043 nicht lieferbar und ist jetzt
**C2986031 (Everlight 19-217/GHC-YN1P2B18X/6T)** — gleiche Serie und Farbe wie das
Original, 18.711 Stück am Lager.

## Offene Punkte

- Die zwei verbleibenden `track_dangling`-Warnungen sind Stiche ohne Gegenstück; sie
  stören die Fertigung nicht, können aber im Layout noch gelöscht werden.
- Vor der Bestellung im JLC-Dialog die Teilevorschau für U1/U3 prüfen (1×1-mm-Gehäuse,
  0,65-mm-Raster, MSL 1).

## Umbau auf SOT-23-5 (18.11.2026)

Weil es bei TME kein LDO im 1×1-mm-Gehäuse gibt, ist die Platine links um **5 mm
verbreitert** (jetzt **26,0 × 31,6 mm**) und die beiden Regler sitzen als SOT-23-5 in
einem neuen Streifen (x 98,5…103,5). Das Gehäuse muss dafür angepasst werden.

- U1 = digitale Schiene (+3V3), U3 = analoge Schiene (V3V3A → FB1 → +3.3VA)
- Pinbelegung TLV73333 SOT-23-5: 1 = IN, 2 = GND, 3 = EN, 4 = NC, 5 = OUT
- Symbol im Schaltplan entsprechend umnummeriert (1 = IN, 5 = OUT, 4 = NC)
- Lokale Stützkondensatoren direkt an jedem Regler: **C17** und **C18** am Eingang
  (VIN), **C19** an +3V3, **C20** an V3V3A — je 4,7 µF 0603 (C19666). Zusammen mit den
  vorhandenen C3/C6/C4/C5 sitzen die Puffer damit unmittelbar am Regler.
  BOM und CPL haben jetzt 49 Designatoren (vorher 45).
- GND: die Regler-Pads liegen in der GND-Fläche; U2.35 (vorher thermisch knapp)
  hat ein kleines Füllfeld mit direkter Anbindung bekommen

Prüfstand nach dem Umbau: **kein unverbundenes Pad**, keine Kurzschlüsse, keine
Clearance-Fehler. 91 DRC-Meldungen (Original 84): 44 lib_footprint_mismatch (Bibliothek
vs. Board, vorbestehend), 14 starved thermal, 8 hole_clearance, 8 text_height,
7 Courtyard-Überlappungen, 5 solder mask bridge, 2 silk_edge, 2 silk_overlap,
1 footprint_type_mismatch. **Keine verwaisten Leiterbahnstiche und keine hängende Via
mehr** — die fünf Reste aus dem UDFN-Layout (1,90 / 0,97 / 0,59 / 0,05 mm Leiterbahn und
eine V3V3A-Via bei 105,05/96,55) sind am 23.11.2026 entfernt. Offen bleibt die eine
Meldung „Zone-zu-Zone" für das GND-Füllfeld unter U2.35: das Pad ist angebunden (kein
unconnected-Pad), KiCad zählt die beiden gleichnamigen Flächen trotzdem als getrennt.

ERC 100 (vorher 94): die vier neuen GND-Symbole erzeugen dieselbe
lib_symbol_mismatch-Warnung wie alle anderen.

## MCU: STM32F373CCT6 statt CBT6 (18.11.2026)

TME führt nur den **STM32F373CCT6** (LCSC **C89403**, 170 Stück), deshalb ist er jetzt
der Haupttyp; der CBT6 (C1337334) bleibt als billigere Alternative notiert.

| Typ | Flash | SRAM | LCSC | JLC-Lager | Preis |
|---|---|---|---|---|---|
| STM32F373CCT6 | 256 kB | 32 kB | C89403 | 170 | 8,4664 $ |
| STM32F373CBT6 | 128 kB | 32 kB | C1337334 | 500 | 5,2395 $ |

Beide LQFP-48 7×7, identische Pinbelegung, gleiche Peripherie (3× 16-Bit-SDADC,
12-Bit-SAR, 3 DAC, Comparatoren), gleiches Errata-Dokument ES0189 — **kein Layoutwechsel**,
nur Wert und Bestellnummer geändert (Schaltplan, project.db, BOM, CPL).

Der zusätzliche Flash ist frei: das Linker-Skript des AIOC bleibt bei 128 kB und läuft
unverändert. Wer ihn nutzen will, stellt im Firmware-Projekt auf das
`STM32F373CCTx`-Linker-Skript um (FLASH 256K, Page 2 kB) — sinnvoll für Doppel-Puffer
bei Einstellungen, ein zweites Images für DFU-Updates oder mehr Debug-Text.

## Bestückungsplan zum manuellen Aufbau (23.11.2026)

Die gefertigte Platine trägt **keine Bauteilbezeichner** — im Board sind alle 54
Referenzen auf `hide yes` gesetzt, sie werden also nicht auf den Seidendruck geplottet.
Für die Handbestückung gibt es deshalb Bilder mit allen Bezeichnern:

| Datei | Inhalt |
|---|---|
| `review/k1-aioc-sgm2036/bestueckungsplan_top.png` | ganze Platine, alle 54 Referenzen + Legende |
| `review/k1-aioc-sgm2036/bestueckungsplan_zoom_ldo.png` | links: U1/U3, C17–C20, J2, Ein-/Ausgangsfilter |
| `review/k1-aioc-sgm2036/bestueckungsplan_zoom_oben.png` | oben: USB-C J1, H1, R6/R7, C11, R1/R5/R8/R9/C10/C14 |
| `review/k1-aioc-sgm2036/bestueckungsplan_zoom_unten.png` | unten: U2, LEDs, Y1, Q1, restliche Passive |
| `review/k1-aioc-sgm2036/bestueckungsplan.pdf` | alle vier Seiten zum Ausdrucken |

Orientierung: oben der USB-C-Stecker, links der 5-mm-Streifen mit den beiden Reglern,
in der Mitte die MCU U2, unten Quarz und Transistor. D3/D4 (N.M.) liegen deckungsgleich
auf D1/D2 — es sind Alternativ-Footprints, bestückt werden nur D1 (grün) und D2 (rot).

Für die nächste Revision: Referenzen der Footprints auf `F.SilkS` sichtbar schalten
(`fp.Reference().SetVisible(True)`), dann steht der Bezeichner direkt auf der Platine.

## Interaktives Bestückungs-Tool (23.11.2026)

`review/k1-aioc-sgm2036/bestueckung.html` — eine einzelne HTML-Datei, die im Browser
per Doppelklick läuft (kein Server, kein Internet; die Board-Geometrie ist eingebettet).

- **Auswahlliste (Dropdown)** oben in der Seitenleiste, nach Bauteilart gruppiert:
  Kondensatoren, Widerstände, ICs, LEDs, Steckverbinder, Transistoren, Quarz, Ferrite, Bohrungen
- zusätzlich Suche/Liste und Klick direkt auf das Bauteil in der Zeichnung
- Auswahl zoomt auf das Teil und blendet alles andere aus
- Detail: Wert, Gehäuse, Position in mm, Drehung, Netze an den Pads
- Klick direkt auf ein Bauteil in der Zeichnung wählt es ebenfalls aus, Esc hebt auf
- Mausrad = Zoom, ziehen = verschieben, „Zoom zurück" = Gesamtansicht
- Schalter: Leiterbahnen ein/aus, Bezeichner ein/aus, Filter alle/bestückt/N.M./0603
- Platine wird als geschlossene Kontur gezeichnet (Aussparung am USB-Stecker wird abgezogen)
- Pin 1 ist bei U1–U3, J1, Q1 und den LEDs rot markiert

Neu erzeugen (falls sich das Board ändert), Werkzeuge liegen in
`review/k1-aioc-sgm2036/tools/`:

1. `KiCad/python.exe export_board_json.py` → liest die `.kicad_pcb`, schreibt `board.json`
2. `python build_bestueckung.py` → setzt `board.json` ins Template, schreibt `bestueckung.html`

## Interaktiver Bestückungsplan mit InteractiveHtmlBom (07.12.2026)

Das KiCad-Plugin **InteractiveHtmlBom** (github.com/openscopeproject/InteractiveHtmlBom) ist
installiert unter
`C:\Users\peter\Documents\KiCad\10.0\scripting\plugins\InteractiveHtmlBom`.
Nach einem Neustart von KiCad erscheint es im PCB-Editor unter *Werkzeuge → Externe Plugins*
(„Generate Interactive BOM").

Fertige Datei zum direkten Aufrufen im Browser:
`review/k1-aioc-sgm2036/ibom-k1-aioc-sgm2036.html` (223 KB, eigenständig, ohne Internet).

Bedienung: BOM-Tabelle links mit Häkchen für *Sourced* (eingekauft) und *Placed* (bestückt),
Suchfeld *Ref lookup* für einzelne Bezeichner, *Filter* z. B. nach `4.7u`; Klick auf eine
Referenz hebt genau dieses Bauteil auf der Platine hervor, Klick auf die Zeile die ganze
Wertgruppe. Rechts oben umschaltbar zwischen Bestückungsseite (F), beidseitig (FB), Rückseite
(B), Fertigungslage, Seidendruck und Netzen.

Neu erzeugen: Doppelklick auf `review/k1-aioc-sgm2036/ibom-neu-erzeugen.cmd`
(ruft KiCads Python mit gesetztem `INTERACTIVE_HTML_BOM_NO_DISPLAY=1` auf).

## Orientierung der LEDs D1/D2 (07.12.2026)

Bild: `review/k1-aioc-sgm2036/dioden_orientierung.png`

| | Gehäuse | Pad 1 = Kathode | Pad 2 = Anode | Lage |
|---|---|---|---|---|
| D1 grün | LED_0603 | X = 104,71 (links) | X = 106,29 (rechts) | 0° |
| D2 rot | LED_0603 | X = 106,29 (rechts) | X = 104,71 (links) | 180° gedreht |

Beide LEDs liegen **absichtlich antiparallel** zwischen U2 Pin 46 und R15 (100 Ω) nach
U2 Pin 45. Pin 46 HIGH + Pin 45 LOW → D1 grün; Pin 45 HIGH + Pin 46 LOW → D2 rot.
Werden sie verkehrt eingelötet, funktioniert die Platine, zeigt aber Grün und Rot vertauscht.

Auf dem Seidendruck markiert die geschlossene Klammer des Footprints die Kathodenseite.
Am Bauteil selbst ist die Kathode die Seite mit Querbalken bzw. Markierung (Datenblatt);
im Zweifel mit dem Diodentest des Multimeters prüfen (rot an Anode → ca. 1,8–2,0 V).

### D3 und D4

Deckungsgleiche Dubletten unter D1/D2 (gleiche Position, gleiche Netze, gleiches Gehäuse):

- Wert `N.M.`, Attribut **Exclude from BOM** gesetzt
- **keine Lötstoppöffnung** — die Pads liegen unter dem Lötstopplack, man kann dort nichts löten
- kein Seidendruck

Sie sind also nicht bestückbar und nicht Teil der Bestellung. Würde man sie doch verwenden
(etwa nach Freischaben der Maske), gälte dieselbe Orientierung wie bei ihrem Zwilling:
**D3 wie D1** (Kathode links), **D4 wie D2** (Kathode rechts) — gleiche Drehung, gleiche
Pad-Netze.
