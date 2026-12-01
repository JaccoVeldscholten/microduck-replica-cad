"""Build data for docs/assembly (3D bouwhandleiding) from the designer's MJCF.
usage: python3 -I build-assembly-viewer.py <robot_walk.xml> <assets_dir> <out_dir>
Writes <out_dir>/model.json (parts, bodies, servos, joints) and <out_dir>/meshes.b64.txt (base64; artifacts serve no binaries)
(per mesh: int16 xyz quantized + uint16/uint32 indices, mm units, vertex-clustered)."""
import sys, os, json, math, struct
import xml.etree.ElementTree as ET
import numpy as np

XML, ASSETS, OUT = sys.argv[1:4]
GRID = 0.12  # mm vertex-clustering grid

JOINT_ID = {"right_hip_yaw": 10, "right_hip_roll": 11, "right_hip_pitch": 12, "right_knee": 13, "right_ankle": 14,
            "left_hip_yaw": 20, "left_hip_roll": 21, "left_hip_pitch": 22, "left_knee": 23, "left_ankle": 24,
            "neck_pitch": 30, "head_pitch": 31, "head_yaw": 32, "head_roll": 33, "mouth": 34}

def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2, w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2])
def qmat(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
                     [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)],
                     [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])
def vec(s, d): return np.array([float(v) for v in (s or d).split()])

root = ET.parse(XML).getroot()
bodies, geoms, joints = [], [], []

def walk(b, P, R, parent):
    p = vec(b.get("pos"), "0 0 0"); q = vec(b.get("quat"), "1 0 0 0")
    P2 = P + R @ p; R2 = R @ qmat(q)
    name = b.get("name")
    bodies.append({"name": name, "parent": parent, "origin": (P2*1000).round(3).tolist()})
    for j in b.findall("joint"):
        jp = vec(j.get("pos"), "0 0 0"); ax = vec(j.get("axis"), "0 0 1")
        joints.append({"name": j.get("name"), "body": name, "parent": parent,
                       "pos": ((P2 + R2 @ jp)*1000).round(3).tolist(), "axis": (R2 @ ax).round(5).tolist()})
    for g in b.findall("geom"):
        if g.get("class") != "visual" or not g.get("mesh"): continue
        gp = vec(g.get("pos"), "0 0 0"); gq = vec(g.get("quat"), "1 0 0 0")
        geoms.append({"mesh": g.get("mesh"), "body": name, "P": P2 + R2 @ gp, "R": R2 @ qmat(gq)})
    for c in b.findall("body"): walk(c, P2, R2, name)

for b in root.find("worldbody").findall("body"): walk(b, np.zeros(3), np.eye(3), None)

def read_stl(path):
    d = open(path, "rb").read(); n = struct.unpack("<I", d[80:84])[0]
    a = np.frombuffer(d[84:84+n*50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    return a["v"].reshape(-1, 3).astype(np.float64) * 1000.0  # m -> mm

def simplify(V):
    """vertex clustering: snap to GRID, merge, drop degenerate/duplicate triangles"""
    key = np.round(V / GRID).astype(np.int64)
    uniq, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    # cluster representative = mean of members
    sums = np.zeros((len(uniq), 3)); np.add.at(sums, inv, V); cnt = np.bincount(inv, minlength=len(uniq))[:, None]
    verts = sums / cnt
    tri = inv.reshape(-1, 3)
    ok = (tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])
    tri = tri[ok]
    tri = np.unique(np.sort(tri, axis=1), axis=0, return_index=True)[1]
    tri = inv.reshape(-1, 3)[ok][np.sort(tri)]
    used = np.unique(tri); remap = -np.ones(len(verts), dtype=np.int64); remap[used] = np.arange(len(used))
    return verts[used], remap[tri]

meshes, blob = {}, bytearray()
for g in geoms:
    m = g["mesh"]
    if m in meshes: continue
    V = read_stl(os.path.join(ASSETS, m + ".stl"))
    v, t = simplify(V)
    lo, hi = v.min(0), v.max(0); sc = np.maximum(hi - lo, 1e-6) / 65534.0
    qv = np.round((v - lo) / sc - 32767).astype("<i2")
    idx = t.astype("<u2" if len(v) < 65536 else "<u4")
    off = len(blob); blob += qv.tobytes(); blob += b"\0" * (-len(blob) % 4)
    ioff = len(blob); blob += idx.tobytes(); blob += b"\0" * (-len(blob) % 4)
    meshes[m] = {"voff": off, "vcount": len(v), "ioff": ioff, "icount": int(t.size), "i32": len(v) >= 65536,
                 "lo": lo.round(4).tolist(), "sc": sc.tolist(), "tris_src": len(V)//3, "tris": len(t)}
    print(f"{m:40} {len(V)//3:6} -> {len(t):6} tris", file=sys.stderr)

# world bbox centre of every geom (for explode + labels)
parts = []
for i, g in enumerate(geoms):
    V = read_stl(os.path.join(ASSETS, g["mesh"] + ".stl")) if False else None
    mm = meshes[g["mesh"]]
    lo = np.array(mm["lo"]); hi = lo + np.array(mm["sc"]) * 65534
    corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    W = (g["R"] @ corners.T).T + g["P"]*1000
    parts.append({"i": i, "mesh": g["mesh"], "body": g["body"], "pos": (g["P"]*1000).round(4).tolist(),
                  "rot": g["R"].round(6).tolist(), "center": ((W.min(0)+W.max(0))/2).round(3).tolist(),
                  "size": (W.max(0)-W.min(0)).round(2).tolist()})

# servo -> joint assignment: housing centre on the joint axis, in the joint's parent or child body
servo_parts = [p for p in parts if p["mesh"] == "xl330"]
def axis_dist(c, j):
    v = np.array(c) - np.array(j["pos"]); a = np.array(j["axis"])
    return float(np.linalg.norm(np.cross(v, a))), float(np.linalg.norm(v))
cand = {}
for j in joints:
    cand[j["name"]] = [s["i"] for s in servo_parts if s["body"] in (j["body"], j["parent"])
                       and axis_dist(s["pos"], j)[0] < 4 and axis_dist(s["pos"], j)[1] < 30]
assign = {}
changed = True
while changed:
    changed = False
    for jn, cs in cand.items():
        if jn in assign: continue
        cs = [c for c in cs if c not in assign.values()]
        if len(cs) == 1: assign[jn] = cs[0]; changed = True
    # a housing that is the only option left for nobody else: fall back to the nearest one
    if not changed:
        for jn, cs in cand.items():
            if jn in assign: continue
            cs = [c for c in cs if c not in assign.values()]
            if cs:
                j = next(x for x in joints if x["name"] == jn)
                assign[jn] = min(cs, key=lambda c: axis_dist(parts[c]["pos"], j)[1]); changed = True; break
left = [s["i"] for s in servo_parts if s["i"] not in assign.values()]
assert len(left) == 1, left
assign["mouth"] = left[0]
servos = []
for jn, pi in sorted(assign.items(), key=lambda kv: JOINT_ID[kv[0]]):
    j = next((x for x in joints if x["name"] == jn), None)
    parts[pi]["servo"] = JOINT_ID[jn]
    servos.append({"id": JOINT_ID[jn], "joint": jn, "part": pi, "housing_body": parts[pi]["body"],
                   "moves_body": j["body"] if j else None, "parent_body": j["parent"] if j else None})
    print(f"servo {JOINT_ID[jn]:2} {jn:16} housing in {parts[pi]['body']}", file=sys.stderr)

os.makedirs(OUT, exist_ok=True)
import base64; open(os.path.join(OUT, "meshes.b64.txt"), "w").write(base64.b64encode(bytes(blob)).decode())
json.dump({"meshes": meshes, "parts": parts, "bodies": bodies, "joints": joints, "servos": servos},
          open(os.path.join(OUT, "model.json"), "w"), separators=(",", ":"))
print(f"meshes {len(blob)/1e6:.2f} MB, parts {len(parts)}, servos {len(servos)}", file=sys.stderr)
