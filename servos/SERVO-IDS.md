# Microduck servo-ID mapping & programmeer-log

Feetech **HD-1910** bus-servo's (STS/SMS, 1 Mbaud) op de Feetech-bus, geprogrammeerd
via een **URT-2** USB→TTL adapter (`/dev/ttyACM1` op Jacco's PC). Af-fabriek komt elk
servo binnen op **ID 1** — we zetten ‘m om naar het joint-ID hieronder.

Bron van de canonieke mapping: `microduck-replica` → `software/image/calib/hd1910-calibration.option-a.toml`
en `radxa-cubie-a7z/control/{sync_probe,bus_monitor}.py`.

Bank-indeling: **rechterbeen 10–14 · linkerbeen 20–24 · kop/nek 30–34** (+ device `200` = geen poot-servo).
Alle joints af-fabriek: `zero_raw=2048`, `direction=-1`, nog **niet** per stuk gekalibreerd.

## Programmeer-log
`status`: `—` = nog te doen · `gezet YYYY-MM-DD` = ID geschreven · voeg "getest" toe na een beweeg-test.
`pen` = wat Jacco er fysiek op schrijft (vul in als bekend).

| ID | Joint | Bank | Status | Pen-label | Firmware | Notes |
|----|-------|------|--------|-----------|----------|-------|
| 10 | right_hip_yaw   | R-been | gezet 2026-12-01, getest | 10 | 10.31 | beweegt ok, ~4,4 V (USB) |
| 11 | right_hip_roll  | R-been | — | | | |
| 12 | right_hip_pitch | R-been | — | | | |
| 13 | right_knee      | R-been | — | | | |
| 14 | right_ankle     | R-been | — | | | |
| 20 | left_hip_yaw    | L-been | — | | | |
| 21 | left_hip_roll   | L-been | — | | | |
| 22 | left_hip_pitch  | L-been | — | | | |
| 23 | left_knee       | L-been | — | | | |
| 24 | left_ankle      | L-been | — | | | |
| 30 | neck_pitch      | kop/nek | — | | | |
| 31 | head_pitch      | kop/nek | — | | | |
| 32 | head_yaw        | kop/nek | — | | | |
| 33 | head_roll       | kop/nek | — | | | |
| 34 | mouth           | kop/nek | — | | | |

**Voortgang:** 1/15 gezet (ID 10). Volgende in oplopende volgorde: **ID 11** (right_hip_roll).

## Hoe programmeren
```
python3 -I servos/set-servo-id.py --to <ID>        # verwacht 1 servo op de bus (de nieuwe, ID 1)
python3 -I servos/set-servo-id.py --from 1 --to 14 # expliciet
python3 -I servos/set-servo-id.py --scan           # alleen scannen, niks schrijven
python3 -I servos/set-servo-id.py --to 14 --test   # na het zetten een zachte beweeg-test
```
- **Eén servo tegelijk** aansluiten tijdens het ID-zetten (anders wissel je het verkeerde servo of krijg je ID-botsing).
- Het script weigert te schrijven als er ≠1 servo reageert.
- Procedure in de driver: unlock (reg 55=0) → ID naar reg 5 → lock (reg 55=1) → ping-verificatie.

Na het zetten: werk de regel in de tabel bij (`status`, `pen`, `firmware`, `notes`).
