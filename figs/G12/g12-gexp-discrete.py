"""G12, Chapter 2, fig:gexp-discrete.

The discrete subgroup of R^2 with the basis v1 = (1, 0), v2 = (0.35, 1.1), the circle through v1, and the lines through
its elements parallel to v1.

The program checks that no element except 0 is shorter than v1, and that the distance 1.1 of the lines is at least
sqrt(3)/2.
"""

import math

from mhb.figlib import WIDE, figure
from mhb.figlib.tikz import tint

V, W = (1.0, 0.0), (0.35, 1.1)
ALL = [(i * V[0] + j * W[0], j * W[1]) for i in range(-9, 10) for j in range(-9, 10)]
assert min(math.hypot(*p) for p in ALL if math.hypot(*p) > 1e-9) == 1.0
assert W[1] >= math.sqrt(3) / 2
X0, X1 = -2.35, 2.55
ALT = ("Points of a lattice on four parallel lines. A circle around the point 0 passes through the end of the arrow "
       "v1, and no other point is inside it. A second arrow v2 leads from 0 to a point of the next line.")


@figure("g12-gexp-discrete", size=(WIDE, 2.55), alt=ALT)
def picture(c):
    c.circle((0, 0), 1.0, color="muted", width=0.6, fill=tint("ink", 0.96), layer=0)
    for j in (-1, 0, 1, 2):
        c.path([(X0, j * W[1]), (X1, j * W[1])], color="light", width=0.7, layer=0)
    for p in ALL:
        if X0 < p[0] < X1 and -1.2 < p[1] < 2.3:
            c.point(p, r=1.7)
    c.arrow((0, 0), V, color="accent", width=1.3)
    c.arrow((0, 0), W, color="ink", width=1.0)
    c.label((0.55, 0), "v_1", pos="below", gap=3, color="accent")
    c.label((0.24, 0.72), "v_2", pos="left", gap=4)
    c.label((0, 0), "0", pos="below left", gap=3)
    c.arrow((X1 + 0.12, 0.0), (X1 + 0.12, W[1]), color="ink", width=0.6, both=True)
    c.label((X1 + 0.12, W[1] / 2), r"\ge \frac{\sqrt{3}}{2} \, |v_1|", pos="right", gap=4, size="footnotesize", box=(1.35, 0.6))
