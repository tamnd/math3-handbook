"""G24, Chapter 11, fig:plh-quadrilateral: the complete quadrilateral and the harmonic points on a diagonal.

A = (0, 0), B = (1, 2), C = (2.6, 1.4) and D = (3.6, 0). The four lines are ADF, BCF, ABE and CDE, so F = AD meet
BC and E = AB meet CD. The program computes X = BD meet AC and G = EF meet AC, and asserts that (A, C; X, G) = -1
and that X lies between A and C while G does not.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import line_meet, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

A, B, C, D = pt(0.0, 0.0), pt(1.0, 2.0), pt(2.6, 1.4), pt(3.6, 0.0)
F = line_meet(A, D, B, C)
E = line_meet(A, B, C, D)
X = line_meet(B, D, A, C)
G = line_meet(E, F, A, C)
u = C - A
a, c, x, g = (float((P - A) @ u) for P in (A, C, X, G))
assert np.isclose((x - a) * (g - c) / ((x - c) * (g - a)), -1.0)
assert a < x < c and not a < g < c


def span(cv, pts, **kw):
    """The segment between the two extreme points of a list of collinear points."""
    v = pts[1] - pts[0]
    ts = [float((S - pts[0]) @ v) for S in pts]
    cv.segment(pts[int(np.argmin(ts))], pts[int(np.argmax(ts))], **kw)


ALT = ("Four black lines meet in six points A, B, C, D, E, F; the lines are ADF, BCF, ABE and CDE. The diagonal AC "
       "is coloured and runs on to G. The grey diagonal BD crosses it at X between A and C, and the grey diagonal "
       "EF meets its extension at G beyond C.")


@figure("g24-plh-quadrilateral", size=(3.8, 2.2), alt=ALT)
def quadrilateral(cv):
    for pts in ((A, D, F), (B, C, F), (A, B, E), (C, D, E)):
        span(cv, list(pts), color="ink", width=0.8)
    span(cv, [A, C, X, G], color="accent", width=1.0)
    span(cv, [B, D, X], color="muted", width=0.7, dash="dashed")
    span(cv, [E, F, G], color="muted", width=0.7, dash="dashed")
    for P, name, pos in ((A, "A", -135), (B, "B", 150), (C, "C", 100), (D, "D", -90), (E, "E", 90),
                         (F, "F", -60), (X, "X", -80), (G, "G", 60)):
        cv.point(P, name, pos=pos)
