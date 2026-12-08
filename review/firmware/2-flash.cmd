@echo off
rem ============================================================
rem  AIOC - Firmware 1.4.1 per SWD flashen (Pico-Debugprobe)
rem  Schreibt aioc-fw-1.4.1.bin nach 0x08000000, prueft und startet neu.
rem ============================================================
setlocal
cd /d "%~dp0"
set OCD=tools\xpack-openocd-0.12.0-7
if not exist "aioc-fw-1.4.1.bin" (echo Firmware nicht gefunden: %CD%\aioc-fw-1.4.1.bin & pause & exit /b 1)
"%OCD%\bin\openocd.exe" -s "%OCD%\openocd\scripts" ^
  -f interface/cmsis-dap.cfg ^
  -c "adapter speed 1000" ^
  -c "transport select swd" ^
  -f target/stm32f3x.cfg ^
  -c "init" ^
  -c "reset halt" ^
  -c "program aioc-fw-1.4.1.bin 0x08000000 verify reset" ^
  -c "shutdown"
echo.
echo Fertig. Platine abziehen, kurz warten, wieder anstecken.
pause
