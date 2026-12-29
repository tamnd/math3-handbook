"""G24, Chapter 11, fig:plh-circle: four points of a circle seen from a fifth point P and from A along the tangent.

The unit circle with A, B, C, D at 200, 290, 10, 70 degrees and P at 125 degrees. The program asserts that the cross
ratio of sines of the lines PA, PB, PC, PD equals that of the tangent t_A and the lines AB, AC, AD, and that its
absolute value is |AC||BD|/(|BC||AD|).
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, on_circle, pt, tangent_dir  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = (pt(0.0, 0.0), 1.0)
A, B, C, D = (on_circle(W, t) for t in (200.0, 290.0, 10.0, 70.0))
P = on_circle(W, 125.0)
TA = tangent_dir(W, A)


def cross_dirs(u1, u2, u3, u4):
    al, be, ga, de = (np.arctan2(u[1], u[0]) for u in (u1, u2, u3, u4))
    return np.sin(ga - al) * np.sin(de - be) / (np.sin(ga - be) * np.sin(de - al))


k1 = cross_dirs(A - P, B - P, C - P, D - P)
k2 = cross_dirs(TA, B - A, C - A, D - A)
assert np.isclose(k1, k2)
assert np.isclose(abs(k1), dist(A, C) * dist(B, D) / (dist(B, C) * dist(A, D)))

ALT = ("A circle with four points A, B, C, D and a fifth point P on it. Grey lines join P to the four points. "
       "Coloured lines join A to B, C and D, and a coloured line t_A touches the circle at A.")


@figure("g24-plh-circle", size=(3.0, 2.6), alt=ALT)
def circle(cv):
    cv.circle(W[0], W[1], color="ink", width=1.0)
    for X in (A, B, C, D):
        cv.segment(P, X, color="muted", width=0.7)
    for X in (B, C, D):
        cv.segment(A, X, color="accent", width=0.8)
    E1, E2 = A - 0.75 * TA, A + 0.9 * TA
    cv.segment(E1, E2, color="accent", width=0.8)
    cv.label(E1, "t_A", pos=180 + np.degrees(np.arctan2(TA[1], TA[0])))
    for X, name in ((A, "A"), (B, "B"), (C, "C"), (D, "D"), (P, "P")):
        cv.point(X, name, pos=float(np.degrees(np.arctan2(X[1], X[0]))))
