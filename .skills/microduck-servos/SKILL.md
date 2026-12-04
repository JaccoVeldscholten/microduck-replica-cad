---
name: microduck-servos
description: >
  Program and test the Microduck's Feetech HD-1910 bus servos from Jacco's PC
  via a URT-2 USB→TTL adapter. Covers the serial port, the 1 Mbaud STS/SMS
  protocol (Jacco's feetech.py driver), the canonical joint→ID mapping, the
  one-servo-at-a-time ID-writing procedure, a gentle move-test, and the live
  tracking log servos/SERVO-IDS.md. Use when Jacco mentions programming/testing
  the duck servos, setting a servo ID, the URT-2 / Feetech bus, a joint like
  hip/knee/ankle/neck/head/mouth, or the servo-ID table.
---

# Microduck servo programming

Speak **Dutch**, keep it **short**, Jacco is **colour-blind**. This is the
bench-programming layer for the duck's actuators. Pairs with `microduck-print`
(printing the body) and `microduck-zero3w` (the robot's software).

## Hardware / bus
- **Adapter:** Feetech **URT-2** (USB→half-duplex TTL), shows up as a CH343 serial
  port. On Jacco's PC it's **`/dev/ttyACM1`** (ttyACM0 is his Fluke meter — check
  `udevadm`/`dmesg` if it moved). He's in `dialout`, no sudo needed.
- **Servos:** Feetech **HD-1910** (firmware ~3.46 on the robot ones; a bench unit
  read 10.31), STS/SMS magnetic-encoder series, **little-endian, 1 000 000 baud**.
- **Driver:** `servos/feetech.py` (vendored copy of Jacco's
  `microduck-replica/tools/servo-web/feetech.py`). No Feetech SDK needed.
  Key regs: ID = **5** (EEPROM), lock flag = **55** (0=unlock, 1=lock),
  torque = 40, accel = 41, target pos = 42, speed = 46, state block = 56..70.
  `set_id(old,new)` = unlock → write reg5 → lock → ping-verify.

## Canonical joint → ID mapping
Rechterbeen **10–14**, linkerbeen **20–24**, kop/nek **30–34**. Device **200** is a
non-leg bus device (controller/IMU). Source: `microduck-replica`
`software/image/calib/hd1910-calibration.option-a.toml`.

| ID | Joint | ID | Joint | ID | Joint |
|----|-------|----|-------|----|-------|
| 10 | right_hip_yaw | 20 | left_hip_yaw | 30 | neck_pitch |
| 11 | right_hip_roll | 21 | left_hip_roll | 31 | head_pitch |
| 12 | right_hip_pitch | 22 | left_hip_pitch | 32 | head_yaw |
| 13 | right_knee | 23 | left_knee | 33 | head_roll |
| 14 | right_ankle | 24 | left_ankle | 34 | mouth |

All factory `zero_raw=2048, direction=-1`, not yet per-unit calibrated (calibration
happens later in Studio, not here).

## The live log — ALWAYS update it
**`servos/SERVO-IDS.md`** is the source of truth for which physical servo is which.
After every ID write, fill in that servo's row: `status` (`gezet YYYY-MM-DD`, add
"getest"), `pen` (what Jacco wrote on it with marker), `firmware`, `notes`. Jacco
labels them physically with a pen in parallel — keep the table in sync. Commit + push.

## Servo → printed part
3D view of the same (click a servo ID → 'zit in' / 'horn aan'): https://claude.ai/artifact/9BBM9YVAYPBxs7gy9Z86oc
(source `docs/assembly/`, see the microduck-print skill).
`servos/SERVO-PLACEMENT.md`: per ID which part the servo body sits in and what its horn drives
(derived from the designer's MJCF `robot_walk.xml`). Use it during assembly.

## Procedure (one servo at a time)
Servos arrive factory-default on **ID 1**. Connect **exactly one** servo while
writing an ID (else you change the wrong one / cause an ID collision).
```
python3 -I servos/set-servo-id.py --scan          # read-only: list IDs + health
python3 -I servos/set-servo-id.py --to 14         # the one servo on the bus -> ID 14
python3 -I servos/set-servo-id.py --from 1 --to 14 --test   # explicit + gentle move-test
```
The tool refuses to write unless exactly one servo responds (or `--from` is given).
It prints firmware / voltage / temp / position per servo.

## Health check: is it connected / broken?
`servos/servo-check.py` gives one verdict per servo as text (no colour), one of
`[ OK ]`, `[LET OP]`, `[KAPOT]` or `[ ---- ]` (= not connected). It
pings 20× (counting misses as a sign of loose wiring), reads the error bits from the reply and reg 65
(voltage/encoder/overheat/overcurrent/overload), checks voltage and temperature against the
servo's own limits, and checks that the encoder stays steady at rest. Exit codes: 0 OK, 1 LET OP,
2 KAPOT or missing, 3 no URT-2.
```
python3 -I servos/servo-check.py                 # whatever is on the bus
python3 -I servos/servo-check.py --ids 12        # expect 12, shows [ ---- ] if absent
python3 -I servos/servo-check.py --all-joints    # expect all 15 (robot bus)
python3 -I servos/servo-check.py --move          # + ±200-step move test, torque off after
python3 -I servos/servo-check.py --watch         # live, 1 s refresh — plug/unplug and see it
```
`--move` only on the bench or an unloaded joint.

## Testing a servo
`--test` enables torque, does a gentle ±300-step sweep within the angle limits,
then drops torque so the servo is free again. For an **audible** test, a bigger/
faster sweep (speed reg46 ≈ 3000, accel reg41 ≈ 60, span ~400↔3600) makes clear
servo noise — load will tick to ±1000 while it chases a fast target, that's normal
as long as position keeps changing and temp stays low. Always set torque (reg40) back
to 0 at the end. Never move a servo that's mounted under load without checking range.

## Safety / gotchas
- Write IDs with only one servo connected. The bench servo ran at ~4.4 V off USB and
  moved fine; the real robot bus is higher voltage.
- `set_id`'s own reply may come from the old *or* new ID — the driver doesn't wait on
  it, it re-pings. Trust the final ping, not the write ACK.
- Don't hold the port with two tools at once (a servo-web `app.py` may exist; check
  `lsof /dev/ttyACM1`).
