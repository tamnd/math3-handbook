"""N4, Chapter 3, fig:exu-time-change. One orbit of the predator and prey system at two speeds.

(a) x' = x(1 - y), y' = y(x - 1) from (3, 1). (b) The time-changed system x' = 1/y - 1, y' = 1 - 1/x from (3, 1),
whose field is the first one divided by xy. The program solves both by the classical Runge-Kutta method over one
period, checks that H = x - log x + y - log y keeps its value 3 - log 3 + 1 along both, that both solutions return
to (3, 1), and that (a) is faster at the upper right than near the axes while (b) is slower there. The dots mark
every 0.25 units of time.
"""

import math

import numpy as np
from n4kit import frame, rk4

from mhb.figlib import FULL, figure, style

P = 7.259
STEPS = 7259


def lv(t, x):
    return [x[0] * (1 - x[1]), x[1] * (x[0] - 1)]


def lv_slow(t, x):
    return [1 / x[1] - 1, 1 - 1 / x[0]]


def h(x, y):
    return x - math.log(x) + y - math.log(y)


RUNS = []
for fn in (lv, lv_slow):
    ts, xs = rk4(fn, [3.0, 1.0], 0.0, P, STEPS)
    assert max(abs(h(*p) - h(3.0, 1.0)) for p in xs) < 1e-9
    assert math.dist(xs[-1], (3.0, 1.0)) < 0.03
    RUNS.append(xs)
SPEED = [[math.hypot(*fn(0, p)) for p in ((2.27, 2.27), (0.32, 0.32))] for fn in (lv, lv_slow)]
assert SPEED[0][0] > 5 * SPEED[0][1] and SPEED[1][0] < SPEED[1][1]

ALT = ("Two panels with the same closed curve in the positive quadrant, around the point (1, 1), with dots along it. "
       "Left: the dots are far apart at the upper right of the curve and crowded near the axes. Right: the dots are "
       "close together at the upper right and far apart near the axes.")
H_IN = 2.6


@figure("n4-exu-time-change", size=(FULL, H_IN), panels=2, aspect="equal", alt=ALT)
def time_change(a, b):
    for c, xs, cap in ((a, RUNS[0], "the original time"), (b, RUNS[1], "the new time")):
        frame(c, -0.2, 3.4, -0.2, 3.4)
        c.path([tuple(p) for p in xs], closed=True, color="ink", width=style.VECTOR)
        for p in xs[:-1:250]:
            c.point(tuple(p), color="accent", r=1.6)
        c.point((1, 1), r=1.4)
        c.point((3, 1), color="ink", hollow=True, r=2.2)
        c.label((3.4, 0), "x", pos="above left", color="muted", size="footnotesize")
        c.label((0, 3.4), "y", pos="below right", color="muted", size="footnotesize")
        c.caption = cap
