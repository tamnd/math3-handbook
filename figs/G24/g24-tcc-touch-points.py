"""G24, Chapter 5, fig:tcc-touch-points: the tangent lengths of the incircle and of the excircle opposite A.

A triangle with b > c. The program computes the touch points D, E, F of the incircle and D', E_a, F_a of the excircle
opposite A as feet of perpendiculars from the centres. It asserts the tangent lengths s - a, s - b, s - c and s, that
|BD'| = |CD| = s - c and |CD'| = |BD| = s - b, that the midpoint M of BC is the midpoint of DD', and that I and I_a
are on the bisector of the angle A with |AI| / |AI_a| = (s - a) / s.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import (dist, excircle, incircle, midpoint, orient, touch_points,  # noqa: E402
                    triangle_from_sides)

from mhb.figlib import figure  # noqa: E402

a, b, c = 4.0, 7.0, 4.2
A, B, C = triangle_from_sides(a, b, c)
s = (a + b + c) / 2
I, r = incircle(A, B, C)
Ia, ra = excircle(A, B, C)
D, E, F = touch_points(I, A, B, C)
Dp, Ea, Fa = touch_points(Ia, A, B, C)
M = midpoint(B, C)
for P, Q, length in [(A, E, s - a), (A, F, s - a), (B, F, s - b), (B, D, s - b), (C, D, s - c), (C, E, s - c),
                     (A, Ea, s), (A, Fa, s), (B, Fa, s - c), (B, Dp, s - c), (C, Dp, s - b), (C, Ea, s - b)]:
    assert np.isclose(dist(P, Q), length)
assert np.allclose(midpoint(D, Dp), M)
assert np.isclose(dist(M, D), abs(b - c) / 2)
assert abs(orient(A, I, Ia)) < 1e-9
assert np.isclose(dist(A, I) / dist(A, Ia), (s - a) / s)
assert np.isclose(r / ra, (s - a) / s)
assert dist(A, Fa) > dist(A, B) and dist(A, Ea) > dist(A, C)

ALT = ("A triangle ABC with the incircle, centre I, touching BC, CA, AB at D, E, F, and the excircle opposite A, "
       "centre I_a, touching BC at D' and the lines CA and AB beyond C and B at E_a and F_a. The midpoint M of BC lies "
       "half way between D and D'. Equal strokes mark the equal tangent lengths: AE and AF; BF, BD, CD' and CE_a; CE "
       "and BF_a. A dashed line from A passes through I and I_a.")


@figure("g24-tcc-touch-points", size=(3.2, 3.4), alt=ALT)
def touch(cv):
    cv.segment(B, Fa, color="ink", width=0.6)
    cv.segment(C, Ea, color="ink", width=0.6)
    cv.segment(A, Ia, color="muted", width=0.6, dash="dashed")
    cv.polygon([A, B, C], color="ink", width=1.0)
    cv.circle(I, r, color="ink", width=0.8)
    cv.circle(Ia, ra, color="accent", width=0.8)
    cv.equal_marks(A, E, 1)
    cv.equal_marks(A, F, 1)
    for P, Q in [(B, F), (B, D), (C, Dp), (C, Ea)]:
        cv.equal_marks(P, Q, 2)
    for P, Q in [(C, E), (B, Fa)]:
        cv.equal_marks(P, Q, 3)
    cv.point(A, "A", pos=135)
    cv.point(B, "B", pos=210)
    cv.point(C, "C", pos=60)
    cv.point(D, "D", pos=-90)
    cv.point(E, "E", pos=60)
    cv.point(F, "F", pos=180)
    cv.point(Dp, "D'", pos=-90)
    cv.point(Ea, "E_a", pos=45)
    cv.point(Fa, "F_a", pos=180)
    cv.point(M, "M", pos=90)
    cv.point(I, "I", pos=45)
    cv.point(Ia, "I_a", pos=0)
