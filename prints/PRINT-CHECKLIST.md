# Microduck print checklist

Every printed part of the walking duck (Feetech version, 3MF 2026-11-19): **35 parts**.
Printer: Snapmaker A250, nozzle 1 (T0, PETG 235/65). All parts are printed **one per job**,
in the **designer's orientation** (from the 3MF), with **tree support** (`support=true`).
STLs: `stock-white/<material>/<colour>/<part>.stl`. Printer-MCP model name = `duck_<part>`.

`status`: `—` = to do · `sliced` = G-code ready on the MCP · `queued` · `printing` ·
`done YYYY-MM-DD` · `failed YYYY-MM-DD (reason)` · `check` = printed earlier, needs inspection.
Colour is written out in text (Jacco is colour-blind).

## Black PETG (servo / mechanical brackets) — 15 parts
| # | Part | Qty | Colour | MCP model | Time/each | Status | Notes |
|---|------|----:|--------|-----------|----------:|--------|-------|
| 1 | yaw2roll | 1/2 | black PETG | duck_yaw2roll | 26 min | printing | **test piece**, started 2026-12-01 |
| 2 | yaw2roll | 2/2 | black PETG | duck_yaw2roll | 26 min | sliced | |
| 3 | yaw_roll_motion | 1 | black PETG | duck_yaw_roll_motion | 41 min | sliced | old one (servo_b) was upside down |
| 4 | neck_pitch | 1 | black PETG | duck_neck_pitch | 43 min | sliced | old one (servo_b) was upside down |
| 5 | leg | 1/2 | black PETG | duck_leg | 24 min | sliced | servo_b print failed → reprint |
| 6 | leg | 2/2 | black PETG | duck_leg | 24 min | sliced | |
| 7 | hip_l | 1/2 | black PETG | duck_hip_l | 37 min | sliced | same part for both hips |
| 8 | hip_l | 2/2 | black PETG | duck_hip_l | 37 min | sliced | |
| 9 | ankle_left | 1 | black PETG | duck_ankle_left | 63 min | sliced | |
| 10 | ankle_right | 1 | black PETG | duck_ankle_right | 63 min | sliced | |
| 11 | motor_support | 1 | black PETG | duck_motor_support | 75 min | sliced | |
| 12 | power_support | 1 | black PETG | duck_power_support | 2h35 | sliced | with brim (tall, small footprint) |
| 13 | banana_pcb_locker | 1 | black PETG | duck_banana_pcb_locker | 3 min | sliced | |
| 14 | bearing_roll | 1/2 | black PETG | duck_bearing_roll | 6 min | sliced | hip-roll bearing seat; designer suggests aluminium |
| 15 | bearing_roll | 2/2 | black PETG | duck_bearing_roll | 6 min | sliced | |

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

**Progress:** 0/35 done · black 0/15 · white 0/15 · TPU 0/5.
Next: inspect test piece **yaw2roll** (printing, black PETG loaded).

## Not printed (optional roller-skate variant)
`stock-white/_optioneel_rolschaats/`: combined_tire ×4 (TPU), roller_support ×2 (PETG).

## Print history
| Date | MCP model | Result | Notes |
|------|-----------|--------|-------|
| 2026-11-30 | zwart_servo_b | bad | old pipeline: wrong orientation + no support (yaw2roll ×2 floating, yaw_roll_motion + neck_pitch upside down); nothing usable — all reprint |
| 2026-12-01 | duck_yaw2roll | printing | test piece: designer orientation + tree support |
