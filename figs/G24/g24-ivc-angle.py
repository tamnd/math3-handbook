"""G24, Chapter 10, fig:ivc-angle: the tangent to the image of a curve, found with a circle through O.

The circle kappa passes through X and not through O, and t is its tangent at X. The circle sigma passes through O
and touches t at X, and s is its tangent at O. The image kappa' of kappa is a circle, and the image of sigma is the
line t' through X' parallel to s. The program asserts that sigma touches t at X, that kappa' touches t' at X'
(the distance of its centre from t' equals its radius), that t' is parallel to s, and that the directed angle from
OX to t' is minus the directed angle from OX to t.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, dline, foot, inverse, line_meet, midpoint, perp, pt, same_mod180  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O, K = pt(0, 0), 1.7
X = pt(2.2, 0.6)
Z0 = X + 0.75 * np.array([np.cos(np.radians(35.0)), np.sin(np.radians(35.0))])
R0 = dist(Z0, X)
assert abs(dist(Z0, O) - R0) > 0.3
TD = perp(X - Z0) / R0
# sigma: centre on the normal at X and on the perpendicular bisector of OX
M = midpoint(O, X)
Z = line_meet(X, Z0, M, M + perp(X - O))
assert np.isclose(dist(Z, O), dist(Z, X))
SD = perp(O - Z) / dist(Z, O)
# images
POW = dist(O, Z0) ** 2 - R0**2
Q, RQ = O + (K**2 / POW) * (Z0 - O), K**2 * R0 / abs(POW)
X1 = inverse(X, O, K)
for u in np.linspace(0, 2 * np.pi, 200, endpoint=False):
    assert np.isclose(dist(inverse(Z0 + R0 * pt(np.cos(u), np.sin(u)), O, K), Q), RQ)
assert np.isclose(dist(Q, foot(Q, X1, X1 + SD)), RQ)
assert same_mod180(dline(O, X, X1, X1 + SD), -dline(O, X, X, X + TD))
assert abs(float(TD @ (X - O))) / dist(O, X) < 0.95

ALT = ("A point O on the left and a point X on the right, joined by a line through O, X' and X, with X' between O "
       "and X. A circle kappa on the right through X, with its tangent t at X. A dashed circle sigma through O and X touches t at "
       "X, and its dashed tangent s at O makes with OX the mirror image of the angle that t makes. A small circle "
       "kappa' through X', the image of kappa, touches at X' the line t', which is parallel to s.")


@figure("g24-ivc-angle", size=(4.2, 2.6), alt=ALT)
def angle_fig(cv):
    cv.segment(O - 0.3 * (X - O) / dist(O, X), X + 0.9 * (X - O) / dist(O, X), color="muted", width=0.6)
    cv.circle(Z0, R0, color="ink", width=0.9)
    cv.segment(X - 1.0 * TD, X + 1.0 * TD, color="ink", width=0.9)
    cv.circle(Z, dist(Z, O), color="muted", width=0.6, dash="dashed")
    cv.segment(O - 0.7 * SD, O + 0.7 * SD, color="muted", width=0.6, dash="dashed")
    cv.circle(Q, RQ, color="accent", width=0.9)
    cv.segment(X1 - 0.8 * SD, X1 + 0.8 * SD, color="accent", width=0.9)
    cv.point(O, "O", pos=-150)
    cv.point(X, "X", pos=-115)
    cv.point(X1, "X'", pos=-30)
    cv.label(X + 1.0 * TD, "t", pos=0)
    cv.label(O + 0.7 * SD, "s", pos=180)
    cv.label(X1 + 0.8 * SD, "t'", pos=0)
    cv.label(Z0 + R0 * pt(np.cos(np.radians(60)), np.sin(np.radians(60))), "\\kappa", pos=60)
    cv.label(Q + RQ * pt(np.cos(np.radians(125)), np.sin(np.radians(125))), "\\kappa'", pos=125)
    cv.label(Z + dist(Z, O) * pt(np.cos(np.radians(-100)), np.sin(np.radians(-100))), "\\sigma", pos=-100)
