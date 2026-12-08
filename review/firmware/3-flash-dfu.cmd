@echo off
rem ============================================================
rem  AIOC - Firmware ueber den STM32-Bootloader (DFU) flashen
rem  Voraussetzung: J2 Pin 1 (BOOT0) mit J2 Pin 7 (+3V3) bruecken
rem  und USB-C anstecken. Kein Admin, kein Treiber-Install noetig.
rem ============================================================
setlocal
cd /d "%~dp0"
set DFU=tools\dfu-util\dfu-util.exe
if not exist "%DFU%" (echo dfu-util fehlt & pause & exit /b 1)
if not exist "aioc-fw-1.4.1.bin" (echo Firmware fehlt & pause & exit /b 1)
echo --- gefundene DFU-Geraete ---
"%DFU%" -l
echo.
echo --- schreiben ---
"%DFU%" -a 0 -s 0x08000000:leave -D aioc-fw-1.4.1.bin
echo.
echo Fertig. Jetzt die Bruecke J2 Pin 1 - Pin 7 entfernen,
echo USB abziehen und wieder anstecken.
pause
