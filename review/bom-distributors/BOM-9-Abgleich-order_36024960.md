# Abgleich TME-Bestellung 36024960 gegen die Platine k1-aioc-sgm2036

Stand: 23.11.2026 · Quelle der Bestellung: `jlcpcb/production_files/order_36024960 (1).csv`
(25 Positionen, TME-Format) · Bedarf aus `jlcpcb/project.db` (54 Positionen auf dem Board)

Annahme: **5 Platinen** (so bestellt: STM32 5×, USB-C 5×, Quarz 5×).

## Ergebnis: zwei Lücken

| Bauteil | pro Platine | 5 Platinen | bestellt | Status |
|---|---|---|---|---|
| 4,7 µF 0603 (CL10A475KO8NNNC) | 11 | 55 | 35 | **20 Stück fehlen** |
| Stiftleiste 1×7, 1,27 mm, THT (J2) | 1 | 5 | 0 | **nicht bestellt** |

Die 4,7-µF-Lücke kommt von den vier neuen Stützkondensatoren C17–C20: die Bestellung
rechnet mit 7 Stück pro Platine (C4, C5, C6, C7, C10, C13, C14) — das war der Stand vor
dem Umbau. Mit 35 Stück lassen sich 3 Platinen der neuen Version bestücken.

## Alles Übrige ist abgedeckt

| Bauteil | pro Platine | 5 Platinen | bestellt | Bestellposition |
|---|---|---|---|---|
| 1,5 k 0603 (R1,R4,R10,R11,R18,R19) | 6 | 30 | 30 | RC0603FR-071K5L |
| 100 R 0603 (R3,R8,R9,R15,R17) | 5 | 25 | 25 | RC0603FR-07100RL |
| 100 nF 0603 (C3,C8,C9,C12,C15,C16) | 6 | 30 | 30 | CC0603KPX7R9BB104 |
| 22 R 0603 (R12,R13) | 2 | 10 | 10 | ERJ3EKF22R0V |
| 22 pF 0603 (C1,C2) | 2 | 10 | 10 | CL10C220JB8NNNC |
| 4,7 k 0603 (R2) | 1 | 5 | 10 | CRCW06034K70FKEA |
| 4,7 nF 0603 (C11) | 1 | 5 | 10 | C1608C0G1H472J080AA |
| 5,1 k 0603 (R5,R6,R7,R14,R16) | 5 | 25 | 25 | AC0603FR-075K1L |
| Ferrit 600 Ω@100 MHz (FB1,FB2) | 2 | 10 | 10 | BLM18AG601SN1D |
| 8 MHz / 20 pF Quarz (Y1) | 1 | 5 | 5 | QT532G-8.000MDHK-T |
| BC847BS SOT-363 (Q1) | 1 | 5 | 10 | BC847BS,115 |
| LED grün 0603 (D1) | 1 | 5 | 10 | LTST-C190KGKT |
| LED rot 0603 (D2) | 1 | 5 | 10 | LTST-C190KRKT |
| TLV73333PDBVR SOT-23-5 (U1,U3) | 2 | 10 | 10 | TLV73333PDBVR |
| STM32F373CCT6 LQFP-48 (U2) | 1 | 5 | 5 | STM32F373CCT6 |
| USB4105-GF-A USB-C (J1) | 1 | 5 | 5 | USB4105-GF-A |

Nicht bestückt und daher ohne Bestellung: D3, D4 (N.M.) und H1, H2 (Werkzeuglöcher).

## Positionen der Bestellung, die nicht zu diesem Board gehören

BAT54W-TP (50), CL10B472KB8NNNC 4,7 nF X7R (10 — der Bedarf für C11 ist schon durch den
TDK C0G gedeckt), CE-470/35PHT-Y (10), CE-470/25PHT-Y (10), EEUFR1E470B (3),
3296W-1-504LF (6), ACCU-2/3AA60/JJJ (3), USBLC6-2SC6Y (5). Alle acht kommen im Projekt
k1-aioc-sgm2036 (und auch im Original k1-aioc) nicht vor.

## Nachbestellung

- 20 × **CL10A475KO8NNNC** (Samsung 4,7 µF 0603) — TME-Symbol wie in der Bestellung, oder
  LCSC C19666. Für 5 Platinen mit Reserve: 30 Stück.
- 5 × **Stiftleiste 1×7, Raster 1,27 mm, THT** — bei LCSC z. B. **C22438104**
  (HX PZ1.27-1x7P ZZ, 8.714 Stück, 0,0545 $) oder C41360742 (XUNPU PH1.27-01-07PZD).
  Bei TME das Gegenstück zur Position „Stiftleiste 1,27 mm" — Symbol noch nicht verifiziert.
