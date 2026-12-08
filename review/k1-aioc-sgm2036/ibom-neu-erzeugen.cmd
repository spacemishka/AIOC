@echo off
rem Erzeugt den interaktiven Bestueckungsplan (InteractiveHtmlBom) neu.
rem Einfach doppelklicken; die HTML landet neben dieser Datei.
setlocal
set INTERACTIVE_HTML_BOM_NO_DISPLAY=1
set KIPY="F:\Program Files\KiCad\10.0\bin\python.exe"
set PLUGIN="C:\Users\peter\Documents\KiCad\10.0\scripting\plugins\InteractiveHtmlBom\InteractiveHtmlBom\generate_interactive_bom.py"
set BOARD="D:\Hamradio\AIOC\kicad\k1-aioc-sgm2036\k1-aioc-sgm2036.kicad_pcb"

%KIPY% %PLUGIN% %BOARD% --no-browser --dest-dir "%~dp0." --name-format "ibom-k1-aioc-sgm2036" --dark-mode --highlight-pin1 all --include-nets
echo.
echo Fertig. Datei: %~dp0ibom-k1-aioc-sgm2036.html
pause
