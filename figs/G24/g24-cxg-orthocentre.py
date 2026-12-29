"""G24, Chapter 8, fig:cxg-orthocentre: an obtuse triangle on the unit circle, its orthocentre and nine-point circle.

A = e^{i 110}, B = e^{i 160}, C = e^{i 10}, so the angle at A is 105 degrees. The program asserts that h = a + b + c
(prop:cxg-orthocentre) is the meeting point of the altitudes, that it lies outside the circle, and that the circle
with the centre h/2 and the radius 1/2 passes through the midpoints of the sides, the feet of the altitudes and the
midpoints of AH, BH, CH.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, feet_of_altitudes, midpoint, on_circle, orthocentre, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

G = (pt(0.0, 0.0), 1.0)
A, B, C = on_circle(G, 110), on_circle(G, 160), on_circle(G, 10)
assert angle(B, A, C) > 90
H = A + B + C
assert np.allclose(H, orthocentre(A, B, C)) and dist(H, G[0]) > 1
N = H / 2
FA, FB, FC = feet_of_altitudes(A, B, C)
nine = [midpoint(B, C), midpoint(C, A), midpoint(A, B), FA, FB, FC, midpoint(A, H), midpoint(B, H), midpoint(C, H)]
for P in nine:
    assert np.isclose(dist(P, N), 0.5)

ALT = ("The unit circle with centre O and a triangle ABC on it. A is on the upper left, B to the left of A and a "
       "little lower, and C on the right, so the angle at A is obtuse. The sides AB and AC are extended beyond A. "
       "The three altitudes are drawn; they meet at H above A, outside the circle. A dashed circle of half the "
       "radius has its centre N halfway between O and H; it passes through the midpoints of the sides and the feet "
       "of the altitudes.")


@figure("g24-cxg-orthocentre", size=(3.0, 3.2), alt=ALT)
def ortho(cv):
    cv.circle(*G, color="ink", width=0.8)
    cv.circle(N, 0.5, color="accent", width=0.8, dash="dashed")
    cv.segment(C, FB, color="muted", width=0.5)
    cv.segment(B, FC, color="muted", width=0.5)
    cv.segment(FA, H, color="muted", width=0.6)
    cv.segment(B, H, color="muted", width=0.6)
    cv.segment(C, H, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.1)
    cv.segment(G[0], H, color="accent", width=0.6)
    for P in (FA, FB, FC):
        cv.point(P, r=1.2)
    cv.point(G[0], "O", pos=-90)
    cv.point(N, "N", pos=190)
    cv.point(H, "H", pos=90)
    cv.point(A, "A", pos=-62)
    cv.point(B, "B", pos=180)
    cv.point(C, "C", pos=0)
