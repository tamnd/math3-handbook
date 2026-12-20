"""N7, Chapter 4, fig:hahn-separation. Two disjoint convex sets, one open, and a line between them.

A is the open disc of radius 0.9 about (-1, 0.3), and B is the closed triangle with the corners (0.6, -0.8),
(2.2, -0.2) and (1.2, 1.4). The functional f(x, y) = x + 0.3 y has f < 0.25 on A and f >= 0.25 on B, so the line
f = 0.25 separates them. The program checks the largest value of f on A, f(centre) + 0.9 sqrt(1.09), and the values of
f at the corners of B.
"""

import math

from mhb.figlib import figure

CENTRE, RADIUS = (-1.0, 0.3), 0.9
TRIANGLE = [(0.6, -0.8), (2.2, -0.2), (1.2, 1.4)]
F = (1.0, 0.3)
LEVEL = 0.25


def f(p):
    return F[0] * p[0] + F[1] * p[1]


SUP_A = f(CENTRE) + RADIUS * math.hypot(*F)
assert SUP_A < LEVEL and min(f(p) for p in TRIANGLE) >= LEVEL
assert abs(SUP_A - (-0.91 + 0.9 * math.sqrt(1.09))) < 1e-12


def on_line(y):
    return ((LEVEL - F[1] * y) / F[0], y)


ALT = ("A shaded disc on the left with a dashed edge, the open set A, and a shaded triangle on the right, the set B. "
       "A straight line, slightly tilted from the vertical, runs between them. The disc lies on its left side and "
       "the triangle on its right side.")


@figure("n7-hahn-separation", size=(3.2, 2.2), aspect="equal", alt=ALT)
def separation(c):
    c.view(-2.1, 2.5, -1.4, 1.6)
    c.circle(CENTRE, RADIUS, color="series1", width=0.9, dash="dashed", fill="series1!18")
    c.region(TRIANGLE, color="series2", k=0.8, edge="series2", width=0.9)
    c.segment(on_line(-1.35), on_line(1.55), color="ink", width=1.0)
    c.label(CENTRE, "A", pos="center", size="footnotesize")
    c.label((1.33, 0.13), "B", pos="center", size="footnotesize")
    c.label(on_line(1.4), "f = c", pos="right", size="footnotesize", gap=3)
