# Distributor-BOMs für k1-aioc-sgm2036

Stand: 18.11.2026. Quelle der Bauteilliste: `kicad/k1-aioc-sgm2036/jlcpcb/project.db`
(50 Bauteile, 20 BOM-Zeilen, ohne nicht bestückte Teile).

| Datei | Inhalt |
|---|---|
| `BOM-1-LCSC-JLCPCB.csv` | **Upload-Datei**: Comment, Designator, Footprint, LCSC Part #, Quantity — 17 Zeilen, kommagetrennt, keine N.M.-/Handlötzeilen |
| `BOM-1a-LCSC-Details.csv` | dieselben 17 Zeilen mit MPN, Hersteller, Lager, Preis, JLC-Typ, Beschreibung |
| `BOM-1b-LCSC-Bestellliste.csv` | LCSC Part #, Quantity + Infospalten; Summe 6,46 $ |
| `BOM-5-TME-Bestellung.csv` | **Bestellplan TME**: 16 Positionen, alles außer U1/U3 und J2 |
| `BOM-6-LCSC-nur-Regler.csv` | **Bestellplan LCSC**: nur C81114 (U1/U3), weil UDFN-1×1 nur dort |
| `BOM-1d-Mindestmengen.csv` | je Teil: Stück/Platine, LCSC-MOQ, JLCPCB-Mindest-Bestückungsmenge und wie viele Platinen nötig sind |
| `BOM-1c-Handloetung-NM.csv` | J2, D3/D4, H1/H2 — alles, was nicht in die Bestückung gehört |
| `BOM-0-Uebersicht.csv` | eine Zeile pro Bauteil, zeigt welcher Lieferant was hat |
| `BOM-2-Digi-Key.csv` / `BOM-3-TME.csv` / `BOM-4-Arrow.csv` | Artikelnummer + Link je Lieferant |

Alle Dateien kommagetrennt (LCSC-Import verlangt Komma), UTF-8 mit BOM.

**Regel für den LCSC-/JLC-Import:** Nur Bauteile mit LCSC-Nummer dürfen in die Datei.
Zeilen mit `N.M.`, `ToolingHole` oder ohne LCSC-Nummer erzeugen genau den Fehler
„Keine Übereinstimmung gefunden" — sie stehen deshalb ausschließlich in `BOM-1c`.

Die Spalte **Anzahl/Quantity** ist die Stückzahl für eine Platine (45 SMT-Teile,
mit J2 46). J2 ist Handlötung und taucht in keiner Upload-Datei auf.

## Status-Spalte

- **exakt** — genau diese Herstellernummer gibt es dort, Link führt zur Produktseite.
- **ersatz** — elektrisch passender Ersatztyp, **nicht baugleich** (Gehäuse/Serie
  abweichend). Vor Bestellung prüfen.
- **nicht im Sortiment / nicht verifiziert** — dort nicht gefunden; der Link ist eine
  Suchabfrage. Teile dieser Zeilen kommen von LCSC/JLC.

**Lager und Preise sind nur für LCSC/JLCPCB live geprüft** (offizielle JLC-API).
Digi-Key, Arrow und TME blocken automatisierte Abfragen (Cloudflare bzw. HTTP/2-Fehler),
deshalb stehen dort Artikelnummer und Link, aber kein Lagerbestand.

## Wichtigste Ergebnisse

1. **U1/U3 (SGM2036-3.3 im UTDFN-1×1) gibt es nur bei LCSC/JLCPCB** — C81114, 14.349 Stück,
   0,26 $. TME führt die 3,3-V-Version nur im SOT-23-5 (`SGM2036-3.3YN5G/TR`), Arrow nur
   ADJ-/SOT-23-5-Varianten. Wer bei Digi-Key/Arrow/TME kaufen will, muss auf SOT-23-5
   umlayouten (Variante B des Projekts).
2. **U2 ist im Projekt falsch hinterlegt.** Die BOM führte `C94046` = **STM32F302CBT6**,
   der Schaltplan sagt `STM32F373CBTx`. Der AIOC braucht den F373 (16-Bit-SDADC).

**Stand 18.11.2026:** Haupttyp ist jetzt der **STM32F373CCT6 (C89403)** — TME führt nur
diesen, LCSC hat 170 Stück (8,4664 $). Pin- und footprintgleich zum CBT6, nur 256 kB statt
128 kB Flash (SRAM unverändert 32 kB). Der CBT6 (C1337334, 500 Stück, 5,2395 $) bleibt als
billigere Alternative in BOM-0/BOM-1a notiert.
   Richtige LCSC-Nummer: **C1337334** (STM32F373CBT6, 445 Stück, 5,24 $). TME-Alternative:
   STM32F373CCT6 (256 kB Flash, pinkompatibel).
3. **D1 (grüne LED) war bei JLC nicht lieferbar** (C72043, 0 Stück) und ist jetzt auf
   **C2986031 = Everlight 19-217/GHC-YN1P2B18X/6T** umgestellt: gleiche Serie, gleiche
   Farbe (GHC, emerald green 520–535 nm) und gleiches 0603-Gehäuse wie das Original
   19-217/GHC-YR1S2/3T, 18.711 Stück, 0,0435 $. D1 liegt antiparallel zu D2, deshalb
   zählt die Polarität — gleiche Serie heißt gleiche Kathodenmarkierung.
4. **Passive:** UNI-ROYAL-Resistoren führt TME unter der Originalnummer; bei Digi-Key/Arrow
   steht dafür die Yageo-Kreuzreferenz RC0603FR-07… im BOM. Die Samsung-Kondensatoren gibt
   es bei allen vier.
5. **J1:** das Wertfeld im Projekt sagt `USB4105-GF-A`, die LCSC-Nummer C2988369 ist
   `GT-USB-7010ASV` (G-Switch). Digi-Key/TME-Ersatz: GCT USB4085-GF-A.

## Summe (JLC-Preise, eine Platine)

Bauteile: **6,44 $** (ohne Bestückungskosten). Größte Posten: STM32 5,24 $,
2 × SGM2036 0,52 $, Quarz 0,25 $.

## Mindestmengen

LCSC hat auf allen 17 Teilen **MOQ 1** — beim reinen Teilekauf gibt es keine
Mindestmenge. Die Meldung kommt von der Bestückung: JLCPCB verlangt je Bauteil eine
Mindest-Bestückungsmenge (`leastPatchNumber`).

| Bauteil | Stück/Platine | JLCPCB-Minimum | Platinen bis Minimum |
|---|---|---|---|
| R2 (4.7K), C11 (4.7nF), D2 (rote LED) | 1 | 20 | **20** |
| R12/R13, C1/C2, FB1/FB2 | 2 | 20 | 10 |
| R1..R19 (1.5K, 100R, 5.1K), 100n | 5–6 | 20 | 4 |
| 4.7 µF (7×) | 7 | 20 | 3 |
| Y1, Q1, D1, U1/U3 | 1–2 | 5 | 5 (U1/U3: 3) |
| J1 (USB-C) | 1 | 2 | 2 |
| U2 (STM32) | 1 | – | 1 |

**20 Platinen** erfüllen alle Mindestmengen. Bei weniger Platinen verlangt JLCPCB
einen Zuschlag für die fehlende Stückzahl. Alternative: R2, C11 und D2 selbst
bestücken (Handlötung), dann reichen 5 Platinen.

## Bestellplan (Weg 2: TME + LCSC)

Bei TME bestellbar (EU, kein Zoll, keine Einfuhrumsatzsteuer):

| Designatoren | TME-Symbol | Original | Status |
|---|---|---|---|
| R1..R19 (100R, 1.5K, 22R, 4.7K, 5.1K) | 0603WAF… | UNI-ROYAL, identisch | exakt |
| C1/C2, C3/C8/C9/C12/C15/C16, C4..C7, C10/C13/C14 | CL10C220J…, CC0603K…, CL10A475K… | Samsung/Yageo, identisch | exakt |
| Q1 | BC847BS,115 | Nexperia, identisch | exakt |
| J1 | **USB4105-GF-A** | war GT-USB-7010ASV (LCSC) | **exakt** — GCT-Teil, für das der Footprint gezeichnet ist |
| C11 | CL10B472KB8NNNC | 0603B472K500NT (Fenghua) | Ersatz, 4,7 nF 50 V X7R |
| FB1/FB2 | MMZ1608B601CTDH5 | GZ1608D601TF (Sunlord) | Ersatz, TDK 600 Ω@100 MHz, 500 mA statt 200 mA |
| D1, D2 | LTST-C190KGKT / LTST-C190KRKT | Everlight / KENTO | Ersatz, Lite-On, beide aus einer Serie → gleiche Polarität |
| Y1 | QT532S-8.000MAAK-T | X50328MSB2GI (YXC) | Ersatz, QST 8 MHz 20 pF 5032, ±30 ppm statt ±20 ppm |
| U2 | STM32F373CCT6 | STM32F373CBT6 | Ersatz, 256 kB statt 128 kB Flash, LQFP-48 pinkompatibel |

Nur bei LCSC: **U1/U3 = C81114** (SGM2036-3.3 im UTDFN-1×1). TME hat die 3,3-V-Version
nur als SOT-23-5 (`SGM2036-3.3YN5G/TR`), das passt nicht auf den UDFN-Footprint.

Handlötung/separat: **J2** Stiftleiste 1×07 RM 1,27 mm THT (kein MPN im Projekt).

## LDO-Vergleich (U1/U3)

| MPN | Gehäuse | Lager JLC | Preis | Wo | Drop-in? |
|---|---|---|---|---|---|
| SGM2036-3.3YUDH4G/TR (C81114) | UTDFN-1×1 | 14.349 | 0,26 $ | nur LCSC | Referenz |
| **TLV77333PDQNR (C22427618)** | X2SON-4 1×1 | 96 | 0,066 $ | Digi-Key, Arrow, Mouser, Farnell | **ja** |
| TPTLV77333PDQNR (C55191455) | DFN-4 1×1 | 10.000 | 0,061 $ | nur LCSC | ja (Tech-Public-Klon) |
| TLV77333PDBVR (C32445874) | SOT-23-5 | 475 | 0,057 $ | breit | nein, neues Layout |
| AP7365-33WG-7 (C150742) | SOT-25 | 2.888 | 0,30 $ | TME | nein, neues Layout |
| AP7365-33YG-13 (C5209393) | SOT-89-3 | 3 | 0,25 $ | TME | nein, kein EN-Pin |

Der **TLV77333PDQNR** ist pinkompatibel zum UTDFN-1×1-Footprint: Pin 1 OUT, 2 GND,
3 EN, 4 IN, 5 Thermalpad auf GND; Raster 0,65 mm, Thermalpad 0,48 mm. Pinanordnung
aus der TI-Zeichnung DQN0004A geprüft (1 links oben, 2 links unten, 3 rechts unten,
4 rechts oben) — deckungsgleich mit den Pads im KiCad-Footprint. Ein Wechsel ist eine
BOM-Zeile, kein Layout.

## AliExpress als Quelle für die MCU (Notiz 23.11.2026)

Beide F373-Varianten kosten dort 3,29 € (Nutzerangabe, nicht von mir verifiziert) — bei
LCSC 5,24 $ (CB) bzw. 8,47 $ (CC). Konsequenzen:

- Bei gleichem Preis immer den **CCT6** nehmen (256 kB Flash, gleiche Pins).
- JLCPCB bestückt im Standard-SMT nur eigene Lagerware; selbst gelieferte Teile heißt
  U2 selbst löten (LQFP-48, 0,5 mm Raster — Heißluft/Reichelt-Paste, Stencil empfohlen).
- Graumarkt-Prüfung: Marking und Datumscode ansehen, mit ST-Link/CubeProgrammer
  Device-ID (0x432 für die F373-Familie) und Flash-Größe auslesen; bei 128 kB statt
  256 kB ist es ein umetikettierter CB.

## Bedarf für 5 Platinen

`BOM-10-Bedarf-5-Boards.md` (+ `.csv`) rechnet den kompletten Materialbedarf für fünf
Platinen gegen die TME-Bestellung 36024960: 47,28 EUR netto Material (9,46 EUR/Platine,
davon 32,90 EUR MCU), 48,34 EUR bereits bestellt, 0,82 EUR Nachbestellung (20 × 4,7 µF,
5 × Stiftleiste 1,27 mm).
