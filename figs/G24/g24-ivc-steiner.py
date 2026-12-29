"""G24, Chapter 10, fig:ivc-steiner: a closed chain between two concentric circles.

The circles have the centre O and the radii R = 3 and r = 1. Each circle of the chain has the radius (R - r)/2 = 1
and its centre on the circle of radius (R + r)/2 = 2. Two neighbours have centres at the angle 2 alpha from O, with
sin alpha = (R - r)/(R + r) = 1/2. The program asserts the touching of each chain circle with both circles and with
its neighbours, that the six circles are different and that the chain closes, and that the touch point T of the
first two circles is the foot of the perpendicular from O to the line of their centres, so that OTP_1 has a right
angle at T and the angle alpha at O.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, midpoint, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O, R, r = pt(0, 0), 3.0, 1.0
RHO, D = (R - r) / 2, (R + r) / 2
ALPHA = np.degrees(np.arcsin((R - r) / (R + r)))
assert np.isclose(ALPHA, 30.0)
TH0 = 15.0
CEN = [D * pt(np.cos(np.radians(TH0 + 2 * ALPHA * j)), np.sin(np.radians(TH0 + 2 * ALPHA * j))) for j in range(6)]
for j, P in enumerate(CEN):
    assert np.isclose(dist(O, P), R - RHO) and np.isclose(dist(O, P), r + RHO)
    assert np.isclose(dist(P, CEN[(j + 1) % 6]), 2 * RHO)
    assert all(dist(P, CEN[i]) > 0.1 for i in range(6) if i != j)
T = midpoint(CEN[0], CEN[1])
assert abs(float((T - O) @ (CEN[1] - CEN[0]))) < 1e-9 and np.isclose(angle(T, O, CEN[0]), ALPHA)

ALT = ("Two circles with the same centre O, of radii 3 and 1, and six equal circles in the ring between them, each "
       "touching both circles and its two neighbours. The centres P_1 and P_2 of two neighbours are joined to O, and "
       "the touch point T of these two circles is marked. The triangle O T P_1 has a right angle at T, and the angle "
       "P_1 O P_2 is marked as 2 alpha.")


@figure("g24-ivc-steiner", size=(2.8, 2.8), alt=ALT)
def steiner(cv):
    cv.circle(O, R, color="ink", width=1.0)
    cv.circle(O, r, color="ink", width=1.0)
    for P in CEN:
        cv.circle(P, RHO, color="accent", width=0.8)
    cv.segment(O, CEN[0], color="muted", width=0.6)
    cv.segment(O, CEN[1], color="muted", width=0.6)
    cv.segment(O, T, color="muted", width=0.6, dash="dashed")
    cv.segment(CEN[0], CEN[1], color="muted", width=0.6)
    right_mark(cv, T, O, CEN[1])
    cv.angle(O, CEN[0], CEN[1], r=14, color="ink")
    cv.label(0.72 * pt(np.cos(np.radians(30)), np.sin(np.radians(30))), "2\\alpha", pos="center")
    cv.point(O, "O", pos=-120)
    cv.point(CEN[0], "P_1", pos=-30)
    cv.point(CEN[1], "P_2", pos=120)
    cv.point(T, "T", pos=0, gap=5)
