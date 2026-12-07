"""splat-transform 3.13 schreibt nach -d/--decimate 'opacity_linear' (0..1).
splat-transform 3.9 erwartet das Standardfeld 'opacity' (Logit). Wandelt um.
usage: opacity_to_logit.py in.ply out.ply"""
import sys
import numpy as np

src, dst = sys.argv[1], sys.argv[2]
with open(src, "rb") as f:
    header = b""
    while not header.endswith(b"end_header\n"):
        header += f.readline()
    lines = header.decode().splitlines()
    props = [l.split()[2] for l in lines if l.startswith("property")]
    n = int(next(l for l in lines if l.startswith("element vertex")).split()[2])
    d = np.fromfile(f, dtype="<f4").reshape(n, len(props))
i = props.index("opacity_linear")
o = np.clip(d[:, i], 1e-6, 1 - 1e-6)
d[:, i] = np.log(o / (1 - o))
with open(dst, "wb") as f:
    f.write(header.replace(b"property float opacity_linear", b"property float opacity"))
    d.astype("<f4").tofile(f)
print(f"{n} Gaussians -> {dst}")
