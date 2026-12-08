@echo off
rem ============================================================
rem  AIOC - Status ueber SEGGER J-Link auslesen (SWD)
rem  0xFFFFFFFF im Flash = keine Firmware programmiert.
rem ============================================================
setlocal
cd /d "%~dp0"
set JLINK="C:\Program Files\SEGGER\JLink_V876\JLink.exe"
if not exist %JLINK% set JLINK="C:\Program Files\SEGGER\JLink\JLink.exe"
if not exist %JLINK% set JLINK="C:\Users\peter\.platformio\packages\tool-jlink\JLink.exe"
if not exist %JLINK% (echo JLink.exe nicht gefunden & pause & exit /b 1)
%JLINK% -NoGui 1 -ExitOnError 1 -CommanderScript "jlink-status.jlink"
echo.
echo VTref muss ca. 3,3 V zeigen. Steht dort 0.000V, fehlt die Verbindung
echo von J-Link Pin 1 (VTref) auf J2 Pin 7 (+3V3).
pause
