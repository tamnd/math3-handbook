"""N3, Chapter 5, fig:mcont-extreme-value.

A continuous function on a compact set of the plane has a largest and a least value. The set K is the closed region
inside the curve r = 1 + 0.25 cos 3θ, and the function is f(x, y) = x + y. Its level lines are the lines x + y = c.
The largest value is taken where the last level line touches K, and the least value where the first one does.

The method: on a closed region, a linear function takes its extreme values on the boundary. The program samples the
boundary curve finely, finds the points of largest and least x + y, and checks that no sample of the inside of K
gives a larger or smaller value.
"""

import math

from mhb.figlib import FULL, figure


def rad(t):
    return 1 + 0.25 * math.cos(3 * t)


TS = [2 * math.pi * k / 2000 for k in range(2000)]
BD = [(rad(t) * math.cos(t), rad(t) * math.sin(t)) for t in TS]
VAL = [x + y for x, y in BD]
MAX, MIN = max(VAL), min(VAL)
PMAX, PMIN = BD[VAL.index(MAX)], BD[VAL.index(MIN)]
for t in TS[::10]:
    for s in (0.2, 0.5, 0.8, 0.99):
        x, y = s * rad(t) * math.cos(t), s * rad(t) * math.sin(t)
        assert MIN - 1e-9 <= x + y <= MAX + 1e-9
ALT = ("A shaded rounded three-lobed region K. Parallel dashed lines run from upper left to lower right. One "
       "line touches K at a single point on the upper right, marked as the maximum, and another touches it on the "
       "lower left, marked as the minimum.")


@figure("n3-mcont-extreme-value", size=(FULL * 0.62, 2.5), alt=ALT)
def ev(c):
    c.view(-1.75, 1.95, -1.6, 1.75)
    c.region(BD, color="accent", edge="accent")
    c.label((-0.15, 0.05), "K", pos="center", size="footnotesize")
    for k in range(-4, 5):
        v = MIN + (MAX - MIN) * (k + 4) / 8
        col, w, dash = ("accent", 0.8, "solid") if k in (-4, 4) else ("muted", 0.4, "dashed")
        c.segment((v / 2 - 1.15, v / 2 + 1.15), (v / 2 + 1.15, v / 2 - 1.15), color=col, width=w, dash=dash)
    c.point(PMAX, color="ink", r=1.5)
    c.label(PMAX, r"\max_K f", pos="above right", size="footnotesize")
    c.point(PMIN, color="ink", r=1.5)
    c.label(PMIN, r"\min_K f", pos="below left", size="footnotesize")
