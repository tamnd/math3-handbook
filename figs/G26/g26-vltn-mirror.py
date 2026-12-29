"""G26, Chapter 12, fig:vltn-mirror. The mirror cut of a triangle, as in lem:vltn-mirror-cut.

The triangle has the corners x0 = (4, 0), x1 = (0, 3), x2 = (0, 0); F_i is the side opposite to x_i, and
G_12 = F_1 n F_2 = x0. The centre of the inscribed circle is z = (1, 1) with radius 1, and the feet are p0 = (0, 1),
p1 = (1, 0), p2 = (8/5, 9/5). The program computes z from the side lengths, checks the feet, and checks that the
reflection sigma_12 in the line through z and x0 fixes z and x0 and maps p1 to p2, so that P_12 and P_21 have the
same area.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X = [np.array([4.0, 0.0]), np.array([0.0, 3.0]), np.array([0.0, 0.0])]
SIDE = [np.linalg.norm(X[(i + 1) % 3] - X[(i + 2) % 3]) for i in range(3)]
Z = sum(SIDE[i] * X[i] for i in range(3)) / sum(SIDE)
assert np.allclose(Z, [1.0, 1.0])


def foot(p, a, b):
    d = (b - a) / np.linalg.norm(b - a)
    return a + np.dot(p - a, d) * d


PF = [foot(Z, X[(i + 1) % 3], X[(i + 2) % 3]) for i in range(3)]
assert np.allclose(PF[0], [0, 1]) and np.allclose(PF[1], [1, 0]) and np.allclose(PF[2], [1.6, 1.8])
assert all(math.isclose(np.linalg.norm(p - Z), 1.0) for p in PF)


def reflect(p, a, b):
    f = foot(p, a, b)
    return 2 * f - p


assert np.allclose(reflect(PF[1], Z, X[0]), PF[2])


def area(pts):
    s = 0.0
    for i in range(len(pts)):
        s += pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
    return abs(s) / 2


# the piece P_ij is conv{z, p_i, G_ij}, where G_ij is the corner x_k with k not i, j
PIECES = {}
for i in range(3):
    for j in range(3):
        if i != j:
            k = 3 - i - j
            PIECES[(i, j)] = [Z, PF[i], X[k]]
assert math.isclose(area(PIECES[(1, 2)]), area(PIECES[(2, 1)]))
assert math.isclose(sum(area(p) for p in PIECES.values()), area(X))

ALT = ("A right triangle with the centre z of its inscribed circle. Segments from z to the three corners and to "
       "the three feet p0, p1, p2 on the sides cut it into six small triangles. A dashed line through z and the "
       "corner at the right is the mirror line; the two pieces P12 and P21 on its two sides are tinted.")


@figure("g26-vltn-mirror", size=(FULL * 0.85, 2.4), alt=ALT)
def mirrorfig(a):
    a.view(-0.6, 4.8, -0.55, 3.4)
    a.region(PIECES[(1, 2)], color="accent", k=0.7)
    a.region(PIECES[(2, 1)], color="accent", k=0.85)
    a.polygon(X, color="ink", width=1.0)
    for i in range(3):
        a.segment(Z, X[i], color="ink", width=0.6)
        a.segment(Z, PF[i], color="ink", width=0.6)
    a.segment(Z - 0.55 * (X[0] - Z), X[0] + 0.12 * (X[0] - Z), color="muted", width=0.5, dash="dashed")
    a.point(Z)
    a.label((1.02, 1.22), "z", pos="center")  # between the lines to (0, 3) and to p_2
    a.point(PF[0], "p_0", pos="left")
    a.point(PF[1], "p_1", pos="below")
    a.point(PF[2], "p_2", pos="above right")
    a.point(X[0], "G_{12}", pos="below right")
    a.label((2.0, 0.33), "P_{12}", pos="center", size="footnotesize")
    a.label((2.2, 0.93), "P_{21}", pos="center", size="footnotesize")
