"""G24, Chapter 10, fig:ivc-concentric: two circles with no common point become two circles with one centre.

The circles omega_1 (centre (0, 0), radius 4) and omega_2 (centre (7/4, 0), radius 5/4) have the radical axis x = 5,
the common power c = 9 at K = (5, 0) and the limit points L1 = (2, 0) and L2 = (8, 0). Two circles with the centre on
the axis and the power -9 at K pass through L1 and L2. The program asserts these facts and the right angles between
the two families. Then it inverts at L2 with k^2 = pow(L2, omega_1) = 48: it asserts that omega_1 is its own image,
that the image of omega_2 is the circle with the centre L1' = (0, 0) and the radius 8/5, and that the images of the
two circles through L2 are lines through L1'.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, inverse, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W1, W2 = (pt(0, 0), 4.0), (pt(1.75, 0), 1.25)
K0, C = pt(5, 0), 9.0
L1, L2 = pt(2, 0), pt(8, 0)


def power(X, circ):
    return dist(X, circ[0]) ** 2 - circ[1] ** 2


assert np.isclose(power(K0, W1), C) and np.isclose(power(K0, W2), C)
SIG = [(pt(5, q), float(np.sqrt(q * q + C))) for q in (0.0, -2.0)]
for s in SIG:
    assert np.isclose(power(L1, s), 0) and np.isclose(power(L2, s), 0)
    for w in (W1, W2):
        assert np.isclose(dist(s[0], w[0]) ** 2, s[1] ** 2 + w[1] ** 2)
K2 = power(L2, W1)
assert np.isclose(K2, 48.0)
KK = float(np.sqrt(K2))
assert np.allclose(inverse(L1, L2, KK), pt(0, 0))
for u in np.linspace(0, 2 * np.pi, 300, endpoint=False):
    e = pt(np.cos(u), np.sin(u))
    assert np.isclose(dist(inverse(W1[0] + W1[1] * e, L2, KK), W1[0]), 4.0)
    assert np.isclose(dist(inverse(W2[0] + W2[1] * e, L2, KK), pt(0, 0)), 1.6)
LINES = []
for s in SIG:
    pts = [inverse(s[0] + s[1] * pt(np.cos(u), np.sin(u)), L2, KK) for u in (0.4, 2.1, 4.0)]
    d = (pts[1] - pts[0]) / dist(pts[1], pts[0])
    for P in pts:
        assert abs(d[0] * P[1] - d[1] * P[0]) < 1e-9
    LINES.append(d)

ALT = ("Two panels. (a) A large circle omega_1 and a smaller circle omega_2 inside it, to the right of its centre, "
       "with no common point. Two dashed circles pass through the point L_1 inside omega_2 and the point L_2 far to "
       "the right, outside omega_1. They cross omega_1 and omega_2 at right angles. (b) The large circle omega_1 again, "
       "and inside it a circle omega_2' with the same centre L_1'. Two dashed lines through L_1' cross both circles "
       "at right angles.")


@figure("g24-ivc-concentric", size=(5.3, 2.5), panels=2, share=False, ratios=(1.55, 1.0), alt=ALT)
def concentric(a, b):
    a.segment(pt(-4.4, 0), pt(8.3, 0), color="muted", width=0.5)
    for s in SIG:
        a.circle(s[0], s[1], color="accent", width=0.7, dash="dashed")
    a.circle(W1[0], W1[1], color="ink", width=0.9)
    a.circle(W2[0], W2[1], color="ink", width=0.9)
    a.point(L1, "L_1", pos=-125)
    a.point(L2, "L_2", pos=35)
    a.label(W1[0] + 4.0 * pt(np.cos(np.radians(135)), np.sin(np.radians(135))), "\\omega_1", pos=135)
    a.label(W2[0] + 1.25 * pt(np.cos(np.radians(150)), np.sin(np.radians(150))), "\\omega_2", pos=150)
    a.caption = "before"

    for d in LINES:
        b.segment(-4.5 * d, 4.5 * d, color="accent", width=0.7, dash="dashed")
    b.circle(W1[0], W1[1], color="ink", width=0.9)
    b.circle(pt(0, 0), 1.6, color="ink", width=0.9)
    b.point(pt(0, 0), "L_1'", pos=-150)
    b.label(4.0 * pt(np.cos(np.radians(135)), np.sin(np.radians(135))), "\\omega_1", pos=135)
    b.label(1.6 * pt(np.cos(np.radians(205)), np.sin(np.radians(205))), "\\omega_2'", pos=205)
    b.caption = "after the inversion at $L_2$"
