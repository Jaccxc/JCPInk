# Open-source survey: what JCPInk can reuse

Snapshot: **2026-12-12**. Scope: ESP32-S3 + EPDiy-style parallel driver + CrossPoint-style firmware, offline-first with a self-hosted OPDS/KOSync server. Lightweight Linux is the fallback (see `docs/requirements.md`).

Every repo was shallow-cloned into `vendor/` (gitignored) and read without building or running anything. File paths below are relative to each upstream repo root. All requested repos exist, so none were skipped.

**Evidence labels in this file.** These narrow the project-wide labels in `requirements.md`:

- **confirmed (code)**: I read it in the pinned source. It does *not* mean built, flashed or measured. Nothing in this survey was built or tested.
- **reported**: a README, doc, issue, PR or vendor page says so.
- **estimated**: my own arithmetic from confirmed numbers.
- **unknown**: not found, or not established.

## Pinned versions

| Repo | Commit (full SHA) | Commit date | License (SPDX, from LICENSE) | Role for JCPInk |
|---|---|---|---|---|
| [vroland/epdiy](https://github.com/vroland/epdiy) `main` | `42c16127dc5d4bca15e830624f22666ad914575f` | 2026-08-23 | `LGPL-3.0-or-later` (firmware); README puts the board under `CC-BY-SA-4.0`; `scripts/` is `MIT` | Parallel-panel driver core. **Depend on it.** |
| epdiy `s3_color_implementation` | `47e31ccd27c8d9ef7fb8596912b688282d2dde94` | 2025-12-14 | same | Experimental CFA mapping, 6" Kaleido only. **Reference.** |
| [martinberlin/epdiy-hardware-versions](https://github.com/martinberlin/epdiy-hardware-versions) (fork of `vroland/epdiy-hardware`) | `22e322091e2d01553c054bb78b376550033c50f0` | 2026-09-27 | `CC-BY-SA-4.0` | v7 schematics, 40-pin adapters, Kaleido variant with warm/cold front light. **Reference** (see the license section before copying files). |
| [crosspoint-reader/crosspoint-reader](https://github.com/crosspoint-reader/crosspoint-reader) | `5937ec3abd6febb196033d9da68e408e98df7c57` | 2026-12-11 | `MIT` source. Its own notices say the combined binary is GPL-3.0 because of wolfSSL. | Reader firmware: EPUB, UI, OPDS, KOSync. **Thin fork.** |
| [Free-Ink/freeink-sdk](https://github.com/Free-Ink/freeink-sdk) (CrossPoint submodule; CrossPoint pins `ebbd3f59a2d3488bc64797193b599ef754ec8fe1`) | `86852d5077c40069722cbb5f4e11835a3c23a988` | 2026-12-12 | `MIT` | The HAL seam: `PanelDriver`, `BoardConfig`, frontlight, IMU, OPDS. **Fork, then upstream.** |
| freeink-sdk PR [#262](https://github.com/Free-Ink/freeink-sdk/pull/262), branch `feat/metalio-eink4-plus-s31` (open, unmerged) | `63b438ffe95b1df7b5328d13d52c741e65b48347` | 2026-12-10 | `MIT`, plus EPDiy (`LGPL-3.0`) under `libs/display/epdiy` | An existing `EpdiyDriver` for FreeInk. **Template for our port.** |
| [0x1abin/crossmux](https://github.com/0x1abin/crossmux) | `c2d4ad1f0a60657401ee77e64ed993562eaa3f44` | 2026-12-09 | `MIT` | CrossPoint fork with built-in CJK fonts and a high-DPI UI profile. **Reference / cherry-pick.** |
| [crosspoint-reader/crosspoint-sync](https://github.com/crosspoint-reader/crosspoint-sync) | `14739e41ec78e4e09e7fff1fa3a7abeb906c8d35` | 2026-12-11 | `MIT` | Self-hosted KOSync-compatible server and OPDS aggregator. **Depend on it (Docker).** |
| [Coral-coder/CrossKobo](https://github.com/Coral-coder/CrossKobo) | `58fd55f34a024d7a520c35d1f57683b7cd330381` | 2026-09-17 | `MIT` | Linux/Kobo Kaleido 3 reader. Linux-fallback and "mod a Kobo" reference. **Reference.** |
| [Modos-Labs/Glider](https://github.com/Modos-Labs/Glider) | `ed94ef7fd95a42cfdcdaf5e5da1dcdd709122763` | 2026-07-06 | `CERN-OHL-S-2.0` (hardware), `MIT` (firmware), README docs in the public domain | FPGA e-ink monitor, best public panel table, 40-pin adapter. **Reference.** |
| [Modos-Labs/Caster](https://github.com/Modos-Labs/Caster) | `2f714ab7c217e6441c46cfd647764d9a74967aec` | 2026-07-05 | `CERN-OHL-P-2.0` (RTL), `MIT` (sim) | FPGA EPDC with Kaleido 3 colour mixing. **Reference.** |
| [mathias4833/epaper-reader-hw](https://github.com/mathias4833/epaper-reader-hw) | `8c0afdd6f022d16027ecb0a536f919eb071bd561` | 2026-09-30 | `CERN-OHL-W-2.0` | Small DIY reader: always-on accelerometer, power gating, BOM cost. **Reference.** |
| [iandchasse/silkscreen-pcb](https://github.com/iandchasse/silkscreen-pcb) | `4530931d932cf760c8afc065327d88db94a18671` | 2026-11-02 | `CERN-OHL-S-2.0` | ESP32-S3 reader mainboard: warm/cool front-light driver, power chain, failure log. **Reference.** |
| [Lmart89/BLL-eBookReader](https://github.com/Lmart89/BLL-eBookReader) | `4a4ea07f62300d005396f63d8636041679fffa70` | 2026-11-29 | `GPL-3.0` (root LICENSE, software); `CERN-OHL-S-2.0` (`hardware/LICENSE.MD`) | Linux SoM + IT8951 design, early stage. **Reference only (Linux fallback).** |

Activity means the last commit date above. CrossPoint and FreeInk had commits on 2026-12-11 and 2026-12-12, so both move fast. EPDiy `main` last changed 2026-08-23. The colour branch has not moved since 2025-12-14.

---

## 1. EPDiy (`vroland/epdiy`)

**What it is:** an ESP-IDF/Arduino driver for bare parallel e-paper panels. On the S3 (board v7) it uses the LCD peripheral, with a TPS65185 PMIC and a PCA9555 IO expander (confirmed (code)).

### Supported displays, as marked

From `README.md` "Displays", confirmed (code):

- **"yes, tested"** (11): ED060SC4, ED097OC4, ED097TC2, ED047TC1, ED050SC5, ED133UT2, ED060XC3, ED060XD4, ED060SCF, ED060SCT, **ED078KC1** (7.8", 1872x1404, FH12-40S-0.5SH, 40-pin, 16 data lines, needs v7).
- **"yes (should work)"** (7): ED097OC1, ED050SC3, ED052TC4, ED060SC7, ED060SCG, ED060SCE, ED060SCM.
- **"yes (should work as ED060XC3)"** (8): ED060XC5, ED060XD6, ED060XH2, ED060XC9, ED060KD1, ED060KC1, ED060SCN, ED060SCP.
- LilyGo boards section: ED047TC1 on the T5 4.7" and on the T5 S3 E-Paper Pro.

Definitions that actually exist in code (`src/displays.c`, `src/epd_display.h`), confirmed (code): ED060SCT, ED060XC3, ED097OC4, ED097TC2, ED133UT2, ED047TC1, ED047TC2, ED078KC1, ED052TC4, ED103MC2. ED047TC2 and ED103MC2 are in code but missing from the README table.

**ED078KC1 in code**, confirmed (code): `width 1872, height 1404, bus_width 16, bus_speed 11 (MHz)`. It ships with **`default_waveform = &epdiy_ED047TC2`**, a waveform borrowed from a 4.7" panel. On the colour branch it is `bus_speed 10` with `epdiy_ED097TC2`. EPDiy has no waveform made for any 7.8" panel. `doc/source/filegen.rst` says the built-in waveforms rely on variable frame timing, which "is currently not implemented in V7", and it recommends vendor waveforms (reported).

### Kaleido / EC078KH6 / EC078KH7 search

I grepped every remote branch (`main`, `s3_color_implementation`, `add_ed068tg1`, `v7/usb-device`, `433/mirror-x`, `fix-area-clear`):

- **No `EC078KH6`, `EC078KH7`, `kaleido`, `KH6` or `KH7` anywhere on `main`**, in code or docs (confirmed (code)).
- **`s3_color_implementation`** adds a `display_color_filter` field with `DISPLAY_CFA_NONE / KALEIDO / DES` (`src/epd_display.h`). It also adds `epd_draw_cpixel()`, `epd_get_kpanel_color()` (Kaleido: `(x + y) % 3` picks B/G/R), `epd_get_panel_color()` (DES) and `epd_set_gamma_curve()` in `src/epdiy.c`, all confirmed (code). The panels defined are **EC060KH5** (6" Kaleido 3, 1448x1072, 8-bit bus) and GDEW101C01 (10.1" DES). `EC060KC1` is declared `extern` but never defined. The same diff also deletes `x = coord.x;` from `epd_draw_pixel()`, which looks like a rotation bug on that branch. There is no colour waveform: it uses the greyscale ED097TC2 waveform. Example code: `examples/www-image/main/jpg-render-color.c` and `examples/color/main/main.c`.
- The hardware repo (section 2) uses "ED078KH6" only as the name of the KiCad symbol for the 40-pin, 16-bit connector. Whether an ED078KH6 panel exists, and what it is, is **unknown**. Glider's table (section 7) lists ED078KH1/KH3/KH4 as B/W Carta and EC078KH6 as Kaleido 3.

### Upstream issues (GitHub API, 2026-12-12)

| Topic | Thread | What it says (reported) |
|---|---|---|
| Kaleido / colour | [#366](https://github.com/vroland/epdiy/issues/366) (asks for EC060KH3, **EC078KH5** on S3) | The maintainer points to the 6" colour branch as a "humble approach" and "mostly a personal experimentation". The issue was closed and converted to a discussion. Nothing exists for 7.8" Kaleido. |
| Kaleido / colour | [#266](https://github.com/vroland/epdiy/issues/266) (EC060KH1) | The Kaleido pixel layout differs from DES. Colours look "like a dim pastel" without a front light. The requester gave up because "too dim". |
| Colour + tall panels | [#256](https://github.com/vroland/epdiy/issues/256) | On a 2232x1680 DES panel the CFA pattern shifted partway down the screen. The maintainer traced it to the LCD driver's frame-restart hack for panels over ~1000 lines. That constant is confirmed (code) as `LINE_BATCH 1000` in `src/output_lcd/lcd_driver.c`. A 1404-line panel goes through the same code path. The thread was moved to a discussion: "Not sure if we will ever merge this". |
| ED078KC1 | [#369](https://github.com/vroland/epdiy/pull/369) | README fix (it had listed the panel as 6"). No other ED078KC1 issues. |
| Warm/cold front light | none in EPDiy issues | The warm/cold circuit exists only in hardware (section 2). EPDiy `main` has no front-light code (grep, confirmed (code)). A PWM demo exists only as an example on the colour branch (`examples/v7-usb-device/main/msc-sd/msc_main.cpp`, LEDC on GPIO11). |
| PSRAM size | [#391](https://github.com/vroland/epdiy/issues/391), [#442](https://github.com/vroland/epdiy/issues/442) | The high-level API allocates front + back + difference buffers, 4 x (w*h/2) in total. Large panels need 16 MB PSRAM. The maintainer also says huge panels are "too slow" and get fewer grey levels. |
| PSRAM type | [discussion #311](https://github.com/vroland/epdiy/discussions/311) | Quad-SPI PSRAM caused render underruns; "With octal PSRAM it works as expected". The maintainer says one 1872x1404 frame is about 0.62 MiB. |
| 16 MB PSRAM | [#408](https://github.com/vroland/epdiy/issues/408) | One user saw misaligned output with ESP32-S3-WROOM-1-**N16R16V**. The maintainer says a 16 MB module works for him. Unresolved, so treat it as a risk. |

### File paths

| Need | Path |
|---|---|
| Board HAL interface | `src/epd_board.h` (`EpdBoardDefinition`: init, poweron/off, set_vcom, measure_vcom, get_temperature, gpio). `epd_init(const EpdBoardDefinition*, const EpdDisplay_t*, ...)` in `src/epdiy.h` takes external board and display structs, so **no fork is needed to add a JCPInk board** (confirmed (code)). |
| Board definitions | `src/board/epd_board_v7.c` (S3, PCA9555 + TPS65185, pin map), `epd_board_v7_raw.c` (8-bit, no expander), `epd_board_v7_103.c` (experimental), `epd_board_sverio_paperboard_v1.c`, `lilygo_board_s3.c`, `tps65185.c`, `pca9555.c` |
| Panel list | `src/displays.c`, `src/epd_display.h`, `README.md` |
| Waveforms | `src/waveforms/*.h`, `src/builtin_waveforms.c`, `scripts/waveform_hdrgen.py`, `scripts/epdiy_waveform_gen.py`, `doc/source/filegen.rst` |
| Colour / CFA | branch `s3_color_implementation` only: `src/epdiy.c`, `src/epd_display.h`, `src/displays.c` |
| Front light | none on `main`. Colour-branch example only (see above). |
| IMU / tap | none |
| Power / sleep | `epd_poweroff()` / `epd_deinit()`, `src/epd_board_specific.h`, `doc/source/tips.rst` ("less than 13µA" deep sleep, reported for board **V5**, not V7) |
| Memory | `src/highlevel.c:43-47` (3 PSRAM buffers), `src/render.c` (LUT and line buffers in internal RAM) |
| EPUB / CJK / OPDS | none (EPDiy is a display driver only) |

---

## 2. EPDiy hardware (`martinberlin/epdiy-hardware-versions`)

A fork of `vroland/epdiy-hardware` (GitHub API: `fork=true`, parent `vroland/epdiy-hardware`). KiCad sources for v5, v6, v7 and v7-raw, plus adapters and helpers. License **CC-BY-SA-4.0** ("Unless otherwise specified", README and LICENSE; confirmed (code)).

- **v7** (`epdiy-v7/epdiy-v7.kicad_sch`), part values confirmed (code): ESP32-S3-WROOM-1, TPS651851RSLR, PCA9555PW/PCA9535PW, PCF8563T RTC, TP4056 linear charger, RT9080-33 LDO, CH340C USB-UART, XF2M-3315-1A (33-pin) plus the 40-pin "ED078KH6" connector symbol. `part_alternatives.md` says the TPS65185RSLR (not -1851) is fine "only if your panel size <= 9"" (reported).
- **`versions/v7-kaleido-34/v7-kaleido.kicad_sch`**, confirmed (code), author note "Martin Fasani (Kaleido additional Circuits)". It has a 34-pin 8-bit EPD connector for EC060KH5, an 8-pin TT21100 touch connector and a **warm/cold front light**: three RY3730 boost LED drivers, nets `LEDC1_PWM`/`LEDC2_PWM` and `LEDC1_A/KA`/`LEDC2_A/KA`, text labels "Warm", "Cold", "FL Power source PWM circuit" and "FRONT LIGHT EC060KH5 6 pin" (FH34SRJ-6S-0.5SH). PDFs: `versions/v7-kaleido-SCH_v1.0..1.2.pdf`. This is a 6" design, but it is the only open warm/cold front-light design in the EPDiy family.
- 40-pin parts: `adapters/40_to_WP27D-P050VA3`, `adapters/40_to_EPSON40`, `helpers/40_pins_PCB_tester`.

| Need | Path |
|---|---|
| Board / power | `epdiy-v7/*.kicad_sch`, `epdiy-v7-raw/v7_raw_schematic_1.1.pdf` |
| Panel connectors | the `epdiy:ED078KH6` symbol in `epdiy-v7.kicad_sch`; `adapters/` |
| Colour / front light | `versions/v7-kaleido-34/` |
| Firmware topics | n/a (hardware only) |

---

## 3. CrossPoint Reader (`crosspoint-reader/crosspoint-reader`) + FreeInk SDK

### Hardware it targets

From `README.md` and `platformio.ini`, reported and confirmed (code):

- ESP32-C3: Xteink X3, X4.
- ESP32-S3: X4Pro, X4 Classic, Seeed reTerminal Sticky, M5PaperMono, Metalio E-Ink 4, EEGOREAD A4, Boox Picco, Waveshare ESP32-S3-ePaper-3.97.
- ESP32-C61: OnePage.

S3 envs use `esp32-s3-devkitc1-n16r8` (16 MB flash / 8 MB octal PSRAM). Almost every panel is a **controller-equipped SPI panel** (SSD1677, UC8179/8253/8279, ED2208, IT8951).

The only controller-less parallel panels in SDK `main` are the 960x540 ED047TC1 boards: LilyGo T5S3 and M5PaperS3, both via `LgfxEpdDriver` (LovyanGFX). That covers the drivers. The firmware README advertises neither of those boards, and crossmux marks LilyGo as development-only.

### Display assumptions

- `freeink-sdk/libs/display/FreeInkDisplay/include/FreeInkDisplay.h:79-80`: compile-time default `DISPLAY_WIDTH = 800`, `DISPLAY_HEIGHT = 480`. Real geometry comes from `BoardProfile` at runtime. `MAX_FRAMEBUFFER_BYTES` is the largest compiled-in profile (`libs/hardware/BoardConfig/include/BoardConfig.h:2220`). All confirmed (code).
- Framebuffer format: **1 bpp**, plus two 1-bpp grey planes (LSB/MSB) for 4-level anti-aliasing (`PanelDriver.h`, `lib/hal/HalDisplay.h`). Drivers for 16-grey panels expand this themselves. Confirmed (code).
- In CrossPoint `src/` + `lib/`: **203** call sites use runtime geometry and **66** still reference the static constants, for example `lib/GfxRenderer/GfxRenderer.h:59-60` and `lib/Xtc/Xtc/XtcTypes.h` (480x800). Counted by grep, confirmed (code).
- The largest supported panel on SDK `main` is 960x540. 1216x684 (Metalio E-Ink4 Plus, Read Pico) exists in PR #262 and in crossmux, and crossmux scales its themes 1.5x there (`crossmux:docs/engineering/high-dpi-ui-profile.md`, reported).

### RAM use

- The ESP32-C3 has about 380 KB usable and no PSRAM. It "sets the ceiling" (`SCOPE.md`; `crossmux:docs/engineering/hardware-constraints.md`), reported.
- About 48-50 KB of free heap is left in a reading session (`platformio.ini` wolfSSL comment; `docs/file-formats.md`), reported.
- The default 800x480 framebuffer is 48,000 B. `HalDisplay::lendFrameBufferStorage()` lends it out during chapter builds (confirmed (code)).
- Vector/TTF fonts and SD fonts are gated on PSRAM boards (`README.md`, `platformio.ini`), reported.

**JCPInk at 1872x1404**, estimated from confirmed buffer formulas:

| Buffer | Size |
|---|---|
| FreeInk 1-bpp frame | 328,536 B |
| 2 grey planes | 657,072 B |
| EPDiy high-level front + back (4 bpp) | 2 x 1,314,144 B |
| EPDiy difference buffer (1 B/px, `highlevel.c:47`) | 2,628,288 B |
| **Total** | **6.24 MB (5.95 MiB) of PSRAM** |

On an N16R8 module that leaves about 2 MiB of PSRAM for fonts, EPUB caches, TLS and Wi-Fi.

### The HAL seam

```
CrossPoint lib/hal/HalDisplay.{h,cpp}
   -> freeink-sdk EInkDisplay (= freeink::FreeInkDisplay facade, libs/display/FreeInkDisplay/src/FreeInkDisplay.cpp)
      -> PanelDriver interface   libs/display/FreeInkDisplay/src/driver/PanelDriver.h
           display(fb, prev, Full|Half|Fast), displayStart/Finish (async),
           grey planes, deepSleep, refreshVcom, usesExternalBus()
   BoardProfile / capability flags   libs/hardware/BoardConfig/include/BoardConfig.h
```

Precedents for controller-less parallel panels, all confirmed (code):

1. `LgfxEpdDriver` on SDK `main` (`src/driver/LgfxEpdDriver.{h,cpp}`, docs `docs/lilygo-t5s3-support.md`). It expands 1 bpp into an 8-bit LovyanGFX canvas. The board injects pins and power hooks (TPS65185 + PCA9535) through `LgfxEpdConfig`. EPDiy v7 uses the same PMIC + expander topology.
2. **`EpdiyDriver`** on PR #262 (`libs/display/FreeInkDisplay/src/driver/EpdiyDriver.{h,cpp}`, EPDiy submodule `libs/display/epdiy` at `8570fdd2f1ed4b7b712112733183871d62b33ddb` on `Free-Ink/epdiy` branch `esp32s31`, board glue `libs/hardware/MetalioPlusBoard/`).
   - It maps Fast to `MODE_DU`, and Half/Full to `MODE_GC16`.
   - It runs the waveform pass on a pinned worker task.
   - It has a 16-level image path.
   - It is **hard-wired** to the Metalio board, the `E0470A14_AF` panel and the **ESP32-S31** (`epd_init(&metalioplus::epdBoard(), &E0470A14_AF, EPD_LUT_64K)`). Its header says a second EPDiy board "would inject them as a config, as LgfxEpdDriver does".

**Porting effort (estimated):**

- *Getting pixels on an ED078KC1:* moderate.
  1. Generalise `EpdiyDriver` into a config-injected driver (board def, `EpdDisplay_t`, VCOM, LUT option).
  2. Build it against upstream EPDiy's S3 LCD path instead of the S31 fork.
  3. Add a `JCPINK` `BoardProfile` and env.
  4. Remove or generalise the static 800x480 uses.
- *Meeting the page-turn KPI:* harder and unproven. See Porting risks.

### File paths

FP = `freeink-sdk`, CP = `crosspoint-reader`.

| Need | Path |
|---|---|
| Display driver / board defs | CP `lib/hal/HalDisplay.*`; FP `libs/display/FreeInkDisplay/src/driver/*` (LgfxEpd, It8951, Ssd1677, Uc81xx...), FP `libs/hardware/BoardConfig/include/BoardConfig.h`; PR #262 `EpdiyDriver.*` |
| Supported panels | FP `README.md` "What's included", `BoardConfig.h` profiles, `docs/*-support.md` |
| Colour / CFA | none for CFA. FP `PanelDriver::setAccentPlaneSlot` covers ED2208 / Spectra-6 accent planes only. |
| Front light | CP `lib/hal/HalFrontlight.*`; FP `libs/hardware/FrontlightManager/` (single PWM channel or **warm/cool PWM pair** with `setColorTemperature()`; Picco I2C dual-channel driver), confirmed (code) |
| IMU / tilt | CP `lib/hal/HalTiltSensor.*` (gyro flick: 270 deg/s threshold, 600 ms cooldown, 20 Hz poll); FP `libs/hardware/Imu/` (LSM6DS3TR-C, QMI8658, BMI270, SC7A20H). No tap detection. |
| Power / sleep | CP `lib/hal/HalPowerManager.*`; FP `libs/hardware/PowerManager/` (ext1 wake on S3, `armWakeOnPins`) |
| EPUB renderer | CP `lib/Epub/` (`Epub.cpp`, `Epub/Section.cpp`, `Page.cpp`, `ParsedText.cpp`, `parsers/`, `css/`, `hyphenation/`), CP `lib/GfxRenderer/`. FP `libs/book/FreeInkBook` is a separate engine that CrossPoint does not use (no includes found). |
| CJK fonts | CP `lib/Epub/Epub/CjkBreaks.*` (CJK line-break and kinsoku-style rules, Hangul), ruby support (README), CP `lib/EpdFont/` (`SdCardFont*`, `TtfEpdFont` = FreeType at runtime on PSRAM boards), `docs/sd-card-fonts.md` (`--intervals cjk`, at most 4096 intervals per style). No CJK font is built in. Vertical writing: unknown (not found in docs). |
| OPDS client | CP `src/activities/browser/OpdsBookBrowserActivity.*`, `src/network/OpdsHttpTransport.*`, `src/OpdsServerStore.*`; FP `libs/network/Opds/` (OPDS 1 + 2 parsers, auth) |
| Sync | CP `lib/KOReaderSync/KOReaderSyncClient.*`, `src/sync/SyncEngine.*` (extended crosspoint-sync API: bookmarks, clippings, stats) |

---

## 4. crossmux (`0x1abin/crossmux`)

A CrossPoint fork whose README says "Reading comes first", with apps, analytics and standby faces added. Its `freeink-sdk` submodule points at `0x1abin/freeink-sdk` (`c77ef90da4ffaa5e5ce35a238e572cc023260d5e`). Most of the extra features (games, WeRead) are out of scope for JCPInk.

**Reusable:**

- **Built-in Simplified-Chinese fallback fonts**: `lib/EpdFont/builtinFonts/notosans_cjk_{8,10,12,14,16,18}.h` and `notosans_cjk_common_intervals.h`, confirmed (code). Rare and Traditional characters need SD `.cpfont` files (README, reported). Toolchain: `docs/engineering/chinese-build.md`.
- **High-DPI profile**: `docs/engineering/high-dpi-ui-profile.md` (1.5x logical scaling on 1216x684).
- Memory rules: `docs/engineering/memory-and-allocation.md`, `hardware-constraints.md`.

Other categories: same paths as CrossPoint (identical `lib/hal`, `lib/Epub` and `src/` layout). LilyGo T5S3 (parallel panel) is "development-only" (README, reported).

---

## 5. crosspoint-sync (`crosspoint-reader/crosspoint-sync`)

Node (>= 22.13) + SQLite in one Docker image for `linux/amd64` and `linux/arm64`, so a NAS or Raspberry Pi works (reported).

- **100% KOSync-compatible** endpoints plus an extended `/api/v1`: lossless CrossPoint positions, bookmarks and clippings with tombstones, reading stats. Spec in `docs/API.md`, routes in `src/routes/kosync.ts` and `src/routes/v1/` (confirmed (code)).
- **OPDS**: `src/routes/opds.ts` is an *aggregator/proxy*. It lists the catalogs saved on the account and fetches them with their own logins, rewriting links so credentials stay on the right host (confirmed (code)). **It does not host a book library.** JCPInk still needs a library/OPDS server such as Calibre-Web, Kavita or Komga, which are outside this survey.
- Third-party connectors (Hardcover, Readwise, ...) are optional. `TOKEN_ENC_KEY` is needed only for those (reported).

Display / panel / CFA / front light / IMU / power / EPUB rendering: n/a. Cover and sleep-image rendering lives in `src/render/`.

---

## 6. CrossKobo (`Coral-coder/CrossKobo`)

A new MIT codebase (not a CrossPoint port) for the Kobo Libra Colour: MediaTek MT8113, 1 GB RAM, Linux, 7" Kaleido 3 at 1264x1680 (`docs/HARDWARE.md`, reported). The README explains why CrossPoint could not be ported: its renderer is monochrome by design and built around SD caching. The full replacement UI is "set aside for now" because touch handling failed on the device. Only the separate "Catalogues" package is current (reported). The last commit's author field is an AI assistant ("Claude").

| Need | Path |
|---|---|
| Display / CFA | `src/platform/screen.{h,cpp}` (`CfaMode { Default, Standard, Boost, Desaturate, Vivid, Mono }`), `src/platform/eink_ioctl.h` (MediaTek `hwtcon` CFA flags, waveform modes incl. `GLRC16`). Colour processing happens in the closed kernel TCON, so it does **not** transfer to ESP32. |
| Front light incl. warmth | `src/platform/power.{h,cpp}` (sysfs) |
| Power / sleep | `src/platform/power.cpp` |
| EPUB | `src/epub/{book,css,layout,xml,zip}.cpp` |
| Fonts | `src/gfx/font.cpp` (stb_truetype). CJK line breaking: none found (unknown). |
| OPDS / sync | `src/net/opds.cpp`, `src/app/opds_screen.cpp`, `src/catalogues/`; KOReader sync settings in `src/app/settings_screen.cpp` and `src/platform/power.cpp` (grep hit; details unknown) |

Use for JCPInk: the Linux-fallback reference, and requirements gate 5 ("consider modding an existing reader").

---

## 7. Glider + Caster (Modos Labs)

- **Glider**: Spartan-6 FPGA, DDR3 framebuffer, STM32H750, DP/DVI input. The README claims support for "both monochrome and color-filter-array (such as Kaleido(TM))" panels (reported). The README is also the best public e-ink reference: theory, waveforms, CFA, dithering, panel table.
- **Panel table** (`README.md`, Appendix "Screen List"), reported: **EC078KH6 = SC1452-GHD, Kaleido 3, 1872x1404, TTL, 40-pin, adapter 40P-A**. **EC078KH7 = SC1452-GHE**, same. ED078KC1 (Carta 1.2) uses the same 40P-A adapter. So the 7.8" Kaleido 3 panels are *reported* to share the ED078KC1 connector class. The pinout match itself is unverified (no datasheet in hand).
- **Caster** `rtl/spartan6/vin_colormixer.v` (confirmed (code)): a `COLORMODE="K3"` branch maps RGB to per-pixel R/G/B for "Kaleido 3", alternating by `c_cnt_x` / `c_cnt_y`. Build variants `8bit-k3` / `16bit-k3` are in `rtl/spartan6/par/write_build_config.sh`. The README warns that Kaleido 3 layouts vary: some panels use 1 pixel per colour, others 2R/2G/1B (reported). The panel-specific layout must be checked under a microscope or from a datasheet.

| Need | Path |
|---|---|
| Driver / boards | Glider `pcb/mainboard/` (`epd_power.kicad_sch`, ...), `pcb/40p-adapter-ab/`, `fw/` (STM32); Caster `rtl/` |
| Panels | Glider `README.md` "Screen List", "Compatible Screens" |
| CFA | Caster `rtl/spartan6/vin_colormixer.v`; Glider `README.md` "Color Filter Array" |
| Waveforms | Caster `waveform/`, `utils/caster_wvfm_asm`, `utils/caster_extwvfm_asm` |
| Front light / IMU / sleep / EPUB / CJK / OPDS | n/a (it is a monitor) |

---

## 8. epaper-reader-hw (`mathias4833`)

A small reader: ESP32-C6-WROOM-1-N8, 4.26" GDEQ0426T82 SPI panel (800x480), BQ24074, TPS63031, MAX17048, 600 mAh, 116 x 72 x 7.5 mm. It runs a CrossPoint fork (`README.md`, reported).

- **IMU part:** **LIS3DHTR** (LCSC C15134), 3-axis (schematic value `LIS3DHTR_C15134`, confirmed (code)). Nets `ACCEL_INT1` and `ACCEL_INT2` run to the MCU. The part sits on the always-on rail (`+3V3_AON`); README: "0.5uA" idle, so it is never switched off.
- **Firmware side:** the `mathias4833/freeink-sdk` commit `4faf159d7b` (read via the GitHub API) adds `ImuType::Lis3dh` at I2C `0x18` on SDA16/SCL17, 400 kHz, with `imuInterruptPin = 19`.
- **Tap-detection approach:** the README demos "double-tap page turning". The algorithm itself was **not located** in the commits I read, so it is **unknown**. Wiring INT1/INT2 plus an interrupt pin suggests the LIS3DH's built-in click/double-click engine, but that is an inference, not confirmed.
- **BOM cost claim** (README, reported, batch of 5): about **€60 per reader** = PCB components €20 + PCB fab/assembly ~€15 + 4.26" display €17-19 + 600 mAh battery ~€8 + 3D-printed enclosure ~€0.50. Shipping, duties and the microSD card are excluded.
- Other reusable ideas: a switchable peripheral rail for SD and display (`PERIPH_EN`, TPS22918), and single-sided assembly for thinness.

Paths: `epaper-reader-hw.kicad_sch` / `.kicad_pcb`, `images/schematic.svg`. Display driver, EPUB and OPDS live in the firmware fork, not here.

---

## 9. Silkscreen (`iandchasse/silkscreen-pcb`)

An ESP32-S3 (16 MB / 8 MB) reader mainboard for 4.26" **SPI** panels. It is not parallel, so it cannot drive ED078KC1 (reported). Its documentation is unusually careful (`docs/HARDWARE.md`).

**Warm/cool front light** (`docs/HARDWARE.md` section 7), reported:

- One **TPS923610** constant-current boost (up to 24.5 V, ~13.3 mA via R37 = 15 Ω).
- The two strings are selected by `COLOR_SEL` (IO40) and a 74LVC1G04 inverter. Colour temperature comes from time-multiplexing `COLOR_SEL`; brightness from `ADIM` PWM (IO42), which is analog dimming.
- Firmware timing rules: ADIM needs an enable pulse over 40 µs, and ADIM held low over 2.5 ms shuts the part down.
- Blending is "demonstrated on prototypes" but timing is "unvalidated".

**Failure log** (`docs/BOARD_FAILURES.md`): Case 1, "Smoke and charring at L2, U10 and C9". U10 is the front-light boost. The case is still open (reported). Treat it as a design risk if this block is copied.

Paths: power chain `docs/HARDWARE.md` sections 3.x; SD power gating section 5; GPIO map and firmware contract section 13; `silkscreen_pcb.kicad_sch`. There is no firmware release (closed beta).

---

## 10. BLL-eBookReader (`Lmart89`)

Linux design: Luckfox Core3506B (RK3506B, 3x Cortex-A7, 512 MB), **IT8951E** controller over SPI, TPS65185, 6" ED060XC5, Autodesk EAGLE files (`hardware/sch-pcb files/`). README: "Todavía no hay un prototipo funcional validado" (no validated prototype yet), and buttons and front light are still pending (reported).

It is relevant only as a Linux-fallback reference: SoM + IT8951 avoids the MCU bandwidth limit. Note that `hardware/datasheets/` redistributes vendor PDFs whose licensing is unknown. Firmware categories: none yet (`software/` holds notes only).

---

## License compatibility

Summary only, not legal advice. A lawyer should review this before the first hardware release.

| If JCPInk reuses... | Its license | What JCPInk inherits |
|---|---|---|
| EPDiy firmware (as a component) | `LGPL-3.0-or-later` | Changes to EPDiy files stay LGPL. On an MCU the whole firmware is statically linked, so users must be able to relink. Publishing full source satisfies that. The LGPLv3 "Installation Information" rule for user products means a shipped device must not lock the bootloader. Compatible with GPL-3.0 and with MIT application code. |
| **EPDiy hardware (v7 KiCad files)** | **`CC-BY-SA-4.0`** | Copying or modifying those KiCad files makes the derived board **CC-BY-SA-4.0** (attribution + ShareAlike). CC's only listed BY-SA-4.0-compatible software license is GPLv3; **CERN-OHL-S is not on that list**. A board derived from EPDiy files therefore cannot also absorb CERN-OHL-S files (Silkscreen, Glider). Whether redrawing a circuit from datasheet reference designs creates a derivative is **unknown** (legal question). |
| CrossPoint source | `MIT` | Keep notices. But CrossPoint's `licenses/README.md` says the **combined firmware is GPLv3 because it includes wolfSSL** (GPL-2.0-or-later). It also ships LGPL-2.1+ Arduino-ESP32, Apache-2.0 NimBLE/PNGdec/JPEGDEC, per-font licenses (`licenses/fonts.txt`) and EPDiy font layouts under LGPLv3 (`licenses/borrowed-code.txt`). Distributing JCPInk binaries means GPL-3.0 obligations, including Corresponding Source and the SDK revision. |
| FreeInk SDK | `MIT` (PR #262 adds EPDiy under LGPL-3.0) | Notices only; the EPDiy part as above. |
| crosspoint-sync | `MIT` | Notices only (runs as a separate server process). |
| Silkscreen / Glider hardware | `CERN-OHL-S-2.0` | A derived board becomes CERN-OHL-S: full sources must ship with products. |
| epaper-reader-hw | `CERN-OHL-W-2.0` | Changes to that design stay OHL-W; it can be combined with other blocks. |
| Caster RTL | `CERN-OHL-P-2.0` | Permissive; notices only. |
| CrossKobo | `MIT` | Notices only. |
| BLL | `GPL-3.0` / `CERN-OHL-S-2.0` | As GPL / OHL-S. |

### Recommended license set for JCPInk

- **Firmware: `GPL-3.0-or-later`** for the project. This matches what CrossPoint binaries already are (wolfSSL). It accepts LGPL-3.0 (EPDiy), MIT (CrossPoint, FreeInk), Apache-2.0 and LGPL-2.1+. Patches to upstream files keep the upstream license (MIT for CrossPoint/FreeInk, LGPL-3.0-or-later for EPDiy), so they can be upstreamed.
- **Server glue: `MIT`**, matching crosspoint-sync.
- **Hardware: `CERN-OHL-S-2.0`**, matching the current README intent, **on one condition**: draw the JCPInk board from datasheets and reference designs (TI TPS65185, Espressif), using EPDiy v7 and Silkscreen only as *references*, with no copied KiCad sheets or layouts from EPDiy. If the team prefers to fork EPDiy v7 KiCad files directly, the board must be **`CC-BY-SA-4.0`** instead, and then must not copy CERN-OHL-S blocks. Decide this before the first schematic commit; it is hard to undo.
- **Mechanical CAD/STL:** same license as the hardware (`CERN-OHL-S-2.0`).
- **Docs:** `CC-BY-SA-4.0`.

---

## Recommended reuse plan

**Depend on (pinned SHA, no fork):**

- **EPDiy** as an ESP-IDF component. Define the JCPInk board (`EpdBoardDefinition`) and the panel (`EpdDisplay_t` for ED078KC1, later EC078KH6/KH7) in JCPInk code. `epd_init()` takes both as pointers, so no fork is needed. Send real fixes upstream.
- **crosspoint-sync** via Docker on the PC/NAS, for KOSync plus the extended sync and OPDS aggregation.
- A separate **OPDS library server** (Calibre-Web, Kavita or similar; not surveyed here) behind crosspoint-sync's OPDS proxy.

**Fork (thin, rebase often, upstream what we can):**

- **freeink-sdk**: turn PR #262's `EpdiyDriver` into a config-injected driver (board, panel, VCOM, LUT option) that builds on the **ESP32-S3** with upstream EPDiy. Add a `JCPINK` `BoardProfile` (1872x1404, keys, warm/cool `FrontlightConfig`, IMU). Aim to upstream it, since FreeInk's README invites new devices as "data".
- **crosspoint-reader**: a build env and board tag for JCPInk, a high-DPI UI profile (crossmux's 1.5x profile is the starting point; 300 PPI needs more), and fixes for the 66 static-geometry references.

**Reference only (read, re-implement, attribute):**

- EPDiy `s3_color_implementation`: CFA pixel mapping and gamma, for a later colour side-track.
- epdiy-hardware **v7** (TPS65185 + PCA9555 sequencing, 40-pin FH12 pinout) and **v7-kaleido-34** (RY3730 warm/cold front light).
- **Silkscreen**: TPS923610 warm/cool driver, power chain, SD gating, failure log.
- **epaper-reader-hw**: always-on LIS3DH, peripheral rail gating, cost model.
- **Glider/Caster**: Kaleido 3 colour mixing, panel table, 40P adapter.
- **crossmux**: CJK font packs, high-DPI profile.
- **CrossKobo** and **BLL**: Linux fallback and Kobo-mod option.

---

## Porting risks

1. **No 7.8" waveform.** EPDiy drives ED078KC1 with an ED047TC2 (4.7") waveform on `main` and ED097TC2 on the colour branch. Its docs recommend vendor waveforms for V7. A matching `.wbf` must be obtained and converted (`scripts/waveform_hdrgen.py`). For **EC078KH6/KH7 there is nothing in EPDiy at all**: no panel definition, no CFA mapping and no colour waveform (confirmed (code), all branches). This feeds requirements gate 1.
2. **Page-turn latency vs KPI**, estimated:
   - At `bus_speed 11` MHz x 16 bit = 8 px per clock, one 2.63 Mpx frame takes at least ~30 ms, ignoring row overhead.
   - The built-in DU mode has 15-25 phases, so DU ≈ **0.45-0.75 s**. GC16 has 38-57 phases, so ≈ **1.1-1.7 s**.
   - The KPI is a B/W page turn p95 ≤ 500 ms, so this must be **measured early**. Vendor waveforms or lower phase counts may change it. This is gate 2.
3. **PSRAM size.** Buffers alone take about 5.95 MiB (FreeInk planes + EPDiy front/back/diff). That leaves about 2 MiB on an 8 MB module. 16 MB PSRAM (N16R16V) has a mixed report ([#408](https://github.com/vroland/epdiy/issues/408)).
4. **PSRAM bandwidth.** `epd_draw_base` reads the 1-byte-per-pixel difference buffer (2.63 MB) for each waveform frame. At ~30 ms per frame that is about **88 MB/s** of PSRAM reads (estimated) while the CPU also uses PSRAM. Octal PSRAM is mandatory ([#311](https://github.com/vroland/epdiy/discussions/311)). Dirty-line skipping helps only on partial updates.
5. **Tall-panel LCD hack.** `LINE_BATCH 1000` frame restarts apply to 1404 lines. They shifted the CFA pattern on a 1680-line panel ([#256](https://github.com/vroland/epdiy/issues/256)). This matters directly for Kaleido pixel/filter alignment.
6. **The `EpdiyDriver` is not on SDK `main`.** It lives in an open PR, targets the ESP32-S31 (a forked EPDiy with S31 LUT changes and shrunk line queues) and is hard-wired to one board. The S3 path must be re-validated.
7. **The UI is 800x480-centric.** There are 66 static-geometry references and themes tuned for about 220 PPI; the high-DPI profile only goes to 1.5x on 1216x684. 300 PPI on 7.8" needs a new scale profile and font sizes.
8. **Colour would be a new renderer path.** CrossPoint renders 1 bpp plus 2 grey planes. Colour EPUB images need an RGB-to-CFA path (EPDiy colour-branch math or Caster K3 logic) and colour waveforms. Treat colour as a side-track, as the requirements already say.
9. **Front light.** EPDiy has no front-light code. The two open warm/cold circuits are 6"/4.26" designs: RY3730 on v7-kaleido-34, and TPS923610 on Silkscreen, which has an open smoke failure (Case 1). The 7.8" panel's front-light Vf/If is unknown until we have its datasheet. FreeInk's `FrontlightManager` warm/cool mixing is reusable in firmware.
10. **Tap gesture.** No reusable tap-detection firmware was found. FreeInk's IMU module only does tilt/flick (gyro), and the LIS3DH algorithm in the mathias4833 fork was not located. IMU tap stays exploratory, as in gate 4.
11. **License lineage.** EPDiy hardware (CC-BY-SA-4.0) and Silkscreen/Glider (CERN-OHL-S) cannot both be copied into one board's source files. Pick the lineage before drawing.
12. **Upstream churn.** CrossPoint and FreeInk commit daily, so fork drift is a real cost. EPDiy is slower, and its colour branch is explicitly not headed for a merge.
13. **EPDiy v7 is a dev board, not a thin reader.** It uses a TP4056 linear charger and a CH340C. The "<13 µA" deep-sleep figure is reported for V5 only. JCPInk's standby KPI (≤ 100-200 µA whole device) needs its own power design and measurement.
14. **"Tested" ED078KC1 support is a README claim.** There are no published refresh measurements for it, and none were found in issues or by web search.

## Sources

- Pinned clones listed above, read locally.
- GitHub REST API (2026-12-12): epdiy issues [#256](https://github.com/vroland/epdiy/issues/256), [#266](https://github.com/vroland/epdiy/issues/266), [#366](https://github.com/vroland/epdiy/issues/366), [#369](https://github.com/vroland/epdiy/pull/369), [#391](https://github.com/vroland/epdiy/issues/391), [#408](https://github.com/vroland/epdiy/issues/408), [#442](https://github.com/vroland/epdiy/issues/442); FreeInk PRs [#166](https://github.com/Free-Ink/freeink-sdk/pull/166) and [#262](https://github.com/Free-Ink/freeink-sdk/pull/262); `mathias4833/freeink-sdk` commits `4faf159d7b` and `5930cb9dbc`.
- Web: [epdiy discussion #311](https://github.com/vroland/epdiy/discussions/311); [hackaday.io epdiy v7 log](https://hackaday.io/project/181938-diy-epub-reader/log/224689-new-epdiy-version-7) (no speed numbers); E Ink product pages for [EC078KH6](https://www.eink.com/product/detail/EC078KH6) and [EC078KH7](https://www.eink.com/product/detail/EC078KH7), seen only as search-result summaries and not opened, so treat their contents as reported: KH6 lists glass touch + front light; KH7 lists B/W 1404x1872 and colour 702x936.
