"""Kameratrajektorie aus COLMAP images.bin in das Koordinatensystem von a.ply.
usage: sfm_trajectory.py images.bin a_from_splat.json out.json"""
import json, struct, sys
import numpy as np

src, tf_path, dst = sys.argv[1:4]
tf = json.load(open(tf_path))
s, R, t = tf["scale"], np.array(tf["R"]), np.array(tf["t"])

def qmat(w, x, y, z):
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)],
                     [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)],
                     [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])

seqs = {}
with open(src, "rb") as f:
    for _ in range(struct.unpack("<Q", f.read(8))[0]):
        _, qw, qx, qy, qz, tx, ty, tz, _ = struct.unpack("<idddddddi", f.read(64))
        name = b""
        while (c := f.read(1)) != b"\0":
            name += c
        f.seek(struct.unpack("<Q", f.read(8))[0] * 24, 1)
        Rc = qmat(qw, qx, qy, qz)
        center = -Rc.T @ np.array([tx, ty, tz])          # COLMAP: Kamerazentrum im Weltsystem
        fwd = Rc.T @ np.array([0, 0, 1.0])               # Blickrichtung (+z der Kamera)
        seq, frame = name.decode().rsplit("/", 1)
        seqs.setdefault(seq, []).append((frame, s * R @ center + t, R @ fwd))

out = []
for seq, rows in sorted(seqs.items()):
    rows.sort(key=lambda r: r[0])
    out.append({
        "name": seq,
        "kind": "drohne" if seq.startswith("DJI") else "360",
        "frames": [r[0] for r in rows],
        "positions": [[round(v, 3) for v in r[1]] for r in rows],
        "forward": [[round(v, 3) for v in r[2]] for r in rows],
    })
json.dump({"frame": "a.ply (vor der 180°-Drehung im Viewer)", "sequences": out}, open(dst, "w"), separators=(",", ":"))
for o in out:
    p = np.array(o["positions"])
    print(f'{o["name"]:28s} {len(p):4d}  min {p.min(0).round(1)}  max {p.max(0).round(1)}')
