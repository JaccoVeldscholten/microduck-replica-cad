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
PLA/White/    body & non-structural (20) — shells, neck, face, jaw, supports, roller bits
PLA/Black/     eyes (1) — noenoeil
PETG/White/   load-bearing (12) — legs, hips, ankles, feet, rigidity plates
TPU/Orange/    beak (2) — jaw_soft, soft_mouth_top
TPU/White/     soles (2) — sole_left, sole_right
TPU/Black/     roller tires (4) — combined_tire  ·  roller variant only
_plate-previews/  plate_1..6.png from the 3MF, to identify parts visually
```

> Stock spec is all-PLA; we moved the load-bearing parts to **PETG** (duck falls
> while learning to walk → PLA is brittle + softens under servo heat). Want pure
> stock? Print the PETG folder in PLA too.

## Material / colour plan

| Material · colour | Parts | Why |
|---|---|---|
| **TPU · orange** | `jaw_soft`, `soft_mouth_top` | the flexible orange **beak** |
| **TPU · white** | `sole_left`, `sole_right` | grippy flexible **soles** |
| **TPU · black** | `combined_tire` ×4 | roller-skate tires — **optional**, only for the roller variant |
| **PETG · white** | `leg` ×2, `left/right_upper_leg`, `hip_l` ×2, `ankle_left`, `ankle_right1`, `foot_left/right`, `upper_leg_rigidity_plate` ×2 | load-bearing / impact |
| **PLA · white** | shells, `neck` ×2, `neck_pitch`, `face_part`, `jaw`, `trunk_base`, motor/power/PCB supports, `yaw2roll` ×2, `yaw_roll_motion`, `roller_support` ×2, `bearing_roll` ×2 | body & structure |
| **PLA · black** | `noenoeil` | eyes |

## Notes on filenames

- `_2`, `_3`, `_4` = extra instances (quantity > 1 on the plates).
- Some `*_left` parts are mirrored for the right side — check plate previews /
  assembly manual (`../安装说明书`) before printing a full set.
- `ankle_right1` keeps its source numbering; it's the right ankle.

## Printing on the Snapmaker A250 (NijnZeeMaker)

- **Nozzle 1 = PETG** (235 °C), **Nozzle 2 = PLA** (200 °C). No TPU loaded by
  default — swap filament for the `TPU/` parts (orange for the beak!).
- Slicer doesn't know colour → load the right colour on the nozzle you use.
- Start with **one small test part** (`noenoeil` or `banana_pcb_locker_PCB`) to
  dial in the first layer before the big shells.

Regenerate from the 3MF: `scripts/extract-stock-white.py <3mf-unzip-dir> <out-dir>`
(it clears the out-dir, so this README is restored from git).
