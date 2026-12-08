# AIOC-Firmware für STM32F373CCT6 (Port)

Stand 07.12.2026. Der F373 ist **nicht** der Chip, für den das Projekt gebaut wird:
Die Original-BOM (LCSC C94046) bestellt einen **STM32F302CBT6**, die Firmware ist
dafür gebaut. Dieser Baum enthält zusätzlich einen F373-Zweig, damit die bestückte
Platine mit dem F373CCT6 läuft.

## Warum überhaupt nötig

| | STM32F302 (Original) | STM32F373 (diese Platine) |
|---|---|---|
| ADC | ADC1 + ADC2, modernes Register (ISR/CFGR) | **nur ADC1**, klassisches Register (SR/CR1/CR2) |
| Zweiter ADC | ADC2 auf PB2 (direkter Eingang) | **existiert nicht** |
| OPAMP/PGA | OPAMP1/2 für 1x…16x | **existiert nicht** |
| Audioeingang | ADC1 (PGA) oder ADC2 (direkt) | ADC1 Kanal 5 auf **PA5** |

Das erklärt das Fehlerbild mit der Original-Firmware: `ADC2` ist im F373-Header nicht
vorhanden, der Zugriff läuft ins Leere → die Firmware stürzt vor der USB-Initialisierung
ab. Ergebnis: Leere im Gerätemanager als „Unbekanntes USB-Gerät" (Code 43), obwohl die
Firmware im Flash liegt und der Kern läuft.

## Was im Port geändert wurde

- `Src/usb_audio.c`
  - `ADC_Init()`: F373-Zweig mit ADC1, Kanal 5 (PA5), Kalibrierung (RSTCAL/CAL),
    maximale Samplerzeit, linksbündige 12 Bit, externer Trigger **TIM3_TRGO** (EXTSEL 4),
    EOC-Interrupt.
  - `ADC1_IRQHandler()` als F373-Variante (Vektor 18), zusätzlich
    `ADC_Handle_Sample()` als gemeinsamer Rumpf mit dem F302-Zweig.
  - `RX_Config()`: kein PGA mehr → **digitale Verstärkung** 1/2/4/8/16 im Interrupt
    (Ersatz für die OPAMP-Verstärkung, gleiche Einstellwerte im Settings-Register).
- `Src/usb.c`: `__HAL_REMAPINTERRUPT_USB_ENABLE()` ist eine F302-Funktion und wird für
  den F373 nicht aufgerufen.
- `Src/syscalls_f373.c`: `_sbrk`/`_exit` (newlib ohne libnosys, weil `main.c` bereits
  `_write`/`_close` liefert).
- `Src/startup_stm32f373xc.s`: Vektortabelle von ST (F373xB/C).
- `stm32f373_flash.ld`: 256 KB Flash / 32 KB RAM, Settings-Seite `.eeprom` bei
  **0x0803F800** (NOLOAD, damit sie nicht im .bin landet).
- `Middlewares/Third-Party/tinyusb`: Submodul initialisiert (Commit 5217cee).

## Bauen

    python build_f373.py          (siehe review/firmware/, nutzt arm-none-eabi-gcc)
    -> build-f373/aioc-f373.elf / aioc-f373.bin   (ca. 53 KB Code, 54 KB .bin)

## Flashen (BLEIBT gleich: DFU über den Bootloader)

    J2 Pin 1 (BOOT0) mit J2 Pin 7 (+3V3) brücken
    USB-C anstecken
    tools/dfu-util/dfu-util.exe -a 0 -s 0x08000000:leave -D aioc-fw-1.4.1-f373.bin

Nach dem Flashen Brücke entfernen und USB neu anstecken. Erwartung: Gerät meldet sich
als `VID 1209:7388` (Soundkarte + COM-Port + HID).

## Grenzen des Ports

- Die Verstärkung 2x…16x ist jetzt **digital**: sie hebt das Nutzsignal, aber auch das
  Quantisierungsrauschen des 12-Bit-Wandlers. Für 1x (der Normalfall) entspricht der
  Zweig dem bisherigen Legacy-Pfad ohne PGA.
- Der F373 hätte einen 16-Bit-SDADC (PB2 = SDADC1_AIN4P), der für Audio besser wäre als
  der 12-Bit-ADC. Der SDADC wurde bewusst nicht verwendet: er ist nicht ohne Weiteres
  mit TIM3_TRGO in der gewünschten Rate triggerbar. Falls die Audioqualität nicht
  reicht, ist das der nächste Schritt.

## Zweiter Fehler: TinyUSB bediente die falschen Interrupts

Nach dem ersten Flash-Versuch lief die Firmware (die rote LED pulsierte zweimal beim
Start = `LED_MODE_SLOWPULSE2X` in `main()`), aber der USB blieb stumm: Code 43.

Ursache in `Middlewares/Third-Party/tinyusb/src/portable/st/stm32_fsdev/fsdev_stm32.h`:

    #elif CFG_TUSB_MCU == OPT_MCU_STM32F3
      USB_HP_CAN_TX_IRQn,      /* F302/F303: USB teilt sich die Vektoren mit CAN */
      USB_LP_CAN_RX0_IRQn,
      USBWakeUp_IRQn,

Auf dem F373 sind diese Namen aber nur **Aliase auf CAN und CEC** (Header Zeile 11974 ff.):

    #define USB_LP_CAN_RX0_IRQn   CAN_RX0_IRQn
    #define USB_HP_CAN_TX_IRQn    CAN_TX_IRQn
    #define USBWakeUp_IRQn        CEC_IRQn

Der Treiber schaltete also CAN-TX, CAN-RX0 und CEC frei, während die echten USB-Vektoren
`USB_HP_IRQn` (74) und `USB_LP_IRQn` (75) nie aktiviert wurden. Der Interrupt feuerte nie,
kein Descriptor wurde beantwortet.

Behoben durch einen F373-Zweig in der IRQ-Liste (`#if defined(STM32F373xC) ...`), der
`USB_HP_IRQn`/`USB_LP_IRQn` freigibt. Die Handler selbst (`USB_HP_IRQHandler`,
`USB_LP_IRQHandler` in `Src/usb.c`) passen zur F373-Vektortabelle.

## Frischer Klon: was zu tun ist

Das TinyUSB-Untermodul braucht nach dem Auschecken einen Patch (siehe oben, IRQ-Liste):

    git submodule update --init
    git -C stm32/aioc-fw/Middlewares/Third-Party/tinyusb \
        apply ../../patches/../patches/tinyusb-01-f373-usb-irq.patch
    python build_f373.py

Der Patch liegt unter `stm32/aioc-fw/patches/tinyusb-01-f373-usb-irq.patch`; ohne ihn
schaltet der Treiber auf dem F373 CAN- und CEC-Interrupts frei statt der USB-Vektoren,
und das Gerät bleibt stumm (Code 43).
