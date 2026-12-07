"""Drop large Gaussians at the scene edge (sky/background streaks); keep the centre untouched.
usage: edge_filter.py in.ply out.ply <min_radius> <max_scale>"""
import sys
import numpy as np

src, dst, rmin, smax_lim = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
with open(src, "rb") as f:
    header = b""
    while not header.endswith(b"end_header\n"):
        header += f.readline()
lines = header.decode().splitlines()
props = [l.split()[2] for l in lines if l.startswith("property float")]
n = int(next(l for l in lines if l.startswith("element vertex")).split()[2])
d = np.memmap(src, dtype="<f4", mode="r", offset=len(header), shape=(n, len(props)))
c = {p: i for i, p in enumerate(props)}

r = np.hypot(d[:, c["x"]], d[:, c["z"]])
smax = np.exp(np.max(d[:, [c["scale_0"], c["scale_1"], c["scale_2"]]], axis=1))
keep = ~((r > rmin) & (smax > smax_lim))
out = d[keep]
header = header.replace(f"element vertex {n}".encode(), f"element vertex {len(out)}".encode())
with open(dst, "wb") as f:
    f.write(header)
    out.tofile(f)
print(f"removed {n - len(out)} of {n}")
