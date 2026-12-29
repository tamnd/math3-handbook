"""G24, Chapter 2, fig:cyq-complete-quadrilateral: the four circles of a complete quadrilateral and the Miquel point.

The lines a = BC, b = CA, c = AB and a fourth line d that meets them at D, E, F. The program asserts that the six
vertices are different, that the circumcircles of ABC, AEF, BFD and CDE pass through one point M, and that M is none
of the vertices.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circle_through, circles_meet, dist, line_meet, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


A, B, C = pt(0.81, 2.79), pt(0.0, 0.0), pt(2.11, 0.0)
F = A + 0.39 * (B - A)
E = C + 0.37 * (A - C)
D = line_meet(E, F, B, C)
V = [A, B, C, D, E, F]
assert min(dist(P, Q) for i, P in enumerate(V) for Q in V[i + 1:]) > 0.5
G = circle_through(A, B, C)
wA, wB, wC = circle_through(A, E, F), circle_through(B, F, D), circle_through(C, D, E)
M = [X for X in circles_meet(wA, wB) if dist(X, F) > 1e-6][0]
for O, r in (G, wA, wB, wC):
    assert np.isclose(dist(M, O), r)
assert min(dist(M, P) for P in V) > 0.3


def ends(pts, s=0.12):
    """The two outer points of collinear points, pushed outwards by the share s of their distance."""
    P, Q = max(((P, Q) for P in pts for Q in pts), key=lambda pq: dist(*pq))
    return P - s * (Q - P), Q + s * (Q - P)


ALT = ("Four lines a, b, c, d in general position meet at six points A, B, C, D, E, F. The circumcircles of the four "
       "triangles ABC, AEF, BFD and CDE are drawn in four colours, and all four pass through one point M.")


@figure("g24-cyq-complete-quadrilateral", size=(3.8, 3.6), alt=ALT)
def cq(c):
    for (O, r), col in ((G, "muted"), (wA, "series1"), (wB, "series2"), (wC, "series3")):
        c.circle(O, r, color=col, width=0.8)
    for pts, name in (((B, C, D), "a"), ((C, A, E), "b"), ((A, B, F), "c"), ((D, E, F), "d")):
        P1, Q1 = ends(pts)
        c.segment(P1, Q1, color="ink", width=1.0)
        c.label(Q1, name, pos=math.degrees(math.atan2(Q1[1] - P1[1], Q1[0] - P1[0])))
    ctr = (A + B + C + D + E + F) / 6
    fixed = {"A": 180, "C": 225, "F": 180, "D": -110}  # labels clear of the lines and circles
    for P, n in zip(V, "ABCDEF"):
        if n in fixed:
            c.point(P, n, pos=fixed[n])
        else:
            point_out(c, P, n, ctr)
    point_out(c, M, "M", ctr)
