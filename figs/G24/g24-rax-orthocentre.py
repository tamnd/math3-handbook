"""G24, Chapter 3, fig:rax-orthocentre: the orthocentre as the radical centre of the circles on the sides.

The triangle has the sides 13, 14, 15. The program draws the circles with the diameters BC, CA, AB and the three
altitudes. It asserts that each foot of an altitude is on the two circles that it should be on, that the altitudes are
the radical axes of the three pairs of circles, and that the orthocentre H has the same power -495/16 (in the units of
the triangle with the side 14) for the three circles.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, feet_of_altitudes, midpoint, orient, orthocentre, pt  # noqa: E402
from g24rax import power, radical_centre  # noqa: E402

from mhb.figlib import figure  # noqa: E402

S = 0.2
A, B, C = pt(5 * S, 12 * S), pt(0, 0), pt(14 * S, 0)
D, E, F = feet_of_altitudes(A, B, C)
H = orthocentre(A, B, C)
WA = (midpoint(B, C), dist(B, C) / 2)
WB = (midpoint(C, A), dist(C, A) / 2)
WC = (midpoint(A, B), dist(A, B) / 2)
for P, cs in ((D, (WB, WC)), (E, (WA, WC)), (F, (WA, WB)), (A, (WB, WC)), (B, (WA, WC)), (C, (WA, WB))):
    for w in cs:
        assert np.isclose(power(P, w), 0.0)
R = radical_centre(WA, WB, WC)
assert np.allclose(R, H)
assert np.allclose(H, pt(5 * S, 15 / 4 * S))
p = [power(H, w) for w in (WA, WB, WC)]
assert np.allclose(p, -495 / 16 * S * S)
for V, Q in ((A, D), (B, E), (C, F)):
    assert abs(orient(V, Q, H)) < 1e-12

ALT = ("A triangle ABC with the three circles that have its sides as diameters, drawn thin. The three altitudes AD, "
       "BE and CF are dashed. Every two circles meet at a vertex and at the foot of an altitude, and the altitudes "
       "meet at the orthocentre H inside the triangle.")


@figure("g24-rax-orthocentre", size=(3.0, 3.0), alt=ALT)
def orthocentre_fig(cv):
    for w in (WA, WB, WC):
        cv.circle(w[0], w[1], color="muted", width=0.6)
    for P, Q in ((A, B), (B, C), (C, A)):
        cv.segment(P, Q, color="ink", width=0.9)
    for V, Q in ((A, D), (B, E), (C, F)):
        cv.segment(V, Q, color="accent", width=0.8, dash="dashed")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=-150)
    cv.point(C, "C", pos=-30)
    cv.point(D, "D", pos=-90)
    cv.point(E, "E", pos=40)
    cv.point(F, "F", pos=150)
    cv.point(H, "H", pos=122)
