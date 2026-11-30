# Microduck — White/Black PETG print library (Feetech)

Per-part STLs for printing the Microduck **entirely in PETG**, sorted by colour.
Geometry extracted from the Feetech Bambu Studio print project
(`打印/microduck-飞特版-BambuStudio2026-11-19.3mf`, release v2.2). Units are mm,
print-ready — **re-slice with your own machine settings** (no slicer profile baked in).

> Source & license: CAD by **机械行者Robo**, **CC BY-NC-SA 4.0** (non-commercial,
> attribution, share-alike). Companion repo: `fanhao375/microduck-replica-cad`.

## Folders

```
PETG/White/  body & structure (32) — shells, neck, face, jaw, legs, hips, ankles, feet, supports
PETG/Black/  accents (9) — eyes, beak (jaw_soft + soft_mouth_top), soles, roller tires
_plate-previews/  plate_1..6.png from the 3MF, to identify parts visually
```

**Everything is PETG** (Jacco's choice): tougher, less brittle, and more
heat-resistant than PLA — good for a duck that falls while learning to walk.
Filament: **white PETG** for the body, **black PETG** for the accents.

> Trade-off vs. stock: the beak and soles are normally flexible TPU. In rigid
> PETG they won't flex — fine cosmetically, just less grip/give. Reprint those in
> TPU later if you want the squish.

## Colour plan

| Colour | Parts |
|---|---|
| **White** | shells (`left/right_shell`, `top/bottom_head_shell`), `neck` ×2, `neck_pitch`, `face_part`, `jaw`, `trunk_base`, `leg` ×2, `left/right_upper_leg`, `hip_l` ×2, `ankle_left`, `ankle_right1`, `foot_left/right`, `upper_leg_rigidity_plate` ×2, `motor/power/PCB` supports, `yaw2roll` ×2, `yaw_roll_motion`, `roller_support` ×2, `bearing_roll` ×2 |
| **Black** | `noenoeil` (eyes), `jaw_soft` + `soft_mouth_top` (beak), `sole_left/right` (soles), `combined_tire` ×4 (roller tires — optional) |

**Roller-skate variant is optional** — skip `combined_tire`, `roller_support`,
`bearing_roll`, `yaw2roll` for a normal walking duck.

## Notes on filenames

- `_2`, `_3`, `_4` = extra instances (quantity > 1 on the plates).
- Some `*_left` parts are mirrored for the right side — check plate previews /
  assembly manual (`../安装说明书`) before printing a full set.
- `ankle_right1` keeps its source numbering; it's the right ankle.

## Printing on the Snapmaker A250 (NijnZeeMaker)

- **PETG on nozzle 1** (235 °C / bed 65). Load **white** for the `White/` folder,
  **black** for the `Black/` folder. The slicer doesn't know colour.
- Start with **one small test part** (`noenoeil` or `banana_pcb_locker_PCB`) to
  dial in the first layer before the big shells.

Regenerate from the 3MF: `scripts/extract-stock-white.py <3mf-unzip-dir> <out-dir>`
(it clears the out-dir, so this README is restored from git).
