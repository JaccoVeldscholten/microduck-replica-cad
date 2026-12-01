#!/usr/bin/env python3
"""Zet het ID van één Feetech-bus-servo (via URT-2) en test ‘m optioneel.

Veilig: schrijft alleen als er precies 1 servo op de bus reageert.
Gebruikt de meegeleverde feetech.py (Jacco's STS/SMS driver).

Voorbeelden:
  python3 -I set-servo-id.py --scan            # alleen scannen
  python3 -I set-servo-id.py --to 14           # enige servo (ID 1) -> 14
  python3 -I set-servo-id.py --from 1 --to 14  # expliciet
  python3 -I set-servo-id.py --to 14 --test    # na zetten: zachte beweeg-test
"""
import sys, os, time, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feetech

DEFAULT_PORT = "/dev/ttyACM1"
JOINTS = {10: "right_hip_yaw", 11: "right_hip_roll", 12: "right_hip_pitch",
          13: "right_knee", 14: "right_ankle", 20: "left_hip_yaw",
          21: "left_hip_roll", 22: "left_hip_pitch", 23: "left_knee",
          24: "left_ankle", 30: "neck_pitch", 31: "head_pitch", 32: "head_yaw",
          33: "head_roll", 34: "mouth"}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def scan(bus, hi=40):
    return [s for s in range(0, hi + 1) if bus.ping(s) is not None]


def test_move(bus, sid):
    lo = bus.read_u16(sid, 9)
    hi = bus.read_u16(sid, 11) or 4095
    bus.write_u8(sid, 40, 1)       # torque aan
    bus.write_u8(sid, 41, 20)      # acceleratie
    bus.write_u16(sid, 46, 800)    # snelheid
    p0 = bus.state(sid)["pos"]
    print(f"  test: startpos {p0}, limieten {lo}..{hi}")
    for tgt in (clamp(p0 + 300, lo, hi), clamp(p0 - 300, lo, hi), clamp(p0, lo, hi)):
        bus.write_u16(sid, 42, tgt)
        time.sleep(0.6)
        s = bus.state(sid)
        print(f"    doel {tgt:4d} -> pos {s['pos']:4d}  {s['current_ma']:.0f} mA  {s['temp']}°C")
    bus.write_u8(sid, 40, 0)       # torque uit
    print("  torque uit — servo vrij.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default=DEFAULT_PORT)
    ap.add_argument("--from", dest="src", type=int, default=None, help="huidig ID (anders auto-detect)")
    ap.add_argument("--to", dest="dst", type=int, default=None, help="nieuw ID")
    ap.add_argument("--scan", action="store_true", help="alleen scannen, niets schrijven")
    ap.add_argument("--test", action="store_true", help="na het zetten een beweeg-test")
    args = ap.parse_args()

    bus = feetech.FeetechBus(args.port, baud=1_000_000, timeout=0.02)
    found = scan(bus)
    print(f"Bus {args.port} @ 1 Mbaud — gevonden ID's: {found or 'GEEN'}")
    if not found:
        print("! Geen servo. Check voeding, bus-stekker en URT-2.")
        return 2
    for sid in found:
        fw = bus.read(sid, 3, 2)[1]
        st = bus.state(sid)
        print(f"  ID {sid} ({JOINTS.get(sid,'—')}): fw {fw[0]}.{fw[1]}  {st['volt']:.1f} V  {st['temp']}°C  pos {st['pos']}")

    if args.scan or args.dst is None:
        if args.dst is None and not args.scan:
            print("\n(Geef --to <ID> om een ID te schrijven.)")
        return 0

    if len(found) != 1 and args.src is None:
        print(f"\n! {len(found)} servo's op de bus. Sluit er maar 1 aan, of geef --from expliciet.")
        return 3
    src = args.src if args.src is not None else found[0]
    if src not in found:
        print(f"\n! Bron-ID {src} reageert niet (gevonden: {found}).")
        return 3
    dst = args.dst
    if src == dst:
        print(f"\nServo heeft al ID {dst} — niets te wijzigen.")
    else:
        print(f"\nID {src} -> {dst} ({JOINTS.get(dst,'—')}) ...")
        ok = bus.set_id(src, dst)
        print(f"  {'OK — ping bevestigd' if ok else 'GEEN ANTWOORD op nieuw ID!'}")
        if not ok:
            return 4
    if args.test:
        test_move(bus, dst)
    print(f"\n✔ Servo op ID {dst}. Werk servos/SERVO-IDS.md bij.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
