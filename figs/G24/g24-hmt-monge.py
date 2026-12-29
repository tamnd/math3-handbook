"""G24, Chapter 6, fig:hmt-monge: Monge's theorem for the three outer centres of similitude.

Three circles with the radii 1, 0.5 and 0.25. The program computes the outer centres E_12, E_23, E_31 by the formula of
prop:hmt-two-circles and the points of contact of the outer common tangents through them. It asserts that each drawn
line touches both circles of its pair, with both centres on one side, and that the three outer centres are collinear.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, foot, orient, pt, tangent_points  # noqa: E402

from mhb.figlib import figure  # noqa: E402

C = [(pt(0.0, 0.0), 1.0), (pt(3.0, 0.4), 0.5), (pt(1.4, 2.4), 0.25)]


def outer(i, j):
    (Oi, ri), (Oj, rj) = C[i], C[j]
    return (ri * Oj - rj * Oi) / (ri - rj)


LAB = (200, 0, 15)
PAIRS = [(0, 1), (1, 2), (2, 0)]
CENTRES = [outer(i, j) for i, j in PAIRS]
assert abs(orient(*CENTRES)) < 1e-9
TANG = []
for (i, j), X in zip(PAIRS, CENTRES):
    big = i if C[i][1] > C[j][1] else j
    small = j if big == i else i
    for P in tangent_points(X, C[big]):
        Q = foot(C[small][0], X, P)
        assert np.isclose(dist(Q, C[small][0]), C[small][1])
        assert orient(X, P, C[i][0]) * orient(X, P, C[j][0]) > 0
        TANG.append((X, P))
s = sorted(CENTRES, key=lambda X: X[0])
u = (s[-1] - s[0]) / dist(s[0], s[-1])

ALT = ("Three circles of different sizes: a large one at the lower left, a middle one at the right, a small one "
       "at the top. For each pair, two thin lines touch both circles on the same side and meet at a point beyond "
       "the smaller circle. The circles are named omega_1, omega_2, omega_3. The three meeting points E_12, E_23 and E_31 lie on one dashed line that falls from the upper left to the right.")


@figure("g24-hmt-monge", size=(3.6, 3.0), alt=ALT)
def monge(cv):
    cv.segment(s[0] - 0.4 * u, s[-1] + 0.4 * u, color="accent", width=0.8, dash="dashed")
    for k, (O, r) in enumerate(C):
        cv.circle(O, r, color="ink", width=0.9)
        cv.point(O)
        cv.label(O + r * np.array([np.cos(np.radians(LAB[k])), np.sin(np.radians(LAB[k]))]), f"\\omega_{k + 1}",
                 pos=LAB[k])
    for X, P in TANG:
        cv.segment(P - 0.03 * (X - P), X, color="muted", width=0.5)
    for X, n, p in zip(CENTRES, ("E_{12}", "E_{23}", "E_{31}"), (0, 90, 45)):
        cv.point(X, n, pos=p)
