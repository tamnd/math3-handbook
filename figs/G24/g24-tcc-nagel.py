"""G24, Chapter 5, fig:tcc-nagel: the lines from the vertices to the touch points of the excircles meet at one point.

The program computes the touch points D', E', F' of the excircles opposite A, B, C on the sides BC, CA, AB. It asserts
the tangent lengths |BD'| = |AE'| = s - c, |CD'| = |AF'| = s - b, |CE'| = |BF'| = s - a, that each point is an inner
point of its side, and that the three lines AD', BE', CF' pass through one point.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, excircle, foot, line_meet, orient, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b, c = 6.0, 5.0, 4.0
A, B, C = triangle_from_sides(a, b, c)
s = (a + b + c) / 2
(Ia, ra), (Ib, rb), (Ic, rc) = excircle(A, B, C), excircle(B, C, A), excircle(C, A, B)
Dp, Ep, Fp = foot(Ia, B, C), foot(Ib, C, A), foot(Ic, A, B)
for P, Q, length in [(B, Dp, s - c), (A, Ep, s - c), (C, Dp, s - b), (A, Fp, s - b), (C, Ep, s - a), (B, Fp, s - a)]:
    assert np.isclose(dist(P, Q), length)
for X, P, Q in [(Dp, B, C), (Ep, C, A), (Fp, A, B)]:
    assert np.isclose(dist(P, X) + dist(X, Q), dist(P, Q))
Na = line_meet(A, Dp, B, Ep)
assert abs(orient(C, Fp, Na)) < 1e-9

ALT = ("A triangle ABC. Arcs of the three excircles touch the sides at D' on BC, E' on CA and F' on AB. The lines AD', "
       "BE' and CF' meet at one point inside the triangle. Equal strokes mark BD' and AE', then CD' and AF', then CE' "
       "and BF'.")


@figure("g24-tcc-nagel", size=(3.0, 2.6), alt=ALT)
def nagel(cv):
    for (centre, rad), X in [((Ia, ra), Dp), ((Ib, rb), Ep), ((Ic, rc), Fp)]:
        t = math.degrees(math.atan2(X[1] - centre[1], X[0] - centre[0]))
        span = math.degrees(1.2 / rad)
        cv.arc(centre, rad, t - span, t + span, color="accent", width=0.8)
    cv.polygon([A, B, C], color="ink", width=1.0)
    for V, X in [(A, Dp), (B, Ep), (C, Fp)]:
        cv.segment(V, X, color="muted", width=0.7)
    for n, pairs in [(1, [(B, Dp), (A, Ep)]), (2, [(C, Dp), (A, Fp)]), (3, [(C, Ep), (B, Fp)])]:
        for P, Q in pairs:
            cv.equal_marks(P, Q, n)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=210)
    cv.point(C, "C", pos=-30)
    cv.point(Dp, "D'", pos=-90)
    cv.point(Ep, "E'", pos=250)
    cv.point(Fp, "F'", pos=290)
    cv.point(Na, color="accent")
