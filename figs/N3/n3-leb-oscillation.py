"""N3, Chapter 13, fig:leb-oscillation.

(a) f(x) = 0.4x for x < 1, f(1) = 0.9 and f(x) = 0.4x + 1 for x > 1, on [0, 2]. The shaded box is J_delta x [inf, sup]
for delta = 0.3: its height 1.24 is the oscillation on J_delta, and it tends to the jump 1 as delta tends to 0.
(b) sin(1/x) on (0, 1] with the value 0 at 0, drawn as the points (1/t, sin t) for t in [1, 80].

The method: the program computes the infimum and the supremum of f on J_delta from the formula and checks the
height of the box.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.4 * x if x < 1 else (0.9 if x == 1 else 0.4 * x + 1)


D = 0.3
LO, HI = 0.4 * (1 - D), 0.4 * (1 + D) + 1
assert abs((HI - LO) - 1.24) < 1e-12 and LO < f(1) < HI
ALT = ("Two panels. Left: a line rising slowly from 0 to 0.4, an open circle at x = 1, a filled dot at height "
       "0.9, and a line from 1.4 to 1.8; a shaded box around x = 1 spans the values near 1. Right: the graph of "
       "sin(1/x), which oscillates between -1 and 1 faster and faster as x approaches 0, with a dot at the origin.")


@figure("n3-leb-oscillation", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def oscillation(a, b):
    a.axes(0, 2.1, 0, 2.0, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1])
    a.region([(1 - D, LO), (1 + D, LO), (1 + D, HI), (1 - D, HI)], color="series2", edge="series2", width=0.4)
    a.segment((0, 0), (1, 0.4), color="series1", width=1.2)
    a.segment((1, 1.4), (2, 1.8), color="series1", width=1.2)
    a.point((1, 0.4), hollow=True, r=1.5, color="series1")
    a.point((1, 1.4), hollow=True, r=1.5, color="series1")
    a.point((1, 0.9), r=1.5, color="series1")
    a.label((1 + D, HI), r"J_\delta", pos="above right", size="footnotesize", color="series2")
    b.axes(0, 1.05, -1.2, 1.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1])
    ts = [1 + 0.02 * i for i in range(int(79 / 0.02) + 1)]
    b.polyline([(1 / t, math.sin(t)) for t in ts], color="series1", width=0.6)
    b.point((0, 0), r=1.5, color="series1")
