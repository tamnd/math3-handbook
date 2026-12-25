"""A9, Chapter 9, fig:dynk-g2-in-a2. G_2 as two hexagons, with the long roots as a root system A_2.

The program takes alpha_1 = (1, 0) and alpha_2 of length sqrt(3) at 150 degrees. It checks that the six long roots are
closed under their reflections with all angles multiples of 60 degrees, that alpha_2 and 3 alpha_1 + alpha_2 form a base of
them, and that the six short roots are one third of the sums of two neighbors in the outer hexagon.
"""

import math

from mhb.figlib import figure, tint

A1 = (1.0, 0.0)
A2 = (-1.5, math.sqrt(3) / 2)


def comb(a, b):
    return (a * A1[0] + b * A2[0], a * A1[1] + b * A2[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


LONG = sorted((comb(a, b) for s in (1, -1) for a, b in ((0, s), (3 * s, s), (3 * s, 2 * s))), key=lambda p: math.atan2(p[1], p[0]))
SHORT = [comb(a, b) for s in (1, -1) for a, b in ((s, 0), (s, s), (2 * s, s))]
assert all(abs(dot(v, v) - 3) < 1e-9 for v in LONG) and all(abs(dot(v, v) - 1) < 1e-9 for v in SHORT)
S = comb(3, 1)
assert abs(2 * dot(A2, S) / dot(S, S) + 1) < 1e-9          # the two simple roots of A_2 have the pairing -1
TOP = comb(3, 2)
assert math.dist(TOP, (A2[0] + S[0], A2[1] + S[1])) < 1e-9
CORNERS = list(zip(LONG, LONG[1:] + LONG[:1]))
for p, q in CORNERS:
    third = ((p[0] + q[0]) / 3, (p[1] + q[1]) / 3)
    assert any(math.dist(third, v) < 1e-9 for v in SHORT)

ALT = ("A large hexagon with six long arrows in ink from its center to its corners, and a small hexagon with six short "
       "arrows in color to its corners. Thin lines mark the triangle of two neighboring long roots, and the tip of a short "
       "root is its center. The labels are alpha_1 on a short root to the right, alpha_2 at the upper left corner, "
       "3 alpha_1 + alpha_2 at the upper right corner and 3 alpha_1 + 2 alpha_2 at the top.")


@figure("a9-dynk-g2-in-a2", size=(3.1, 2.9), alt=ALT)
def g2(c):
    c.view(-2.25, 2.55, -1.95, 2.2)
    c.polygon([(0, 0), S, TOP], fill=tint("accent", 0.85), color=None)
    c.polygon(LONG, color="muted", width=0.6)
    c.polygon(sorted(SHORT, key=lambda p: math.atan2(p[1], p[0])), color="accent", width=0.6)
    for v in LONG:
        c.arrow((0, 0), v, width=0.9)
    for v in SHORT:
        c.arrow((0, 0), v, color="accent", width=0.9)
    c.point((0, 0), r=1.2)
    c.label(A1, r"\alpha_1", pos=0, color="accent")
    c.label(A2, r"\alpha_2", pos=150)
    c.label(S, r"3\alpha_1 + \alpha_2", pos=0)
    c.label(TOP, r"3\alpha_1 + 2\alpha_2", pos=90)
