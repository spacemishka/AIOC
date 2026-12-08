@echo off
rem ============================================================
rem  AIOC - Firmware 1.4.1 ueber SEGGER J-Link flashen (SWD)
rem ============================================================
setlocal
cd /d "%~dp0"
set JLINK="C:\Program Files\SEGGER\JLink_V876\JLink.exe"
if not exist %JLINK% set JLINK="C:\Program Files\SEGGER\JLink\JLink.exe"
if not exist %JLINK% set JLINK="C:\Users\peter\.platformio\packages\tool-jlink\JLink.exe"
if not exist %JLINK% (echo JLink.exe nicht gefunden & pause & exit /b 1)
%JLINK% -NoGui 1 -ExitOnError 1 -CommanderScript "jlink-flash.jlink"
echo.
echo Fertig. Platine abziehen, kurz warten, wieder anstecken.
pause
