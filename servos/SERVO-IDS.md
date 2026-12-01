# Microduck servo-ID mapping & programming log

Feetech **HD-1910** bus servos (STS/SMS, 1 Mbaud) on the Feetech bus, programmed
through a **URT-2** USB→TTL adapter (`/dev/ttyACM1` on Jacco's PC). Each servo ships
factory-default on **ID 1** — we reassign it to the joint ID below.

Canonical mapping source: `microduck-replica` →
`software/image/calib/hd1910-calibration.option-a.toml` and
`radxa-cubie-a7z/control/{sync_probe,bus_monitor}.py`.

Bank layout: **right leg 10–14 · left leg 20–24 · head/neck 30–34** (+ device `200`,
not a leg servo). All joints factory: `zero_raw=2048`, `direction=-1`, not yet
per-unit calibrated.

**Which servo goes in which printed part:** see [SERVO-PLACEMENT.md](SERVO-PLACEMENT.md).

## Programming log
`status`: `—` = to do · `set YYYY-MM-DD` = ID written · add "tested" after a move test.
`pen` = the number Jacco physically writes on the servo.

| ID | Joint | Bank | Status | Pen | Firmware | Notes |
|----|-------|------|--------|-----|----------|-------|
| 10 | right_hip_yaw   | R leg | set 2026-12-01, tested | 10 | 10.31 | moves ok, ~4.4 V (USB) |
| 11 | right_hip_roll  | R leg | set 2026-12-01, tested | 11 | 10.31 | moves ok |
| 12 | right_hip_pitch | R leg | set 2026-12-01, tested | 12 | 10.31 | moves ok |
| 13 | right_knee      | R leg | set 2026-12-01, tested | 13 | 10.31 | moves ok |
| 14 | right_ankle     | R leg | set 2026-12-01, tested | 14 | 10.31 | moves ok |
| 20 | left_hip_yaw    | L leg | set 2026-12-01, tested | 20 | 10.31 | moves ok |
| 21 | left_hip_roll   | L leg | set 2026-12-01, tested | 21 | 10.31 | moves ok |
| 22 | left_hip_pitch  | L leg | set 2026-12-01, tested | 22 | 10.31 | moves ok |
| 23 | left_knee       | L leg | set 2026-12-01, tested | 23 | 10.31 | moves ok |
| 24 | left_ankle      | L leg | set 2026-12-01, tested | 24 | 10.31 | moves ok |
| 30 | neck_pitch      | head/neck | set 2026-12-01, tested | 30 | 10.31 | moves ok |
| 31 | head_pitch      | head/neck | set 2026-12-01, tested | 31 | 10.31 | moves ok |
| 32 | head_yaw        | head/neck | set 2026-12-01, tested | 32 | 10.31 | moves ok |
| 33 | head_roll       | head/neck | set 2026-12-01, tested | 33 | 10.31 | moves ok |
| 34 | mouth           | head/neck | set 2026-12-01, tested | 34 | 10.31 | moves ok |

**Progress:** 15/15 set and tested (10-14, 20-24, 30-34). All firmware IDs present and unique ✅

> Note: during programming the pen labels and firmware drifted once (a box marked "12"
> held firmware 11). Firmware is now the source of truth and complete. If unsure of a
> physical servo, scan it (`servos/set-servo-id.py --scan`) and trust the firmware ID,
> not the pen.

## How to program
```
python3 -I servos/set-servo-id.py --scan           # read-only: list IDs + health
python3 -I servos/set-servo-id.py --to <ID>        # expects 1 servo on the bus (the new one, ID 1)
python3 -I servos/set-servo-id.py --from 1 --to 14 # explicit
python3 -I servos/set-servo-id.py --to 14 --test   # write, then a gentle move test
```
- Connect **one servo at a time** while writing an ID (otherwise you change the wrong
  servo or cause an ID collision).
- The tool refuses to write unless exactly one servo responds.
- Driver procedure: unlock (reg 55=0) → ID to reg 5 → lock (reg 55=1) → ping verify.

After writing, update that servo's row (`status`, `pen`, `firmware`, `notes`), then
commit + push.
