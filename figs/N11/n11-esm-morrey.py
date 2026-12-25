"""N11, Chapter 2, fig:esm-morrey. Two points, the balls of radius 2r around them, and their lens K.

x = (0, 0), y = (1, 0), r = 1. The program checks that the ball of radius r around the middle lies in the lens and that no
chord of the lens is longer than 4r.
"""

import math

from mhb.figlib import WIDE, figure

X, Y, R = (0.0, 0.0), (1.0, 0.0), 1.0
MID = (0.5, 0.0)
for k in range(360):
    p = (MID[0] + R * math.cos(math.radians(k)), R * math.sin(math.radians(k)))
    assert math.dist(p, X) <= 2 * R + 1e-12 and math.dist(p, Y) <= 2 * R + 1e-12

A = math.acos(0.25)     # the circles meet at (1/2, +-sqrt(15)/2)
LENS = [(2 * math.cos(t), 2 * math.sin(t)) for t in (-A + 2 * A * i / 100 for i in range(101))]
LENS += [(1 - 2 * math.cos(t), -2 * math.sin(t)) for t in (-A + 2 * A * i / 100 for i in range(1, 100))]
assert all(math.dist(p, X) < 2 + 1e-9 and math.dist(p, Y) < 2 + 1e-9 for p in LENS)
assert max(math.dist(p, q) for p in LENS for q in LENS) < 4 * R

ALT = ("Two circles of the same size overlap. The center x of the left one and the center y of the right one are "
       "both in the shaded lens where the discs overlap. A dashed circle around the middle of x and y has half the "
       "radius of the two circles; it lies inside the lens and does not touch its boundary.")


@figure("n11-esm-morrey", size=(WIDE * 0.88, 2.6), alt=ALT)
def draw(c):
    c.polygon(LENS, fill="accent!18", color="accent", width=1.0)
    c.circle(X, 2 * R, color="muted", width=0.7)
    c.circle(Y, 2 * R, color="muted", width=0.7)
    c.circle(MID, R, color="ink", width=0.7, dash="dashed")
    c.segment(X, Y, color="ink", width=1.0)
    c.point(X, color="ink", r=2)
    c.point(Y, color="ink", r=2)
    c.label(X, "x", pos="below", gap=4)
    c.label(Y, "y", pos="below", gap=4)
    c.label(MID, "r", pos="above", size="footnotesize", gap=3)
    c.label((0.5, 1.4), "K", pos="center", color="accent")
    c.label((-2, 0), "B_{2r}(x)", pos="left", size="footnotesize", gap=3)
    c.label((3, 0), "B_{2r}(y)", pos="right", size="footnotesize", gap=3)
