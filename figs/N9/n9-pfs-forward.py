"""N9, Chapter 11, fig:pfs-forward. The support of the forward fundamental solution of the wave equation, n = 1, 2, 3.

The cones are drawn with the parallel projection (x, y, t) -> (x, t + B y). The program checks that the two outer lines
touch the ellipse of the top and that the listener at x = 1/2 meets the cone at t = 1/2.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

B, X = 0.24, 0.5


def ring(t, a0=0.0, a1=360.0, n=90):
    angles = [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    return [(t * math.cos(a), t + B * t * math.sin(a)) for a in angles]


TOUCH = -math.degrees(math.asin(B))
P = ring(1, TOUCH, TOUCH + 1, 1)[0]
assert all(y * P[0] - abs(x) * P[1] >= -1e-12 for x, y in ring(1))
assert abs(math.hypot(X, 0) - 0.5) < 1e-15

ALT = ("Three panels with the time going up. (a) A filled triangle with the point at the origin and the sides x = t "
       "and x = -t. (b) A filled cone with its point at the origin and a filled disc on top. (c) The same cone as an "
       "empty surface, open on top, with a few circles on it. A dashed vertical line over the point x = 1/2 stands in "
       "each panel. From the time 1/2 on it is thick in (a) and (b). In (c) it has only one dot at the time 1/2.")


@figure("n9-pfs-forward", size=(FULL * 0.95, 1.75), panels=3, alt=ALT)
def draw(one, two, three):
    for c, name in ((one, "$n = 1$"), (two, "$n = 2$"), (three, "$n = 3$")):
        c.view(-1.25, 1.35, -0.2, 1.42)
        c.caption = name
    one.path([(-1, 1), (0, 0), (1, 1)], color=None, closed=True, fill=tint("series1", 0.75))
    one.path([(-1, 1), (0, 0), (1, 1)], color="series1", width=1.2)
    side = [(-P[0], P[1]), (0, 0), P]
    front = ring(1, 180 - TOUCH, 360 + TOUCH)
    two.path([(0, 0)] + front, color=None, closed=True, fill=tint("series1", 0.7))
    two.path(ring(1), color="series1", width=1.0, closed=True, fill=tint("series1", 0.85))
    two.path(side, color="series1", width=1.2)
    three.path([(0, 0)] + front, color=None, closed=True, fill=tint("series1", 0.93))
    three.path(ring(1), color="series1", width=1.0, closed=True, fill="white")
    for t in (0.25, 0.5, 0.75):
        three.path(ring(t, 180 - TOUCH, 360 + TOUCH), color="series1", width=0.5)
    three.path(side, color="series1", width=1.2)
    for c in (one, two, three):
        c.arrow((-1.2, 0), (1.25, 0), color="ink", width=0.5)
        c.label((1.25, 0), "x", pos="below", size="footnotesize")
        c.arrow((0, 0), (0, 1.34), color="ink", width=0.5)
        c.label((0, 1.34), "t", pos="right", size="footnotesize")
        c.path([(X, 0), (X, 1.3)], color="ink", width=0.5, dash="dashed")
        c.label((X, 0), r"\frac12", pos="below", size="footnotesize")
        if c is not three:
            c.path([(X, X), (X, 1)], color="series2", width=1.8)
        c.point((X, X), color="series2", r=1.8)
