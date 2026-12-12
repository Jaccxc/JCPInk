# JCPInk

An open, hackable ~7.8" e-paper reader: thin, light, physical page-turn keys, no Android.

Status: **research / feasibility** — nothing here is a working device yet.

## Goals

- 7.8" 1872×1404 panel — Kaleido 3 color (EC078KH6/KH7) preferred, ED078KC1 B/W as the low-risk fallback
- Very thin and light; two enclosures explored in parallel: flat slab vs. asymmetric grip
- Physical Prev / Next / Menu keys that always work (offline, no touch)
- Offline-first reading, optionally synced with your own server (OPDS, KOSync)
- Optional: warm/cold front light, capacitive touch, IMU gestures (tap / flip / rotate)
- Explicitly **not**: pen / handwriting, waterproofing, speakers, camera, Android

## Layout

| Path | What |
|---|---|
| `docs/requirements.md` | Requirements and decision log |
| `docs/research/` | Panel, driver, open-source and component research with sources |
| `hardware/` | KiCad projects (later) |
| `mechanical/` | Enclosure CAD / STL (later) |
| `firmware/` | Device firmware (later) |
| `server/` | Self-hosted sync / library glue (later) |

Builds on [EPDiy](https://github.com/vroland/epdiy), [CrossPoint Reader](https://github.com/crosspoint-reader/crosspoint-reader) and friends — see `docs/research/open-source.md`.

## License

TBD (likely CERN-OHL-S for hardware, GPL-compatible for firmware, matching upstream projects).
