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
PLA/White/   body & non-structural (20 parts) — shells, neck, face, supports, roller bits
PLA/Black/   noenoeil (eyes) — one black accent part
PETG/White/  load-bearing (14 parts) — legs, hips, ankles, feet, soles, rigidity plates
TPU/White/   flexible (6 parts) — jaw_soft, soft_mouth_top, combined_tire ×4
_plate-previews/  plate_1..6.png from the 3MF, to identify parts visually
```

> Stock spec is all-PLA; we moved the load-bearing parts to **PETG** because the
> duck falls while learning to walk and PLA is brittle + softens under servo heat.
> Prefer pure-stock? Just print the PETG folder in PLA too.

## Material plan

| Material | Parts | Why |
|---|---|---|
| **PETG (white)** | `leg` ×2 · `left/right_upper_leg` · `hip_l` ×2 · `ankle_left` · `ankle_right1` · `foot_left/right` · `sole_left/right` · `upper_leg_rigidity_plate` ×2 | load-bearing / impact — tougher, less brittle, more heat-resistant |
| **PLA (white)** | shells, neck(s), neck_pitch, face_part, jaw, trunk_base, motor/power/PCB supports, yaw/roll, roller_support ×2, bearing_roll ×2 | non-structural body — stock = white |
| **PLA (black)** | `noenoeil` (eyes) | contrast accent; move to White for all-white |
| **TPU** | `jaw_soft`, `soft_mouth_top`, `combined_tire` ×4 | flexible — **must be TPU** |

**Roller-skate variant (optional):** `combined_tire` ×4 (TPU), `roller_support` ×2,
`bearing_roll` ×2, `yaw2roll` ×2. Skip for a normal walking duck.

## Notes on filenames

- `_2`, `_3`, `_4` suffix = additional instances (quantity > 1 on the plates).
- Some `*_left` parts are mirrored to make the right side — check the plate
  previews / assembly manual (`../安装说明书`) before printing a full set.
- `ankle_right1` keeps its source numbering; it's the right ankle.

## Printing on the Snapmaker A250 (NijnZeeMaker)

- **Nozzle 1 = PETG** (235 °C), **Nozzle 2 = PLA** (200 °C). No TPU loaded by
  default — swap filament for the `TPU/` parts.
- Slicer doesn't know colour → load **white** on the nozzle you use for the body.
- Start with **one small test part** (`noenoeil` or `banana_pcb_locker_PCB`) to
  dial in the first layer before the big shells.

Regenerate from the 3MF: `scripts/extract-stock-white.py <3mf-unzip-dir> <out-dir>`
(note: it clears the out-dir, so this README is restored from git).
