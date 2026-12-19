"""T4, Chapter 1, fig:cubc-chart. The chart z = 1 in the slice y = 0 of R^3.

A line through the origin with direction (x, 0, z), z != 0, meets the plane z = 1 at (x/z, 0, 1), the affine point
(x/z, 0). The program checks this for [1 : 0 : 2] and [-3 : 0 : 2], and finds where each line meets the unit circle.
"""

import math
from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint

DIRS = [(1, 2), (-3, 2)]
CHART = [(F(x, z), F(1)) for x, z in DIRS]
assert CHART == [(F(1, 2), 1), (F(-3, 2), 1)]
assert all(F(x, z) * z == x for x, z in DIRS)

ALT = ("Axes x to the right and z upward. The horizontal line z = 1 is the chart. Two lines through the origin, in "
       "the directions [1:0:2] and [-3:0:2], cross the chart at the points marked (1/2, 0) and (-3/2, 0). The "
       "x-axis itself, the line z = 0, is drawn in the accent colour and labelled [1:0:0]; it never meets the "
       "chart. A unit circle about the origin meets each of the three lines in two opposite points.")


@figure("t4-cubc-chart", size=(WIDE, 2.5), alt=ALT)
def plot(c):
    c.axes(-2.6, 2.6, -1.3, 1.6, xlabel="x", ylabel="z", xticks=[], yticks=[], zero="", over=0.15)
    c.segment((-2.6, 1), (2.6, 1), color="ink", width=1.0)
    c.label((2.6, 1), r"z = 1", pos="above left", size="footnotesize")
    c.circle((0, 0), 1.0, color=tint("ink", 0.45), width=0.5)
    c.segment((-2.6, 0), (2.6, 0), color="accent", width=1.1)
    c.label((-2.45, 0), r"[1 : 0 : 0]", pos="above", color="accent", size="footnotesize")
    names = [r"(\tfrac12, 0)", r"(-\tfrac32, 0)"]
    tags = [r"[1 : 0 : 2]", r"[-3 : 0 : 2]"]
    for (x, z), (u, _), nm, tg in zip(DIRS, CHART, names, tags):
        s = 1.5 / z
        c.segment((-s * x * 0.8, -s * z * 0.8), (s * x, s * z), color="ink", width=0.6)
        r = math.hypot(x, z)
        for e in (1, -1):
            c.point((e * x / r, e * z / r), color=tint("ink", 0.45), r=1.2)
        c.point((float(u), 1.0), nm, pos="above left" if x > 0 else "above right", color="ink",
                size="footnotesize")
        c.label((s * x, s * z), tg, pos="right" if x > 0 else "left", size="footnotesize")
    c.point((1, 0), color=tint("ink", 0.45), r=1.2)
    c.point((-1, 0), color=tint("ink", 0.45), r=1.2)
