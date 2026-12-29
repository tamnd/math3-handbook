"""G24, Chapter 10, fig:ivc-imo1996: IMO 1996, Problem 2, and its picture after an inversion at A.

The point P is taken on the circle of the points X with |XB| / |XC| = |AB| / |AC|, inside the triangle. The program
asserts that P is inside the triangle and that angle APB - angle ACB = angle APC - angle ABC. With D and E the
incentres of APB and APC, it asserts that the lines AP, BD and CE meet at one point U. Panel (b) inverts at A with
k^2 = |AB| |AC|, and the program asserts that |P'B'| = |P'C'|.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, equal_lengths, incircle, inverse, line_meet, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C = pt(1.4, 3.6), pt(0.0, 0.0), pt(5.0, 0.0)
Q = dist(A, B) / dist(A, C)
CEN, RAD = (B - Q * Q * C) / (1 - Q * Q), Q * dist(B, C) / abs(1 - Q * Q)
P = CEN + RAD * pt(math.cos(math.radians(11.0)), math.sin(math.radians(11.0)))
assert np.isclose(dist(P, B) / dist(P, C), Q)
for X, Y, Z in ((A, B, C), (B, C, A), (C, A, B)):
    assert orient(X, Y, P) * orient(X, Y, Z) > 0
assert np.isclose(angle(A, P, B) - angle(A, C, B), angle(A, P, C) - angle(A, B, C))
D, E = incircle(A, P, B)[0], incircle(A, P, C)[0]
U = line_meet(A, P, B, D)
assert np.allclose(U, line_meet(A, P, C, E))
K = math.sqrt(dist(A, B) * dist(A, C))
B1, C1, P1 = inverse(B, A, K), inverse(C, A, K), inverse(P, A, K)
assert np.isclose(dist(P1, B1), dist(P1, C1))

ALT = ("Two panels. (a) A triangle ABC with a point P inside it, the incentres D of APB and E of APC, and the lines "
       "AP, BD and CE meeting at a point U of the segment AP. (b) The images B', C', P' of B, C, P under an inversion "
       "at A, with the triangle A B' C' and the equal segments P'B' and P'C' marked.")


@figure("g24-ivc-imo1996", size=(5.2, 2.5), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def imo1996(a, b):
    a.polygon([A, B, C], color="ink", width=1.0)
    a.segment(A, P, color="muted", width=0.7)
    a.segment(B, P, color="muted", width=0.7)
    a.segment(C, P, color="muted", width=0.7)
    a.segment(B, U, color="accent", width=0.9)
    a.segment(C, U, color="accent", width=0.9)
    a.point(A, "A", pos=90)
    a.point(B, "B", pos=-150)
    a.point(C, "C", pos=-30)
    a.point(P, "P", pos=-90)
    a.point(D, "D", pos=170)
    a.point(E, "E", pos=-110)
    a.point(U, "U", pos=10)
    a.caption = "the problem"

    b.polygon([A, B1, C1], color="ink", width=1.0)
    b.segment(A, P1, color="muted", width=0.7)
    b.segment(P1, B1, color="accent", width=0.9)
    b.segment(P1, C1, color="accent", width=0.9)
    equal_lengths(b, [(P1, B1), (P1, C1)])
    b.point(A, "A", pos=90)
    b.point(B1, "B'", pos=-150)
    b.point(C1, "C'", pos=-30)
    b.point(P1, "P'", pos=-90)
    b.caption = "after the inversion"
