"""G12, Chapter 2, fig:gexp-small.

A plane through 0 in the Lie algebra with the balls of radius rho = 1 and 2 rho. The points X, 2X, 4X, 8X for |X| = 0.17, and
the same for two other starting points.

The program checks that the first multiple by a power of 2 outside the inner ball lies in the ring.
"""

import math

from mhb.figlib import figure
from mhb.figlib.tikz import tint


def doublings(r):
    out = [r]
    while out[-1] < 1:
        out.append(2 * out[-1])
    return out


for k in range(1, 400):
    last = doublings(k / 400)
    assert 1 <= last[-1] < 2 and last[-2] < 1
ALT = ("Two circles around the point 0, the inner disc shaded. Along three rays points lie at distances that double each time, "
       "and the last point of each ray is in the ring between the circles.")


@figure("g12-gexp-small", size=(4.0, 2.75), alt=ALT)
def picture(c):
    c.circle((0, 0), 2.0, color="muted", width=0.8, dash="dashed")
    c.circle((0, 0), 1.0, color="accent", width=1.2, fill=tint("accent", 0.88))
    c.point((0, 0), "0", pos="below", r=1.7)
    for start, deg, main in ((0.17, 20, True), (0.36, 140, False), (0.21, 250, False)):
        u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
        rs = doublings(start)
        c.path([(r * u[0], r * u[1]) for r in (0, rs[-1])], color="muted", width=0.5, layer=0)
        for k, r in enumerate(rs):
            c.point((r * u[0], r * u[1]), r=1.9, color="ink" if main else "muted")
            if main and k > 0:
                c.label((r * u[0], r * u[1]), f"{2 ** k}X", pos="below right" if k < 3 else "right", gap=3, size="footnotesize")
        if main:
            c.label((rs[0] * u[0], rs[0] * u[1]), "X", pos="above", gap=4, size="footnotesize")
    c.label((-math.cos(math.radians(20)), math.sin(math.radians(20))), r"B_\rho", pos="left", gap=3, color="accent")
    c.label((2 * math.cos(math.radians(40)), 2 * math.sin(math.radians(40))), r"B_{2\rho}", pos="right", gap=4, color="muted")
