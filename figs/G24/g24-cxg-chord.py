"""G24, Chapter 8, fig:cxg-chord: a chord of the unit circle, a foot of a perpendicular, and two tangents.

A = e^{i 210}, B = e^{i 320} on the unit circle and a point Z outside it. The program asserts that the formula
p = (a + b + z - ab conj(z))/2 of prop:cxg-foot gives the foot of the perpendicular from Z to AB, that the formula
t = 2ab/(a + b) of prop:cxg-tangents-meet gives the meeting point of the tangents at A and B, and that Z and T lie
outside the circle.
"""

import cmath
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, foot, line_meet, on_circle, perp, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def z_(P):
    return complex(P[0], P[1])


def p_(c):
    return pt(c.real, c.imag)


G = (pt(0.0, 0.0), 1.0)
A, B = on_circle(G, 210), on_circle(G, 320)
Z = pt(0.4, -1.45)
a, b, z = z_(A), z_(B), z_(Z)
P = p_((a + b + z - a * b * z.conjugate()) / 2)
assert np.allclose(P, foot(Z, A, B))
T = p_(2 * a * b / (a + b))
assert np.allclose(T, line_meet(A, A + perp(A), B, B + perp(B)))
assert dist(Z, G[0]) > 1 and dist(T, G[0]) > 1
assert abs(cmath.phase((z_(P) - z_(A)) / (z_(B) - z_(A)))) < 1e-12  # P lies on the segment side of A towards B

ALT = ("The unit circle with centre O. A chord AB runs across its lower part, from A at the lower left to B at the "
       "lower right. A point Z lies below the circle, and a segment from Z meets the line AB at a right angle at "
       "P. The tangents at A and B are drawn and meet at the point T below the circle.")


@figure("g24-cxg-chord", size=(3.0, 3.0), alt=ALT)
def chord(cv):
    cv.circle(*G, color="ink", width=0.8)
    cv.segment(A, T, color="muted", width=0.6)
    cv.segment(B, T, color="muted", width=0.6)
    cv.segment(A, B, color="accent", width=1.1)
    cv.segment(Z, P, color="ink", width=0.7, dash="dashed")
    right_mark(cv, P, Z, B)
    cv.point(G[0], "O", pos=90)
    cv.point(A, "A", pos=180)
    cv.point(B, "B", pos=0)
    cv.point(Z, "Z", pos=0)
    cv.point(P, "P", pos=90)
    cv.point(T, "T", pos=-90)
