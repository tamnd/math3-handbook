"""G24, Chapter 2, fig:cyq-miquel-triangle: Miquel's theorem for a triangle, two positions.

Panel (a): D, E, F inside the sides; the lines MD, ME, MF make equal directed angles with the sides, marked as equal
ordinary angles. Panel (b): D outside the segment BC; the common point M lies outside the triangle. The program asserts
that M lies on the three circles, the equal directed angles of ex:cyq-pivot, and the positions that the caption states.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (angle_mark, centroid, circle_through, circles_meet, dist, incl, orient, rotate,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402


def point_out(cv, P, name, centre, **kw):
    """A dot at P with its label on the side away from the centre."""
    cv.point(P, name, pos=math.degrees(math.atan2(P[1] - centre[1], P[0] - centre[0])), **kw)


def inside(P, A, B, C):
    return all(orient(X, Y, P) * orient(X, Y, Z) > 0 for X, Y, Z in ((A, B, C), (B, C, A), (C, A, B)))


def miquel(A, B, C, tD, tE, tF):
    D, E, F = B + tD * (C - B), C + tE * (A - C), A + tF * (B - A)
    wA, wB, wC = circle_through(A, E, F), circle_through(B, F, D), circle_through(C, D, E)
    M = [X for X in circles_meet(wA, wB) if dist(X, F) > 1e-6][0]
    for O, r in (wA, wB, wC):
        assert np.isclose(dist(M, O), r)
    return D, E, F, wA, wB, wC, M


def dl(P, Q, R, S):
    """The directed angle from the line PQ to the line RS, in [0, 180)."""
    return (incl(R, S) - incl(P, Q)) % 180.0


A1, B1, C1 = triangle_from_sides(6.0, 5.0, 4.4)
D1, E1, F1, wA1, wB1, wC1, M1 = miquel(A1, B1, C1, 0.45, 0.6, 0.35)
th = dl(M1, D1, B1, C1)
assert np.isclose(th, dl(M1, E1, C1, A1)) and np.isclose(th, dl(M1, F1, A1, B1))
assert inside(M1, A1, B1, C1)

A2, B2, C2 = triangle_from_sides(4.4, 4.6, 3.4)
D2, E2, F2, wA2, wB2, wC2, M2 = miquel(A2, B2, C2, 1.38, 0.45, 0.4)
assert not inside(M2, A2, B2, C2)
assert dist(B2, D2) > dist(B2, C2)

ALT = ("Two panels. (a) A triangle ABC with points D, E, F inside the sides BC, CA, AB. Three coloured circles through "
       "A, E, F, through B, F, D and through C, D, E meet at one point M inside the triangle. Segments join M to D, E "
       "and F, and equal arcs mark the angles that they make with the sides. (b) The same construction with D on the "
       "line BC beyond C; the three circles again meet at one point M, now outside the triangle.")


def panel(c, A, B, C, D, E, F, wA, wB, wC, M, marks, ext=None):
    G = centroid(A, B, C)
    for (O, r), col in ((wA, "series1"), (wB, "series2"), (wC, "series3")):
        c.circle(O, r, color=col, width=0.8)
    c.polygon([A, B, C], color="ink", width=1.1)
    if ext is not None:
        c.segment(*ext, color="ink", width=0.8, dash="dashed")
    for X in (D, E, F):
        c.segment(M, X, color="muted", width=0.6)
    if marks:
        for X in (D, E, F):
            v = rotate(M, X, th) - X
            angle_mark(c, X, M, X + v / np.linalg.norm(v), r=8.0)
    for P, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D"), (E, "E"), (F, "F")):
        if n == "D" and marks:
            c.point(P, n, pos=45)  # panel (a): the label clear of the circles
        else:
            point_out(c, P, n, G)
    point_out(c, M, "M", G if not inside(M, A, B, C) else F)


@figure("g24-cyq-miquel-triangle", size=(5.3, 3.0), panels=2, alt=ALT)
def mt(a, b):
    panel(a, A1, B1, C1, D1, E1, F1, wA1, wB1, wC1, M1, True)
    panel(b, A2, B2, C2, D2, E2, F2, wA2, wB2, wC2, M2, False, ext=(C2, D2))
