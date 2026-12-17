"""N4, Chapter 11, fig:phpl-index-curve. The index of the unit circle for f(x, y) = (x^2 - y^2, 2xy), that is z^2.

(a) At the 16 points e^{2 pi i k/16}, k = 0, ..., 15, an arrow of length 0.4 in the direction of f, numbered 1 to 16
counterclockwise from (1, 0), each number inside the circle
except on the left, where the arrows point inward. (b) The same unit vectors drawn from the origin. The point k + 9 has the same arrow as
the point k + 1, so each tip carries two numbers. The program checks, with the turning angles of alg:phpl-index, that
the index is 2.
"""

import math

import numpy as np
from n4kit import frame
from phplkit import circle_points, turning_index

from mhb.figlib import WIDE, figure, style

M = 16


def sq(p):
    return np.array([p[0] ** 2 - p[1] ** 2, 2 * p[0] * p[1]])


PTS = circle_points((0, 0), 1.0, M)
assert abs(turning_index(sq, PTS) - 2) < 1e-12
DIRS = [sq(np.array(p)) for p in PTS]

ALT = ("Two panels. Left: the unit circle with sixteen numbered points and an arrow at each; the arrows turn twice "
       "as fast as the point. Right: eight arrows from the origin, each tip labelled with two numbers, such as 1 and 9, "
       "showing that the arrows go twice around.")


@figure("n4-phpl-index-curve", size=(WIDE, 2.5), panels=2, alt=ALT)
def index_curve(a, b):
    frame(a, -1.75, 1.75, -1.75, 1.75)
    a.caption = "the field on the circle"
    a.circle((0, 0), 1.0, color="muted", width=style.CTRL)
    for k, (p, v) in enumerate(zip(PTS, DIRS)):
        q = (p[0] + 0.4 * v[0], p[1] + 0.4 * v[1])
        a.arrow(p, q, color="accent" if k == 0 else "ink", width=style.VECTOR)
        a.point(p, color="ink", r=1.2)
        ang = 2 * math.pi * k / M
        rad = 0.72 if math.cos(ang) > -0.6 else 1.25
        a.label((rad * math.cos(ang), rad * math.sin(ang)), str(k + 1), pos="center", size="scriptsize",
                math=False, halo=True)
    frame(b, -1.75, 1.75, -1.75, 1.75)
    b.caption = "the same arrows from $\\mathbf{0}$"
    b.circle((0, 0), 1.0, color="light", width=style.GRID)
    for k in range(M // 2):
        v = DIRS[k]
        b.arrow((0, 0), (float(v[0]), float(v[1])), color="accent" if k == 0 else "ink", width=style.VECTOR)
        ang = math.atan2(v[1], v[0])
        b.label((1.32 * math.cos(ang), 1.32 * math.sin(ang)), f"{k + 1}, {k + 9}", pos="center",
                size="scriptsize", math=False)
