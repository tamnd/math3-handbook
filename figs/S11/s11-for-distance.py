"""S11, Chapter 11, fig:for-distance. A car at v = 60 km/h on a number line of kilometres. The dot for t hours is
placed at d = 60 t, for t = 0 to 4; the program checks that each hour adds 60 km."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

V, U = 60, 0.045


def tikz() -> str:
    out = numberline(0, 240, 0, unit_cm=U, step=20, label_every=60)
    ds = [V * t for t in range(5)]
    assert all(b - a == V for a, b in zip(ds, ds[1:]))
    for t, d in enumerate(ds):
        x = nl_x(d, 0, U)
        out += dot(x, 0, True)
        out += text(x, 0.45, f"$t = {t}$", size="\\small")
    out += text(nl_x(240, 0, U) + 0.6, -0.33, "$d$ (km)", size="\\small", anchor="west")
    for a in ds[:-1]:
        out += f"\\draw[accent, line width={VECTOR}pt, -{{Stealth[length=4pt]}}] ({nl_x(a, 0, U) + 0.1:.2f},0.8) to[bend left=35] ({nl_x(a + V, 0, U) - 0.1:.2f},0.8);\n"
        out += text(nl_x(a + V / 2, 0, U), 1.55, "$+60$", size="\\small", color="accent")
    return out
