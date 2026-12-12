# Requirements & decisions

Evidence labels used across docs: **confirmed** (datasheet / measured / built), **reported** (third party), **estimated**, **unknown**.

## Fixed

| Item | Decision |
|---|---|
| Size | ~7.8", 1872×1404 (300 PPI B/W). 7" only as fallback |
| Thin & light | Primary goal. Track reading-area thickness, max thickness, mass and grip torque separately |
| Page turn | Physical Prev/Next keys, usable offline and without touch |
| Pen / handwriting | Out of scope — no stylus, no EMR/MPP digitizer |
| Color | **Decided 2026-12-12: color is the main product.** Kaleido 3 EC078KH7 is the primary panel; B/W ED078KC1 is the known-good bring-up reference and fallback. Color has to win on mass (≤ 200 g vs. ≥ 265 g retail) and thinness, not price |
| OS | No Android. Compare ESP32-S3 + RTOS vs. lightweight Linux |
| Architecture | Offline-first; self-hosted server (PC/NAS) adds library, conversion, sync |
| Build | Self-designed PCB (KiCad), 3D-printed / mixed-material enclosure |
| Non-goals | Waterproofing, speaker, camera |

## Open (to be decided with evidence)

| Item | Notes |
|---|---|
| Warm/cold front light | Strongly recommended for night reading |
| Capacitive touch | Helps library / highlights / dictionary; not a pen |
| IMU gestures | Exploratory, never the only input; off by default for risky gestures |
| Battery size | 1500 / 2000 / 2500 mAh trade-off vs. mass and thickness |
| Full PDF support | Likely server-side pre-render if needed |

## Go / no-go gates

1. No public KH7 datasheet exists, so its pinout and rails are verified unpowered against ED078KC1 (panels.md §9) before first power-up. If that can't be done safely, or color is unusable with a borrowed waveform → ship B/W MVP, keep color as a side track.
2. ESP32-S3 too slow / short on RAM → measure server pre-render + cache first, then consider Linux SoM (not Android).
3. Flat slab fails grip / stiffness tests → asymmetric grip.
4. IMU false triggers or idle drain → demote to optional (orientation / double-tap only).
5. DIY cost ≈ comparable retail device → shrink scope or consider modding an existing reader.

## Initial KPIs (proposals, not yet confirmed)

| Test | Target |
|---|---|
| Page turn (B/W) | key → readable page p95 ≤ 500 ms |
| Switch to cached book | p95 ≤ 2 s |
| Offline | 24–72 h offline reading, progress survives reboot, no loss on reconnect |
| Standby | whole-device ≤ 100–200 µA (stretch) |
| Mass | flat ≤ 200 g, grip ≤ 210 g (stretch < 180 g) |
