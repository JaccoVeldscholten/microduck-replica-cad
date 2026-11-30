# Microduck — Stock White print library (Feetech)

Per-part STLs for printing a **stock white Microduck**, sorted by **material → color**.
Geometry extracted from the Feetech Bambu Studio print project
(`打印/microduck-飞特版-BambuStudio2026-11-19.3mf`, release v2.2). Units are mm,
print-ready — but **re-slice with your own machine/material settings** (these carry
no slicer profile).

> Source & license: CAD by **机械行者Robo**, **CC BY-NC-SA 4.0** (non-commercial,
> attribution, share-alike). Companion repo: `fanhao375/microduck-replica-cad`.

## Folders

```
PLA/White/   body & structure (34 parts) — print in white PLA
PLA/Black/   noenoeil (eyes) — one black accent part
TPU/White/   flexible parts — print in TPU (see list)
PETG/White/  empty — optional: reprint load-bearing parts (hips/ankles/legs) in PETG for strength
_plate-previews/  plate_1..6.png from the 3MF, to identify parts visually
```

## Material plan (the important bit)

| Material | Parts | Notes |
|---|---|---|
| **PLA (white)** | shells, head shells, neck(s), legs, hips, feet, soles, ankles, face, jaw (hard), trunk_base, motor/power/PCB supports, yaw/roll parts | the whole visible body — stock = white |
| **PLA (black)** | `noenoeil` (eyes) | contrast accent; move to White if you want an all-white duck |
| **TPU** | `jaw_soft`, `soft_mouth_top`, `combined_tire` ×4 | flexible — **must be TPU**, not PLA |

**Roller-skate variant (optional):** `combined_tire` ×4 (TPU), `roller_support` ×2,
`bearing_roll` ×2, `yaw2roll`. Skip these for a normal walking duck.

## Notes on filenames

- `_2`, `_3`, `_4` suffix = additional instances (quantity > 1 on the plates).
- Some `*_left` parts are mirrored to make the right side — check the plate
  previews / assembly manual (`../安装说明书`) before printing a full set.
- `ankle_right1` keeps its source numbering; it's the right ankle.

## Printing on the Snapmaker A250

- **PLA** on the PLA extruder; standard PLA profile. Most body parts print fine
  flat; shells may want supports — check orientation against the plate previews.
- **TPU** needs a flexible-filament-capable setup and slow speed; print the
  `TPU/` parts separately.
- Start with **one small test part** (e.g. `noenoeil` or `banana_pcb_locker_PCB`)
  to dial in the first layer before committing to the big shells.

Regenerate this library from the 3MF with `scripts/extract-stock-white.py` (see repo root).
