# Materialbedarf für 5 Platinen k1-aioc-sgm2036

Stand: 23.11.2026 · Bedarf aus `jlcpcb/project.db`, Preise aus der TME-Bestellung
`order_36024960` (Nettopreise, Stand der Bestellung). Stiftleiste J2 mit LCSC-Preis
(C22438104, 0,0545 USD ≈ 0,05 EUR) — bei TME nicht verifiziert.

| Wert | Footprint | Referenzen | /Platine | 5 Platinen | bestellt | fehlt | Überhang | EUR/Stk | EUR für 5 |
|---|---|---|---|---|---|---|---|---|---|
| 1,5 k | R 0603 | R1,R4,R10,R11,R18,R19 | 6 | 30 | 30 | – | – | 0,0151 | 0,45 |
| 100 R | R 0603 | R3,R8,R9,R15,R17 | 5 | 25 | 25 | – | – | 0,0171 | 0,43 |
| 100 nF | C 0603 | C3,C8,C9,C12,C15,C16 | 6 | 30 | 30 | – | – | 0,0363 | 1,09 |
| 22 R | R 0603 | R12,R13 | 2 | 10 | 10 | – | – | 0,0123 | 0,12 |
| 22 pF C0G | C 0603 | C1,C2 | 2 | 10 | 10 | – | – | 0,0333 | 0,33 |
| 4,7 k | R 0603 | R2 | 1 | 5 | 10 | – | 5 | 0,0159 | 0,08 |
| 4,7 nF C0G | C 0603 | C11 | 1 | 5 | 10 | – | 5 | 0,0772 | 0,39 |
| **4,7 µF X5R** | C 0603 | C4,C5,C6,C7,C10,C13,C14,C17,C18,C19,C20 | **11** | **55** | **35** | **20** | – | 0,0283 | 1,56 |
| 5,1 k | R 0603 | R5,R6,R7,R14,R16 | 5 | 25 | 25 | – | – | 0,0106 | 0,27 |
| Ferrit 600 Ω | L 0603 | FB1,FB2 | 2 | 10 | 10 | – | – | 0,0829 | 0,83 |
| 8 MHz / 20 pF | Quarz 5032 | Y1 | 1 | 5 | 5 | – | – | 0,6010 | 3,00 |
| BC847BS | SOT-363 | Q1 | 1 | 5 | 10 | – | 5 | 0,1060 | 0,53 |
| **Stiftleiste 1×7 / 1,27 mm** | THT | J2 | **1** | **5** | **0** | **5** | – | ~0,05 | 0,25 |
| LED grün | LED 0603 | D1 | 1 | 5 | 10 | – | 5 | 0,0712 | 0,36 |
| LED rot | LED 0603 | D2 | 1 | 5 | 10 | – | 5 | 0,1047 | 0,52 |
| STM32F373CCT6 | LQFP-48 | U2 | 1 | 5 | 5 | – | – | 6,5800 | 32,90 |
| TLV73333PDBVR | SOT-23-5 | U1,U3 | 2 | 10 | 10 | – | – | 0,0952 | 0,95 |
| USB4105-GF-A | USB-C 16P | J1 | 1 | 5 | 5 | – | – | 0,6450 | 3,23 |
| **Summe** | | | | | | | | | **47,28** |

Ergebnis

- Materialwert 5 Platinen: **47,28 EUR netto** → **9,46 EUR pro Platine**
- davon die MCU allein: 32,90 EUR (70 %)
- bereits bestellt: **48,34 EUR** (inkl. 1,88 EUR Überhang/Reserve)
- es fehlen nur **0,82 EUR**: 20 × 4,7 µF (0,57) und 5 × Stiftleiste (0,25)

Nicht bestückt: D3, D4 (N.M.), H1, H2 (Werkzeuglöcher) — kein Material nötig.

Nicht in dieser Rechnung: Leiterplatte, Stencil, Lotpaste, Versand und Zoll.

## Nachbestellliste

| Menge | Teil | Quelle |
|---|---|---|
| 20 (besser 25 für Reserve) | CL10A475KO8NNNC — Samsung 4,7 µF X5R 0603 | TME (wie in Bestellung), alternativ LCSC C19666 |
| 5 (besser 10) | Stiftleiste 1×7, Raster 1,27 mm, THT | LCSC C22438104 (HX PZ1.27-1x7P ZZ, 8.714 Stück) |

## Positionen der Bestellung für das andere Projekt (19,38 EUR netto)

BAT54W-TP (50, 1,48), CL10B472KB8NNNC 4,7 nF X7R (10, 0,38), CE-470/35PHT-Y (10, 1,69),
CE-470/25PHT-Y (10, 1,03), EEUFR1E470B (3, 0,91), 3296W-1-504LF (6, 9,06),
ACCU-2/3AA60/JJJ (3, 3,09), USBLC6-2SC6Y (5, 1,74).
