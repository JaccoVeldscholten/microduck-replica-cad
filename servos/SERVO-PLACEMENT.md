# Servo → printed part placement

Which servo (firmware ID, see [SERVO-IDS.md](SERVO-IDS.md)) goes into which printed part.
Source: the designer's MuJoCo model `microduck-replica/software/training/src/mjlab_microduck/robot/microduck/robot_walk.xml`
(body → joint → `xl330` servo housing), matched by servo position on the joint axis.
Part names = STL names in `stock-white/` and `prints/PRINT-CHECKLIST.md`.

**How to read:** a servo's *body* is screwed into the "sits in" part; its *horn* (output disc)
is screwed to the "horn drives" part. Identical parts (yaw2roll, hip_l, leg) are the same
STL left and right — the servo you put in decides which side it becomes.
Tip: write the servo ID on the printed part with marker as soon as the servo is in.

**3D-bouwhandleiding** (exploded view, stappen, klik op servo-ID): https://claude.ai/artifact/9BBM9YVAYPBxs7gy9Z86oc
— bron in `docs/assembly/` (data gebouwd met `scripts/build-assembly-viewer.py` uit de MJCF van de ontwerper).

## Chain (top to bottom)
```
trunk_base (body: trunk_base + left/right_shell + power_support + banana_pcb_locker)
├─ [20] left_hip_yaw   sits in trunk_base ─horn→ left yaw2roll (+bearing_roll)
│   └─ [21] left_hip_roll  sits in left yaw2roll ─horn→ hip_l (left)
│       └─ [22] left_hip_pitch sits in left_upper_leg ─horn→ hip_l (left)
│           └─ [23] left_knee  sits in left_upper_leg ─horn→ leg (left)
│               └─ [24] left_ankle sits in leg (left) ─horn→ ankle_left (+foot_left+sole_left)
├─ [10] right_hip_yaw  sits in trunk_base ─horn→ right yaw2roll (+bearing_roll)
│   └─ [11] right_hip_roll sits in right yaw2roll ─horn→ hip_l (right)
│       └─ [12] right_hip_pitch sits in right_upper_leg ─horn→ hip_l (right)
│           └─ [13] right_knee sits in right_upper_leg ─horn→ leg (right)
│               └─ [14] right_ankle sits in leg (right) ─horn→ ankle_right (+foot_right+sole_right)
└─ [30] neck_pitch     sits in neck (2 plates) ─horn→ trunk_base
    └─ [31] head_pitch     sits in neck (2 plates) ─horn→ neck_pitch bracket
        └─ [32] head_yaw   sits in yaw_roll_motion ─horn→ neck_pitch bracket
            ├─ [33] head_roll sits in head (motor_support) ─horn→ yaw_roll_motion
            └─ [34] mouth     sits in head (motor_support) ─horn→ jaw (+jaw_soft)
```

## Per servo
| ID | Joint | Servo body sits in | Horn drives | Notes |
|----|-------|--------------------|-------------|-------|
| 10 | right_hip_yaw | trunk_base (right slot) | yaw2roll (right) + bearing_roll | vertical axis, servo in the bottom of the body |
| 11 | right_hip_roll | yaw2roll (right) | hip_l (right) | |
| 12 | right_hip_pitch | right_upper_leg | hip_l (right) | servo moves with the thigh |
| 13 | right_knee | right_upper_leg | leg (right) | 2nd servo in the same thigh |
| 14 | right_ankle | leg (right) | ankle_right (+ foot_right, sole_right) | |
| 20 | left_hip_yaw | trunk_base (left slot) | yaw2roll (left) + bearing_roll | vertical axis, servo in the bottom of the body |
| 21 | left_hip_roll | yaw2roll (left) | hip_l (left) | |
| 22 | left_hip_pitch | left_upper_leg | hip_l (left) | servo moves with the thigh |
| 23 | left_knee | left_upper_leg | leg (left) | 2nd servo in the same thigh |
| 24 | left_ankle | leg (left) | ankle_left (+ foot_left, sole_left) | |
| 30 | neck_pitch | neck (between the 2 neck plates, lower servo) | trunk_base | servo moves with the neck |
| 31 | head_pitch | neck (between the 2 neck plates, upper servo) | neck_pitch bracket | |
| 32 | head_yaw | yaw_roll_motion | neck_pitch bracket | servo moves with yaw_roll_motion |
| 33 | head_roll | head (motor_support, servo on the head-roll axis) | yaw_roll_motion | head shells + face mount around it |
| 34 | mouth | head (motor_support, servo next to the jaw) | jaw (+ jaw_soft) | not in the sim model; position from assembly drawing `组件图/10-头部总成爆炸1.png` |

## Per printed part (servos to put in)
| Printed part | Servos in it | Horns attached to it |
|--------------|--------------|----------------------|
| trunk_base | 10, 20 | 30 |
| yaw2roll (left) | 21 | 20 |
| yaw2roll (right) | 11 | 10 |
| hip_l (left) | — | 21, 22 |
| hip_l (right) | — | 11, 12 |
| left_upper_leg | 22, 23 | — |
| right_upper_leg | 12, 13 | — |
| leg (left) | 24 | 23 |
| leg (right) | 14 | 13 |
| ankle_left / ankle_right | — | 24 / 14 |
| neck (2 plates) | 30, 31 | — |
| neck_pitch | — | 31, 32 |
| yaw_roll_motion | 32 | 33 |
| motor_support (head) | 33, 34 | — |
| jaw | — | 34 |

Mirror check: left and right leg follow the same pattern with IDs 2x ↔ 1x.
