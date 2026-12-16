"""N4, Chapter 5, fig:lvar-wronskian. The parallelogram of two solution vectors and Abel's formula.

The equation y'' + (t/4) y' + y = 0 with the solutions y1, y2 from (1, 0) and (0, 1) at t = 0, by rk4 (600 steps to
t = 3). At t = 0, 1.5 and 3 the panels show the vectors (y1, y1') and (y2, y2') and their parallelogram. The program
checks that the areas y1 y2' - y1' y2 equal exp(-t^2/8) = 1, 0.755, 0.325 to 1e-9.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style
from n4kit import rk4

TIMES = [0.0, 1.5, 3.0]
N = 600


def f(t, x):
    y1, v1, y2, v2 = x
    return np.array([v1, -t / 4 * v1 - y1, v2, -t / 4 * v2 - y2])


TS, XS = rk4(f, [1.0, 0.0, 0.0, 1.0], 0.0, 3.0, N)
VEC = []
for t in TIMES:
    y1, v1, y2, v2 = XS[int(round(t / 3.0 * N))]
    area = y1 * v2 - v1 * y2
    assert abs(area - math.exp(-t * t / 8)) < 1e-9, (t, area)
    VEC.append((np.array([y1, v1]), np.array([y2, v2]), area))
assert [round(v[2], 3) for v in VEC] == [1.0, 0.755, 0.325]

ALT = ("Three panels in the plane of y and y'. Each shows two arrows from the origin and the shaded parallelogram "
       "that they span. At t = 0 the arrows are the unit vectors and the parallelogram is the unit square. At "
       "t = 1.5 the arrows have turned clockwise and the parallelogram is thinner, of area 0.755. At t = 3 they "
       "have turned further and the parallelogram is thinner still, of area 0.325.")
H_IN = 1.9
B = 1.35


@figure("n4-lvar-wronskian", size=(FULL, H_IN), panels=3, aspect="equal", alt=ALT)
def wronskian(*cs):
    for c, t, (u, v, area) in zip(cs, TIMES, VEC):
        c.view(-B, B, -B, B)
        c.axes(-1.15, 1.15, -1.15, 1.15, xlabel="y", ylabel="y'", xticks=(), yticks=(), zero="")
        o = np.zeros(2)
        c.region([tuple(map(float, p)) for p in (o, u, u + v, v)], color="accent", edge="accent",
                 width=style.CTRL)
        c.arrow((0.0, 0.0), tuple(map(float, u)), color="ink", width=style.VECTOR, label="y_1", pos="auto")
        c.arrow((0.0, 0.0), tuple(map(float, v)), color="ink", width=style.VECTOR, label="y_2", pos="auto")
        c.caption = rf"$t = {t:g}$, area ${area:.3f}$"
