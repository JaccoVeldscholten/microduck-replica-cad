---
name: microduck-print
description: >
  3D-print Jacco's Microduck robot parts on his Snapmaker A250. Covers the CAD
  repo (fanhao375 fork), the Bambu-3MF → per-part STL extraction, the
  material/colour scheme (TPU accents + PETG black brackets + PETG white
  shells), bed-packing into ≤16h plates, and slicing/queueing via the
  snapmaker-printer MCP. Use when Jacco mentions printing the microduck / duck
  parts, the servo brackets, the shells/body, the eye/beak/soles, the bed
  plates (zwart_servo_a/b, …), or wants more duck parts sliced/queued/started.
  Pairs with the global `3d-print` skill (printer hardware + MCP) and the
  `microduck-zero3w` skill (the robot's software/overlay).
---

# Microduck 3D printing

Speak **Dutch** with Jacco, keep it **short**, he's **colour-blind** (don't lean
on colour in images). The printer hardware + MCP + wifi quirks live in the
global **`3d-print`** skill — read that too. This skill is the duck-specific layer.

## Where everything is
- **3D assembly guide (artifact):** https://claude.ai/artifact/9BBM9YVAYPBxs7gy9Z86oc — exploded view, 12 build
  steps, servo-ID tags. Source `docs/assembly/` (index.html + model.json + meshes.b64.txt; artifacts serve no
  binaries → base64 text). Rebuild data: `python3 -I scripts/build-assembly-viewer.py <robot_walk.xml> <assets> docs/assembly`
  (MJCF + STLs from upstream `fanhao375/microduck-replica` …/robot/microduck/). Republish: copy the 3 files to the
  scratchpad (publish can't read outside cwd/scratchpad) and publish with that URL. Steps/labels live in index.html (STEPS, PART).
- **Print checklist (keep it updated!):** `prints/PRINT-CHECKLIST.md` — every part, qty, colour,
  MCP model, status, history. Update it on every slice/queue/start/done/fail and commit+push.
- **CAD repo (public fork):** `github.com/JaccoVeldscholten/microduck-replica-cad`
  (upstream `fanhao375/microduck-replica-cad`). Local: `~/microduck-replica-cad/`.
  Public ⇒ `raw.githubusercontent.com/.../master/<path>` URLs are fetchable by the MCP.
- **Source CAD:** Bambu-Studio **3MF** files under `打印/` (print) and `组件图/`
  (component drawings); assembly manual `安装说明书/`; `BOM/`.
- **Generated part library:** `stock-white/<MATERIAL>/<COLOUR>/<part>.stl` — centred
  on origin, minZ→0, **always the designer's plate orientation from the 3MF build transform**.
  ⚠️ Never re-orient ("flattest", raw CAD pose): on 2026-12-01 we found 20 of 41 parts lying on an
  edge / upside down that way → floating parts. Skate parts (combined_tire ×4 TPU, roller_support ×2)
  go to `stock-white/_optioneel_rolschaats/` — Jacco doesn't want them for now.
- **Packed beds:** `beds/<name>.stl` (combined multi-part plates, origin-centred).
- **Scripts:** `scripts/extract-stock-white.py`, `scripts/pack-bed.py`.

## Material / colour scheme (Jacco's final call)
- **TPU = accents only:** beak (soft mouth parts), eye, soles (+ skate tires, optional).
  Designer's BOM: only jaw_soft / soft_mouth_top / tires are TPU; eye + soles TPU is Jacco's call.
  **Eye = TPU ORANGE** (decided 2026-12-01). Soles yellow TPU, soft beak parts red TPU.
- **PETG = the whole rest of the duck.**
  - **PETG White** = outer shells / body / head / neck / face / jaw / feet / thighs.
    White PETG (2 rolls) was **ordered** — wait for it before printing white beds.
  - **PETG Black** = servo / mechanical brackets. **Black PETG is loaded on nozzle 1
    right now** — don't waste it on non-black parts (the eye is yellow, etc.).
- Nozzle 1 = T0 = PETG 235/65. Nozzle 2 = T1 = PLA. All duck PETG prints on **extruder 1**.

## Current library (regenerate with extract script)
- **PETG/Black (21):** ankle_left, ankle_right1, banana_pcb_locker_PCB, bearing_roll(×2),
  combined_tire(×4), hip_l(×2), leg(×2), motor_support, neck_pitch, power_support,
  roller_support(×2), yaw2roll(×2), yaw_roll_motion.
- **PETG/White (15):** bottom_head_shell, face_part, foot_left, foot_right, jaw,
  left_shell, right_shell, left_upper_leg, right_upper_leg, upper_leg(+rigidity_plate×2),
  neck(+neck_2), top_head_shell, trunk_base.
- **TPU/Orange (1):** noenoeil (eye, ×1).
- **TPU/Yellow (2):** sole_left, sole_right.
- **TPU/Red (2):** jaw_soft, soft_mouth_top.

⚠️ **Quantities in the 3MF ≠ assembly needs.** Some parts are placed once in the
3MF but needed ×2 (mirror L/R). **Cross-check against the assembly manual
`安装说明书/` before printing a full set.** Eye is ×1 (central camera ring).

## Pipeline (how to make + print a bed)
1. **(Re)extract parts** from the unzipped 3MF (only if the library is missing/stale):
   `python3 -I scripts/extract-stock-white.py <unzipped-3mf-dir> ~/microduck-replica-cad/stock-white`
   — ⚠️ it **`rm -rf`s the output dir first**, so restore `stock-white/README.md`
   and `stock-white/_plate-previews/` afterwards (they're tracked in git — `git checkout` them).
   Material/colour logic is in the script's `material()`/`color()` functions.
2. **Pack a bed** (shelf bin-packer, BED 230×250, 6mm gap, 8mm margin):
   `python3 -I scripts/pack-bed.py beds/<name> stock-white/PETG/Black/a.stl stock-white/PETG/Black/b.stl ...`
   — pass each STL as a **separate arg** (not one quoted string). It auto-splits onto
   `<name>_1.stl`, `<name>_2.stl`… if parts overflow one bed. Footprint is printed.
3. **Commit + push** the bed STL (so the MCP can fetch it by raw URL).
4. **Upload to MCP:** `stl_van_url("<name>", "https://raw.githubusercontent.com/JaccoVeldscholten/microduck-replica-cad/master/beds/<name>.stl")`
   — check the render (all parts flat, no overlap, past op bed).
5. **Slice:** `slice_model("<name>", extruder=1, wanden=4, infill=20, laaghoogte=0.2, snel=true)`.
   **Support only where needed** (2026-12-01 yaw2roll test: support was unnecessary). Measure real
   overhang regions (down-facing >60° from vertical, connected area > ~50 mm²); none → `support=false`
   (yaw2roll, banana_pcb_locker, bearing_roll). Otherwise `support=true` (default `support_type='boom'` = tree, `support_hoek=60`) — the designer's
   3MF has tree supports ON, threshold 30°; the designer orientations have real overhangs.
   4 walls, 20% infill, 0.2mm (0.24 if >5 MB), brim only if a part lifts. Verify `nozzle_klopt=true`, `binnen_bed=true`, `duur_min`.
6. **Wifi size rule (critical — weak −76 dBm wifi):** if `te_groot_voor_wifi=true`
   (gcode > ~6 MB), it **won't upload**. Fix: re-slice `laaghoogte=0.28` (≈ −30%),
   or **split the bed** (step 2) into smaller plates. Confirm `bestand_kb < ~6000`.
7. **≤16h target per job** — Jacco wants each plate under ~16h; split big ones.
8. **Queue** (`wachtrij_toevoegen`) or **start** (`print_starten`). Only set
   `bed_is_leeg=true` **after Jacco confirms the bed is empty** in chat. Next queued
   job starts via the HA "Bed leeg → start volgende" push or `wachtrij_volgende_starten`.

## White = visible parts
**White on nozzle 2 is HS-PLA "Frost White"** (spool label: 200–240 °C, bed 25–60 °C), NOT PETG. Black PETG stays on nozzle 1. Use `slice_model(..., extruder=2, materiaal="PLA", z_offset=-0.05, mooi=true)`. Printing it with PETG temps (235 °C) gave bad quality + loose thin plates (2026-12-03/04). Check the spool label before assuming the material.
Slice white PETG with `slice_model(..., mooi=true)` (slow outer wall, top ironing, monotonic). Per-part layer
height + wifi/USB route: table "White PETG plan" in `prints/PRINT-CHECKLIST.md`. Head shells exceed wifi → USB stick.

## Support rule (Jacco)
No support in round holes/short bridges. When support is needed: `support_type="normaal"`, **never tree**. Doubtful
parts: let Jacco judge on the review page (3D, overhangs numbered) — decisions table in PRINT-CHECKLIST.md.
Some designer orientations are tilted (power_support, foot_left, jaw: ~0 mm² on the bed) → reorient, see `prints/oriented/`.

## Print gotchas
- **"offline" mid-print is almost always only the wifi** (printer on UniFi `Veldspin` 2.4 GHz via the Dream
  Router, ~-77 dBm, NOT on the Deco). The print keeps going. Don't requeue or tell Jacco it stopped: check UniFi
  (`search_clients 74:76:5b:b2:4d:8a`, uptime resets on reconnect) and retry. `printer_status` now retries ~15 s and
  returns `wifi-weg` + `laatst_bekend` instead of bare offline.
- **Hung start (2026-12-01):** `status=RUNNING` but `printStatus=Idle`, `fileName=null`, head at Z 0.2 for
  a long time = the job never really started. Real start shows `printStatus=Printing` + fileName. Fix: Jacco
  reboots the printer, wait until it answers again, then restart the job (bed is empty).
- Wifi **drops mid-call** ("No route to host" / timeout / Cloudflare 502). Don't give
  up — a 502 often means the NAS container is **busy uploading** (good sign). Wait
  ~70s, then `printer_status()` to see if it went RUNNING. Retry starts.
- The slicer doesn't know filament **colour** — Jacco loads the colour by hand.
- STL must be **centred on origin** (the pack/extract scripts already do this).
- `snel=true` → faster walls; first layer stays slow. COMPACT gcode is always on.

## Status (as of 2026-12-01, after the fix)
- Old beds `zwart_servo_a/b` were WRONG (raw/upside-down orientation, no support) — deleted.
  `zwart_servo_b` had been printed: nothing usable.
- Jacco prints **one part per job** now (more control); `beds/zwart_1..4` exist but aren't used.
- **Black PETG, 15 parts, 4 beds, all sliced + wifi-safe (tree support):**
  - `zwart_1` power_support, motor_support, banana_pcb_locker — 0.24, ~3.4h, 4.6 MB
  - `zwart_2` ankle_left/right, bearing_roll ×2 — 0.24, ~2.0h, 4.6 MB
  - `zwart_3` hip_l ×2, leg, neck_pitch — 0.2, ~2.5h, 5.0 MB
  - `zwart_4` yaw_roll_motion, yaw2roll ×2, leg_2 — 0.2, ~2.0h, 3.6 MB
  - `proef_yaw2roll` test piece — 26 min, 0.76 MB
- **TODO:** white PETG beds (15 parts; head shells stand ~116 mm upright → brim), TPU beds.
- bearing_roll = hip-roll bearing seat → part of the walking duck (not skate).
