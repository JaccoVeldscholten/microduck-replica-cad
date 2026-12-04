# Microduck print checklist

Every printed part of the walking duck (Feetech version, 3MF 2026-11-19): **35 parts**.
Printer: Snapmaker A250, nozzle 1 (T0, PETG 235/65). All parts are printed **one per job**,
in the **designer's orientation** (from the 3MF), with **tree support** (`support=true`).
STLs: `stock-white/<material>/<colour>/<part>.stl`. Printer-MCP model name = `duck_<part>`.

`status`: `—` = to do · `sliced` = G-code ready on the MCP · `queued` · `printing` ·
`done YYYY-MM-DD` · `failed YYYY-MM-DD (reason)` · `check` = printed earlier, needs inspection.
Support rule: only where there is a real overhang (> ~50 mm² region) — yaw2roll, banana_pcb_locker and bearing_roll print without.
Colour is written out in text (Jacco is colour-blind).

## Black PETG (servo / mechanical brackets) — 15 parts
| # | Part | Qty | Colour | MCP model | Time/each | Status | Notes |
|---|------|----:|--------|-----------|----------:|--------|-------|
| 1 | yaw2roll | 1/2 | black PETG | duck_yaw2roll | 17 min | done 2026-12-01 | reprint without support (prettier); first test piece (with support) = spare |
| 2 | yaw2roll | 2/2 | black PETG | duck_yaw2roll | 17 min | done 2026-12-01 | no support (only tiny overhangs) |
| 3 | yaw_roll_motion | 1 | black PETG | duck_yaw_roll_motion | 41 min | done 2026-12-01 | old one (servo_b) was upside down |
| 4 | neck_pitch | 1 | black PETG | duck_neck_pitch | 43 min | done 2026-12-01 | v1 upright done (spare); reprint tipped 90°, no support |
| 5 | leg | 1/2 | black PETG | duck_leg | 24 min | done 2026-12-01 | servo_b print failed → reprint |
| 6 | leg | 2/2 | black PETG | duck_leg | 24 min | done 2026-12-01 | |
| 7 | hip_l | 1/2 | black PETG | duck_hip_l | 37 min | ✅ done (bed zwart_vrij) | same part for both hips |
| 8 | hip_l | 2/2 | black PETG | duck_hip_l | 37 min | ✅ done (bed zwart_vrij) | |
| 9 | ankle_left | 1 | black PETG | duck_ankle_left | 63 min | ✅ done (bed zwart_sup1) | |
| 10 | ankle_right | 1 | black PETG | duck_ankle_right | 63 min | ✅ done (bed zwart_sup2) | |
| 11 | motor_support | 1 | black PETG | duck_motor_support | 75 min | ✅ done (bed zwart_sup1) | |
| 12 | power_support | 1 | black PETG | duck_power_support | 2h35 | ✅ done (bed zwart_sup2) | with brim (tall, small footprint) |
| 13 | banana_pcb_locker | 1 | black PETG | duck_banana_pcb_locker | 3 min | ✅ done (bed zwart_vrij) | no support |
| 14 | bearing_roll | 1/2 | black PETG | duck_bearing_roll | 6 min | ✅ done (bed zwart_vrij) | hip-roll bearing seat; no support; designer suggests aluminium |
| 15 | bearing_roll | 2/2 | black PETG | duck_bearing_roll | 6 min | ✅ done (bed zwart_vrij) | |

## White PETG (shells / body / head) — 15 parts
| # | Part | Qty | Colour | MCP model | Time/each | Status | Notes |
|---|------|----:|--------|-----------|----------:|--------|-------|
| 16 | top_head_shell | 1 | white PETG | | | — | stands ~116 mm upright → brim |
| 17 | bottom_head_shell | 1 | white PETG | | | — | stands ~116 mm upright → brim |
| 18 | face_part | 1 | white PETG | | | — | |
| 19 | jaw | 1 | white PETG | | | — | (designer render: red) |
| 20 | neck | 1/2 | white PETG | | | — | designer suggests aluminium |
| 21 | neck | 2/2 | white PETG | | | — | |
| 22 | trunk_base | 1 | white PETG | | | — | designer suggests aluminium |
| 23 | left_shell | 1 | white PETG | | | — | |
| 24 | right_shell | 1 | white PETG | | | — | |
| 25 | left_upper_leg | 1 | white PETG | | | — | |
| 26 | right_upper_leg | 1 | white PETG | | | — | |
| 27 | upper_leg_rigidity_plate | 1/2 | white PETG | | | — | designer suggests aluminium |
| 28 | upper_leg_rigidity_plate | 2/2 | white PETG | | | — | |
| 29 | foot_left | 1 | white PETG | | | — | (designer render: red) |
| 30 | foot_right | 1 | white PETG | | | — | (designer render: red) |

## TPU accents — 5 parts
| # | Part | Qty | Colour | MCP model | Time/each | Status | Notes |
|---|------|----:|--------|-----------|----------:|--------|-------|
| 31 | jaw_soft | 1 | red TPU | | | — | designer: TPU |
| 32 | soft_mouth_top | 1 | red TPU | | | — | designer: TPU |
| 33 | noenoeil (eye) | 1 | orange TPU | | | — | Jacco 2026-12-01: TPU orange |
| 34 | sole_left | 1 | yellow TPU | | | — | Jacco's choice (designer: hard) |
| 35 | sole_right | 1 | yellow TPU | | | — | Jacco's choice (designer: hard) |

**Progress:** 15/35 done · black 15/15 ✅ · yaw_roll_motion reprinted with support · white 0/15 (face_part done; wit_klein came loose → reprint) · TPU 0/5.
Next: black parts via the queue ("Bed leeg → start volgende"), one part per job.

## Support decisions (Jacco, 2026-12-01, via review page)
Review page: https://claude.ai/artifact/YLzCJ6LbPDJEFLSaAdbR27 · support type = **normaal (blocks), never tree**.

| Part | Orientation | Support | Time |
|---|---|---|---|
| hip_l ×2 | tipped 90° (`prints/oriented/hip_l.stl`) | none (only holes left) | 27 min |
| neck_pitch | tipped 90°, U open upward (`prints/oriented/neck_pitch.stl`) | none | 26 min |
| power_support | lying, visible side up (`prints/oriented/power_support.stl`) | normaal + brim (plate is 8 mm above bed) | 1.6 h |
| ankle_left / ankle_right | designer | normaal | ~65 min each |
| leg ×2 | designer | normaal | 24 min |
| motor_support | designer | normaal | 72 min |
| yaw_roll_motion | designer | normaal (reprinted on zwart_sup1) | 38 min |
| yaw2roll, bearing_roll, banana_pcb_locker | designer | none | |

## White PETG plan (visible parts → `mooi=true`)
**White on nozzle 2 is HS-PLA Frost White (not PETG):** `slice_model(..., extruder=2, materiaal="PLA", z_offset=-0.05, mooi=true)`. face_part was printed at PETG temps (235 °C) → quality not OK.
Tested slices 2026-12-01 (4 walls, 15 % infill, `slice_model(..., mooi=true)`: outer wall 20 mm/s, ironing on top layer, monotonic top skin, seam in inner corners). Wifi limit ≈ 5 MB.

| Part | Layer | Time | G-code | Route |
|---|---|---|---|---|
| left_shell / right_shell | 0.12 | 2.6 h each | 4.3 MB | wifi |
| face_part | 0.12 | 1.5 h | 2.0 MB | wifi |
| jaw | 0.12 | 2.6 h | 3.2 MB | wifi |
| left_upper_leg / right_upper_leg | 0.12 | 1.2 h each | 1.0 MB | wifi |
| upper_leg_rigidity_plate ×2 | 0.12 | 26 min each | 0.7 MB | wifi |
| neck / neck_2 | 0.12 | 6 min each | 0.1 MB | wifi |
| trunk_base | 0.12 | 20 min | 0.3 MB | wifi |
| foot_left / foot_right | 0.16 | 2.7 h each | 3.8 MB | wifi (0.12 = 5.1 MB, too big) |
| bottom_head_shell | 0.16 | 5 h | 5.8 MB | **USB stick** (or 0.2 = 4.7 MB via wifi) |
| top_head_shell | 0.16 | 6 h | 10.5 MB | **USB stick** (0.2 is still 8.4 MB) |

Head shells are tall (116 mm) with a busy cross-section → big G-code whatever the settings; ironing/walls barely matter. Upright head shells: add a brim.

## Bearings to buy (bought parts)
Thin-section **deep groove ball bearings**, non-standard sizes (no ISO number) → search by size.
Take **ZZ** (metal shields, lighter running than 2RS). Counts checked against the designer's 3D model.

| Size (ID × OD × W) | Qty | +spare | Where | Status |
|---|---:|---:|---|---|
| 16 × 22 × 4 mm | 11 | 2 | trunk 2 (hip yaw), yaw2roll 2, hip_l 2, upper legs 2, neck_pitch 1, yaw_roll_motion 2 | to buy |
| 10 × 15 × 3 mm | 3 | 1 | ankles 2, head 1 | to buy |

Not these: 6700 = 10×15×**4** (1 mm too thick), 6702 = **15**×21×4, 6703 = **17**×23×4.
6 × 12 × 3 mm (×4) is only for the roller-skate variant → not needed.

## Not printed (optional roller-skate variant)
`stock-white/_optioneel_rolschaats/`: combined_tire ×4 (TPU), roller_support ×2 (PETG).

## Print history
| Date | MCP model | Result | Notes |
|------|-----------|--------|-------|
| 2026-11-30 | zwart_servo_b | bad | old pipeline: wrong orientation + no support (yaw2roll ×2 floating, yaw_roll_motion + neck_pitch upside down); nothing usable — all reprint |
| 2026-12-01 | duck_yaw2roll | OK | test piece: designer orientation + tree support; support turned out unnecessary for this part |
| 2026-12-01 | duck_yaw2roll (2/2) | failed | started 10:55, hung at Z 0.2 (RUNNING/Idle, no file) → printer rebooted, nothing printed; requeued |
| 2026-12-01 | duck_yaw2roll | OK | restarted 12:06 after printer reboot, no support |
| 2026-12-01 | duck_yaw2roll (2/2) | OK | 12:34, wifi dropped mid-print, print continued |
| 2026-12-01 | duck_yaw_roll_motion | OK | 12:55 |
| 2026-12-01 | duck_neck_pitch | OK (spare) | 13:50, upright, old orientation |
| 2026-12-01 | duck_neck_pitch (tipped) | OK, good quality | 14:20–14:46, no support |
| 2026-12-01 | duck_leg (1/2) | OK | 15:48, normaal support |
| 2026-12-01 | duck_leg (2/2) | OK | 16:43 |
| 2026-12-01 | bed zwart_vrij (hip_l×2 tipped, banana, bearing_roll×2) | ✅ done | 20:10–~21:45, no support |
| 2026-12-01 | bed zwart_sup1 (ankle_left, motor_support, yaw_roll_motion) | ✅ done | 22:47–~01:50, normaal support |
| 2026-12-01 | bed zwart_sup2 (ankle_right, power_support lying) | ✅ done | 07:27–~10:15, normaal support + brim |
| 2026-12-03 | bed wit_klein (rigidity plate ×2, neck, neck_2, trunk_base) | ⚠️ came loose | 20:10–21:39, no brim, Z not tuned, nozzle 2 white PETG 235 °C, mooi 0.12, 75 min |
| 2026-12-04 | eerste-laag-test | OK | nozzle 2 white PETG: re-select T1 after G28 (after a reboot it printed on nozzle 1), z_offset −0.05 mm = good |
| 2026-12-04 | face_part | ✅ done (check) | 09:12–10:50, nozzle 2, mooi 0.12, z_offset −0.05, 88 min |
| 2026-12-04 | bed wit_klein reprint | stopped 11:07 (PETG temps on PLA) | 11:03, nozzle 2, mooi 0.12, z_offset −0.05, brim, 84 min |
| 2026-12-04 | bed wit_klein (PLA) | ✅ done (check) | 11:10–12:42, nozzle 2 HS-PLA 200 °C, mooi 0.12, z_offset −0.05, brim |
| 2026-12-04 | top_head_shell | printing | 12:51, PLA 200 °C, mooi 0.12, z_offset −0.05, no brim, ~8 h, 13.9 MB went over wifi |
