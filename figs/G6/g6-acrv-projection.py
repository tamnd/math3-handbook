"""G6, Chapter 8, fig:acrv-projection. A projection of the twisted cubic that creates a node.

(a) The curve (s, s^2, s^3) for |s| <= 1.35 with the line through the points s = 1 and s = -1. (b) The projection
along the direction (1, 0, 1) of this line, x = s^2 - 1 and y = s^3 - s, the curve y^2 = x^3 + x^2. The program checks
the equation, that x and y are constant along the direction, and that the slopes of the two branches are 1 and -1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

BOTTOM = -2.9
AZ, EL = -140, 20
SS = np.linspace(-1.35, 1.35, 201)


def space(s):
    return (s, s * s, s ** 3)


def pi(p):
    return (p[1] - 1, p[2] - p[0])


assert all(abs(pi(space(s))[1] ** 2 - pi(space(s))[0] ** 3 - pi(space(s))[0] ** 2) < 1e-9 for s in SS)
assert pi((1, 0, 1)) == pi((0, 0, 0)) and pi(space(1)) == pi(space(-1)) == (0, 0)
assert [(3 * s * s - 1) / (2 * s) for s in (1, -1)] == [1.0, -1.0]

# In the picture (a) the dashed line meets the curve at s = 1, s = -1 and at a third value outside the arc.
CA, SA, CE, SE = (g(math.radians(w)) for w in (AZ, EL) for g in (math.cos, math.sin))
assert abs((SE - CA * CE) / (SA * CE)) > 1.35

ALT = ("(a) A space curve that rises from the lower left to the upper right, and a dashed line through two marked "
       "points of it, s = 1 and s = -1. Its projection to a grey rectangle below is an arc of a parabola. (b) A curve "
       "in the plane with a loop on the left, which crosses itself at a marked point, the image of both points.")


@figure("g6-acrv-projection", size=(FULL * 0.95, 2.3), panels=2, share=False, view=(AZ, EL), alt=ALT)
def plot(a, b):
    a.polygon3([(-1.5, -0.2, BOTTOM), (1.5, -0.2, BOTTOM), (1.5, 1.95, BOTTOM), (-1.5, 1.95, BOTTOM)], fill="muted",
               k=0.88, opacity=0.6)
    a.path([(s, s * s, BOTTOM) for s in SS], color="muted", width=1.0)
    a.path([space(s) for s in SS], color="accent", width=1.4)
    a.segment((-1.6, 1, -1.6), (1.6, 1, 1.6), color="ink", width=0.8, dash="dashed")
    a.point(space(1), "s = 1", pos="right", r=2.0, size="footnotesize", gap=6)
    a.point(space(-1), "s = -1", pos="above left", r=2.0, size="footnotesize", gap=5)
    b.path([pi(space(s)) for s in SS], color="accent", width=1.4)
    b.point((0, 0), r=2.0)
    b.label((0, 0), r"s = \pm 1", pos="right", size="footnotesize", gap=9)
    b.label(pi(space(1.3)), "y^2 = x^3 + x^2", pos="left", size="footnotesize", gap=10)
