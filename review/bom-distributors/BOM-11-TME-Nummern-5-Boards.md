# TME-Bestellnummern zum Abgleich — Bedarf für 5 Platinen

Stand: 23.11.2026 · Symbole und Preise aus der TME-Bestellung `order_36024960`
(Spalte „Symbol" = das, was TME in der Bestellübersicht anzeigt; „Hersteller-Nr." = MPN).

**Achtung beim Vergleich:** TME kürzt bei fünf Positionen das Symbol gegenüber der
Herstellernummer — wer nach dem Symbol sucht, findet das Teil, wer nach der MPN sucht,
findet es bei TME nicht:

| Symbol (TME) | Herstellernummer | |
|---|---|---|
| `RC0603FR-071K5` | RC0603FR-071K5L | L fehlt |
| `RC0603FR-07100R` | RC0603FR-07100RL | L fehlt |
| `C1608C0G1H472JAA` | C1608C0G1H472J080AA | 080 fehlt |
| `532G-8.000MDHK-T` | QT532G-8.000MDHK-T | QT fehlt |
| `BC847BS.115` | BC847BS,115 | Komma → Punkt |

## Positionen für das Board (5 Platinen)

| TME-Symbol | Herstellernummer | Hersteller | Wert | Referenzen | /Pl | 5 Pl | bestellt | fehlt | EUR/Stk |
|---|---|---|---|---|---|---|---|---|---|
| `CL10A475KO8NNNC` | CL10A475KO8NNNC | SAMSUNG | 4,7 µF X5R 0603 | C4,C5,C6,C7,C10,C13,C14,C17,C18,C19,C20 | 11 | 55 | 35 | **20** | 0,0283 |
| `CC0603KPX7R9BB104` | CC0603KPX7R9BB104 | YAGEO | 100 nF 0603 | C3,C8,C9,C12,C15,C16 | 6 | 30 | 30 | – | 0,0363 |
| `CL10C220JB8NNNC` | CL10C220JB8NNNC | SAMSUNG | 22 pF C0G 0603 | C1,C2 | 2 | 10 | 10 | – | 0,0333 |
| `C1608C0G1H472JAA` | C1608C0G1H472J080AA | TDK | 4,7 nF C0G 0603 | C11 | 1 | 5 | 10 | – | 0,0772 |
| `RC0603FR-071K5` | RC0603FR-071K5L | YAGEO | 1,5 k 0603 | R1,R4,R10,R11,R18,R19 | 6 | 30 | 30 | – | 0,0151 |
| `RC0603FR-07100R` | RC0603FR-07100RL | YAGEO | 100 R 0603 | R3,R8,R9,R15,R17 | 5 | 25 | 25 | – | 0,0171 |
| `AC0603FR-075K1L` | AC0603FR-075K1L | YAGEO | 5,1 k 0603 | R5,R6,R7,R14,R16 | 5 | 25 | 25 | – | 0,0106 |
| `ERJ3EKF22R0V` | ERJ3EKF22R0V | PANASONIC | 22 R 0603 | R12,R13 | 2 | 10 | 10 | – | 0,0123 |
| `CRCW06034K70FKEA` | CRCW06034K70FKEA | VISHAY | 4,7 k 0603 | R2 | 1 | 5 | 10 | – | 0,0159 |
| `BLM18AG601SN1D` | BLM18AG601SN1D | MURATA | 600 Ω@100 MHz 0603 | FB1,FB2 | 2 | 10 | 10 | – | 0,0829 |
| `532G-8.000MDHK-T` | QT532G-8.000MDHK-T | QST | 8 MHz / 20 pF 5032 | Y1 | 1 | 5 | 5 | – | 0,6010 |
| `BC847BS.115` | BC847BS,115 | NEXPERIA | BC847BS SOT-363 | Q1 | 1 | 5 | 10 | – | 0,1060 |
| `LTST-C190KGKT` | LTST-C190KGKT | LITEON | LED grün 0603 | D1 | 1 | 5 | 10 | – | 0,0712 |
| `LTST-C190KRKT` | LTST-C190KRKT | LITEON | LED rot 0603 | D2 | 1 | 5 | 10 | – | 0,1047 |
| `TLV73333PDBVR` | TLV73333PDBVR | TEXAS INSTRUMENTS | LDO 3,3 V SOT-23-5 | U1,U3 | 2 | 10 | 10 | – | 0,0952 |
| `STM32F373CCT6` | STM32F373CCT6 | STMicroelectronics | MCU LQFP-48 | U2 | 1 | 5 | 5 | – | 6,5800 |
| `USB4105-GF-A` | USB4105-GF-A | GCT | USB-C 16P | J1 | 1 | 5 | 5 | – | 0,6450 |
| **(keine)** | – | – | Stiftleiste 1×7 / 1,27 mm THT | J2 | 1 | 5 | 0 | **5** | – |

## J2 — fehlt in der Bestellung

Stiftleiste 1×7, Raster 1,27 mm, THT, gerade. Bei TME liegt sie in der Kategorie
„Stiftleisten 1,27 mm THT" (z. B. Fischer Elektronik SLVW-Serie, 7-polig, THT);
das genaue TME-Symbol konnte ich nicht verifizieren, weil TME meine Abfragen blockt.

- TME-Katalog: <https://www.tme.eu/de/katalog/stiftleisten-und-buchsen_112937/>
  (Filter: Raster 1,27 mm, 1×7, Montage THT)
- Sicher belegbar: LCSC **C22438104** (HX PZ1.27-1x7P ZZ, 8.714 Stück, 0,0545 USD)

## Symbole in der Bestellung, die nicht zum Board gehören

`BAT54W-TP` (50) · `CL10B472KB8NNNC` (10, 4,7 nF X7R — C11 ist durch den TDK C0G gedeckt)
· `CE-470/35PHT-Y` → EWH1VM471G16OT (10) · `CE-470/25PHT-Y` → EWH1EV471G16OT (10)
· `EEUFR1E470B` (3) · `3296W-1-504LF` (6) · `ACCU-2/3AA60/JJJ` → J-2/3AA600 (3)
· `USBLC6-2SC6Y` (5)
