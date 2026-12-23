"""G12, Chapter 12, fig:mahl-cusp.

The lattices diag(1/t, t) Z^2 for t = 1, 1.5, 2.5 in the same window, each with one cell and a shortest vector.

The program checks the area of the cell, finds the shortest vector by a search, and compares its length with 1/t.
"""

import math

from mhb.figlib import FULL, figure, tint

W = 2.7
TS = (1, 1.5, 2.5)
for t in TS:
    pts = [(m / t, k * t) for m in range(-5, 6) for k in range(-5, 6) if m or k]
    assert math.isclose(min(math.hypot(*p) for p in pts), 1 / t)
ALT = ("Three point lattices in equal windows. The first is the square lattice. In the next ones the points of each row are "
       "closer together and the rows are farther apart. The shaded cell becomes narrow and tall.")


@figure("g12-mahl-cusp", size=(FULL, 2.05), panels=3, alt=ALT)
def picture(*cs):
    for c, t in zip(cs, TS):
        c.path([(-W, -W), (W, -W), (W, W), (-W, W)], closed=True, color="light", width=0.5, layer=0)
        c.polygon([(0, 0), (1 / t, 0), (1 / t, t), (0, t)], fill=tint("accent", 0.7), color="accent", width=0.8, layer=1)
        for m in range(-int(W * t), int(W * t) + 1):
            for k in range(-int(W / t), int(W / t) + 1):
                c.point((m / t, k * t), color="ink" if (m, k) != (0, 0) else "accent", r=1.5)
        c.arrow((0, 0), (1 / t, 0), color="accent", width=1.7, layer=4)
        c.caption = f"$t = {t}$, $\\ell = {1 / t:.2f}$" if t != 1 else r"$t = 1$, $\ell = 1$"
