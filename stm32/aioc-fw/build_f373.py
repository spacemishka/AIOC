"""Baut die AIOC-Firmware fuer den STM32F373CCT6 (arm-none-eabi-gcc)."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"D:/Hamradio/AIOC/stm32/aioc-fw")
BUILD = ROOT / "build-f373"
GCC = "arm-none-eabi-gcc"

DEFS = ["-DSTM32F373xC", "-DSTM32F373CCTx", "-DUSE_HAL_DRIVER",
        "-DCFG_TUSB_MCU=OPT_MCU_STM32F3"]
INCS = ["-I" + str(p).replace("\\", "/") for p in (ROOT / "Src", ROOT / "Inc",
                           ROOT / "Drivers/STM32F3xx_HAL_Driver/Inc",
                           ROOT / "Drivers/STM32F3xx_HAL_Driver/Inc/Legacy",
                           ROOT / "Drivers/CMSIS/Device/ST/STM32F3xx/Include",
                           ROOT / "Drivers/CMSIS/Include",
                           ROOT / "Middlewares/Third-Party/tinyusb/src")]
CFLAGS = ["-mcpu=cortex-m4", "-mthumb", "-mfpu=fpv4-sp-d16", "-mfloat-abi=hard",
          "-Os", "-ffunction-sections", "-fdata-sections", "-Wall", "-std=gnu11"] + DEFS + INCS
LDFLAGS = ["-mcpu=cortex-m4", "-mthumb", "-mfpu=fpv4-sp-d16", "-mfloat-abi=hard",
           "-T" + str(ROOT / "stm32f373_flash.ld"),
           "-Wl,--gc-sections", "-Wl,-Map=" + str(BUILD / "aioc-f373.map"),
           "-Wl,--start-group", "-lc", "-lm", "-Wl,--end-group"]

TU = ROOT / "Middlewares/Third-Party/tinyusb/src"
sources = []
sources += sorted((ROOT / "Src").glob("*.c"))
sources += [p for p in sorted((ROOT / "Drivers/STM32F3xx_HAL_Driver/Src").glob("*.c"))
            if "_template" not in p.name]
sources += [TU / "tusb.c", TU / "common/tusb_fifo.c", TU / "device/usbd.c",
            TU / "device/usbd_control.c", TU / "class/audio/audio_device.c",
            TU / "class/cdc/cdc_device.c", TU / "class/hid/hid_device.c",
            TU / "class/dfu/dfu_rt_device.c",
            TU / "portable/st/stm32_fsdev/dcd_stm32_fsdev.c"]
sources.append(ROOT / "Src/startup_stm32f373xc.s")

BUILD.mkdir(exist_ok=True)
objs, fails = [], []
for src in sources:
    obj = BUILD / (src.stem + ".o")
    if obj.exists() and obj.stat().st_mtime >= src.stat().st_mtime:
        objs.append(str(obj))
        continue
    r = subprocess.run([GCC] + CFLAGS + ["-c", str(src), "-o", str(obj)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        fails.append((src.name, r.stderr[:600]))
    else:
        objs.append(str(obj))
        if r.stderr.strip():
            print("WARN", src.name, r.stderr.strip()[:200])

print("kompiliert:", len(objs), "von", len(sources))
if fails:
    for n, e in fails[:6]:
        print("=== FEHLER", n, "\n", e)
    sys.exit(1)

elf = BUILD / "aioc-f373.elf"
r = subprocess.run([GCC] + LDFLAGS + objs + ["-o", str(elf)], capture_output=True, text=True)
if r.returncode != 0:
    print("LINK-FEHLER:\n", r.stderr[:2500])
    sys.exit(1)
print("ELF:", elf, elf.stat().st_size, "Bytes")

b = subprocess.run(["arm-none-eabi-size", str(elf)], capture_output=True, text=True)
print(b.stdout)
binp = BUILD / "aioc-f373.bin"
subprocess.run(["arm-none-eabi-objcopy", "-O", "binary", str(elf), str(binp)], check=True)
print("BIN:", binp, binp.stat().st_size, "Bytes")
