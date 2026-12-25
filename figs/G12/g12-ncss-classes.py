"""G12, Chapter 11, fig:ncss-classes.

The conjugacy classes of SL(2, R) in the plane of (tr g)/2 and (g12 - g21)/2.

The program checks with random matrices that no point lies in the open unit disk, that conjugation keeps the vertical
line, and that for |tr g| < 2 it keeps the sign of the second coordinate.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def point(g):
    return (g[0, 0] + g[1, 1]) / 2, (g[0, 1] - g[1, 0]) / 2


rng = np.random.default_rng(6)
seen = 0
for _ in range(400):
    g, h = rng.normal(size=(2, 2, 2))
    if np.linalg.det(g) < 0:
        g = g[::-1]
    if np.linalg.det(h) < 0:
        h = h[::-1]
    g /= math.sqrt(np.linalg.det(g))
    x, y = point(g)
    assert x * x + y * y >= 1 - 1e-9
    u, v = point(h @ g @ np.linalg.inv(h))
    assert math.isclose(u, x, abs_tol=1e-6)
    if abs(x) < 1:
        seen += 1
        assert y * v > 0
assert seen > 50
X, Y = 2.6, 1.95
ALT = ("A plane with a white disk in the middle and vertical lines. The lines in the middle stop at the disk, above and "
       "below it. Two thick dashed lines touch the disk at the dots 1 and minus 1. The other lines pass beside the disk.")


@figure("g12-ncss-classes", size=(0.72 * FULL, 2.9), alt=ALT)
def picture(c):
    c.polygon([(-X, -Y), (X, -Y), (X, Y), (-X, Y)], fill=tint("accent", 0.93), color=None, layer=0)
    c.polygon([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 181)[:-1]], fill="white", color="muted",
              width=0.8, layer=0.5)
    for x in (-0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75):
        h = math.sqrt(1 - x * x)
        for s in (1, -1):
            c.path([(x, s * h), (x, s * Y)], color="ink", width=0.8)
            c.point((x, s * h), color="ink", r=1.2)
    for x in (1.5, 1.75, 2.0, 2.25, 2.5):
        for s in (1, -1):
            c.path([(s * x, -Y), (s * x, Y)], color="accent", width=0.9)
    for s, name in ((1, "1"), (-1, "-1")):
        c.path([(s, -Y), (s, Y)], color="ink", width=1.3, dash="dashed")
        c.point((s, 0), color="ink", r=2.4)
        c.label((s, 0), name, pos="right" if s > 0 else "left", gap=4)
    c.arrow((-X, -Y - 0.2), (X, -Y - 0.2), color="ink", width=0.6)
    c.label((0, -Y - 0.2), r"\tfrac12\operatorname{tr} g", pos="below", gap=4, box=(1.0, 0.55))
