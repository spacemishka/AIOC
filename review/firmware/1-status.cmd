@echo off
rem ============================================================
rem  AIOC - Status des STM32 auslesen (SWD ueber Pico-Debugprobe)
rem  Zeigt Chip-ID und die ersten Bytes des Flash.
rem  "FFFFFFFF" im Flash  =  keine Firmware programmiert.
rem ============================================================
setlocal
cd /d "%~dp0"
set OCD=tools\xpack-openocd-0.12.0-7
if not exist "%OCD%\bin\openocd.exe" (echo OpenOCD fehlt unter %CD%\%OCD% & pause & exit /b 1)
"%OCD%\bin\openocd.exe" -s "%OCD%\openocd\scripts" ^
  -f interface/cmsis-dap.cfg ^
  -c "adapter speed 1000" ^
  -c "transport select swd" ^
  -f target/stm32f3x.cfg ^
  -c "init" ^
  -c "reset halt" ^
  -c "echo {--- Flash ab 0x08000000 ---}" ^
  -c "mdw 0x08000000 4" ^
  -c "echo {--- Chip / IDCODE ---}" ^
  -c "catch {dap info}" ^
  -c "shutdown"
echo.
pause
