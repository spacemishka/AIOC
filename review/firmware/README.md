# AIOC — Firmware aufspielen (Diagnose: LEDs pulsieren nicht)

Stand 07.12.2026. Befund: Nach dem Einstecken zuckt keine LED. Zusammen mit der
Windows-Meldung „Unbekanntes USB-Gerät" heißt das: Die 3,3-V-Rail steht (sonst gäbe es
kein Gerät am Bus — der 1,5-kΩ-Pull-up R1 hängt fest an D+), aber im Flash liegt kein
Code. Der leere STM32 antwortet nie auf die Descriptor-Anfrage.

## Weg A — SWD über einen Raspberry Pi Pico (ohne Adminrechte, empfohlen)

Vorbereitet in diesem Ordner:

    tools/debugprobe_on_pico.uf2    Firmware für Pico 1  (auf RPI-RP2-Laufwerk kopieren)
    tools/debugprobe_on_pico2.uf2   Firmware für Pico 2
    tools/xpack-openocd-0.12.0-7/   portables OpenOCD 0.12 (kein Installer, kein Treiber)
    1-status.cmd                    liest Chip-ID und Flash-Inhalt
    2-flash.cmd                     schreibt aioc-fw-1.4.1.bin und verifiziert
    aioc-fw-1.4.1.bin               offizielles Release (Hardware 1.2 braucht >= 1.4.0)

Schritte:

1. Pico in den Bootloader bringen (BOOTSEL halten, USB stecken), `debugprobe_on_pico.uf2`
   (bzw. `..._pico2.uf2`) auf das Laufwerk `RPI-RP2` kopieren. Der Pico startet neu und
   meldet sich als Debugprobe — Windows braucht dafür keinen Treiber (HID-Klasse).
2. Verdrahten (AIOC-Stiftleiste J2, 1×7, Raster 1,27 mm):

       J2 Pin 6  /SWCLK   ->  Pico GP2
       J2 Pin 4  /SWDIO   ->  Pico GP3
       J2 Pin 5  GND      ->  Pico GND
       J2 Pin 3  /NRST    ->  Pico GP1   (optional, aber hilfreich)
       J2 Pin 7  +3V3     ->  NICHT verbinden, solange die AIOC am USB hängt
       J2 Pin 1  /BOOT0   ->  frei lassen (R14 zieht auf GND = normaler Start)

3. AIOC per USB-C an den PC stecken (nur als Stromversorgung, die Datenleitungen
   stören nicht).
4. `1-status.cmd` doppelklicken. Erwartung: `mdw 0x08000000 4` zeigt viermal
   `ffffffff` → Flash leer, MCU lebt. Meldet OpenOCD stattdessen gar keinen Target,
   ist die Verdrahtung oder die Spannung am MCU das Problem.
5. `2-flash.cmd` doppelklicken. Erase + Write + Verify laufen automatisch.
6. USB ab- und wieder anstecken — jetzt sollte die AIOC als Soundkarte + COM-Port
   erscheinen (VID 1209, PID 7388) und die LEDs beim Start pulsieren.

## Weg B — DFU über USB (braucht Adminrechte)

Nur sinnvoll, wenn ein Rechner mit Adminrechten zur Verfügung steht, denn der
STM32-DFU-Modus (VID 0483, PID DF11) braucht unter Windows den WinUSB-Treiber (Zadig).
Danach:

    J2 Pin 1 (BOOT0) mit J2 Pin 7 (+3V3) brücken, USB stecken
    dfu-util -a 0 -s 0x08000000:leave -D aioc-fw-1.4.1.bin

## Hinweis F302 / F373

Der Quellbaum `stm32/aioc-fw` kennt `STM32F373xC` (main.c: DFU-Reboot-Adresse), die
offiziellen Release-Binaries sind laut Projekt-README aber für den F302 gebaut. Kern,
USB-IP und die LQFP-48-Belegung sind gleich, deshalb läuft das in der Regel. Falls nach
dem Flashen Audio oder DAC nicht funktionieren: Firmware aus dem lokalen Quellbaum für
F373 bauen (`arm-none-eabi-gcc` 14.2 ist installiert) und erneut mit `2-flash.cmd`
schreiben.
