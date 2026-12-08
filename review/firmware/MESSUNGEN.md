# AIOC — Messblatt für den Bring-up

Stand 07.12.2026. Multimeter: Durchgang/Widerstand (< 1 Ω = verbunden) und DC-Spannung.
Bezugspunkt für alle Spannungsmessungen: GND (z. B. U2 Pin 47 oder J2 Pin 5).

## A — Spannungen

| Messpunkt | Soll | Bedeutung wenn nicht |
|---|---|---|
| J1 A4/B4/A9/B9 (VBUS) gegen GND | 5,0 V | USB-Kabel/Port, VBUS kommt nicht an |
| U1 Pin 5 = C19 Pad 1 = U2 Pin 48 | 3,3 V ±5 % | LDO U1 oder dessen Eingang |
| U3 Pin 5 = C20 Pad 1 = U2 Pin 9 | 3,3 V ±5 % | LDO U3 / Ferrit FB1 |
| U2 Pin 7 (NRST) | 3,3 V | 0 V = Reset hängt (Kurzschluss/Lötbrücke) |
| U2 Pin 5, Pin 6 (OSCIN/OSCOUT) | je ca. 1,6 V | 0 V oder 3,3 V = Quarz schwingt nicht |
| J2 Pin 7 | 3,3 V | Punkt für VTref |

## B — Durchgang: SWD-Weg

| von | nach | Soll | Fehlerbedeutung |
|---|---|---|---|
| J2 Pin 4 | U2 Pin 34 | < 1 Ω | offene Lötstelle an U2 oder J2 |
| J2 Pin 6 | U2 Pin 37 | < 1 Ω | dito |
| J2 Pin 5 | GND (U2 Pin 47) | < 1 Ω | Masse fehlt |
| J2 Pin 4 | J2 Pin 6 | offen | Kurzschluss SWDIO/SWCLK |
| J-Link Pin 1 (VTref) | J2 Pin 7 | < 1 Ω | J-Link sieht keine Zielspannung |
| J-Link Pin 2 | J2 Pin 4 | < 1 Ω | SWDIO-Leitung |
| J-Link Pin 4 | J2 Pin 6 | < 1 Ω | SWCLK-Leitung |
| J-Link Pin 3 | J2 Pin 5 | < 1 Ω | Masse zwischen den Geräten |

## C — Durchgang: USB-Datenweg

| von | nach | Soll | Fehlerbedeutung |
|---|---|---|---|
| U2 Pin 33 | R1 Pad 2 | < 1 Ω | D+ nicht am Pull-up |
| U2 Pin 33 | J1 A6 / B6 | < 1 Ω | D+ unterbrochen → keine Enumeration |
| U2 Pin 32 | J1 A7 / B7 | < 1 Ω | D− unterbrochen |
| U2 Pin 33 | U2 Pin 32 | offen | Kurzschluss D+ gegen D− |
| U2 Pin 33 / 32 | GND | hochohmig | Kurzschluss gegen Masse |

## D — Erwartete Beobachtungen

| Zustand | Windows | J-Link |
|---|---|---|
| Board ohne Strom | kein Gerät | VTref 0,000 V |
| Board bestromt, Flash leer | VID_0000&PID_0002, Code 43 | VTref 3,3 V, DAP antwortet (Flash = FFFFFFFF) |
| Board bestromt, Firmware läuft | VID 1209:7388, Soundkarte + COM | DAP antwortet |
| Board bestromt, D+/D− unterbrochen | kein Gerät oder Code 43 | DAP antwortet trotzdem |

Der letzte Punkt ist der wichtige: **SWD funktioniert unabhängig vom USB-Anschluss.**
Schweigt der DAP bei anliegenden 3,3 V, liegt es an B (SWD-Weg) oder am MCU selbst —
niemals an den Lötstellen von J1.
