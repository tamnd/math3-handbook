"""G24, Chapter 11, fig:plh-brocard: Brocard's theorem.

The unit circle with A, B, C, D at 100, 150, 220 and 320 degrees. P = AB meet CD, Q = AD meet BC and R = AC meet BD.
The program asserts that each side line of the triangle PQR is the polar of the opposite vertex, that is
P . Q = Q . R = R . P = 1, that O is the orthocentre of PQR, and that R lies inside the circle and P, Q outside.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import foot, line_meet, on_circle, orthocentre, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = (pt(0.0, 0.0), 1.0)
A, B, C, D = (on_circle(W, t) for t in (100.0, 150.0, 220.0, 320.0))
P = line_meet(A, B, C, D)
Q = line_meet(A, D, B, C)
R = line_meet(A, C, B, D)
for X, Y in ((P, Q), (Q, R), (R, P)):
    assert np.isclose(float(X @ Y), 1.0)
assert np.allclose(orthocentre(P, Q, R), W[0])
assert np.linalg.norm(R) < 1 < min(np.linalg.norm(P), np.linalg.norm(Q))


def span(cv, pts, **kw):
    """The segment between the two extreme points of a list of collinear points."""
    v = pts[1] - pts[0]
    ts = [float((S - pts[0]) @ v) for S in pts]
    cv.segment(pts[int(np.argmin(ts))], pts[int(np.argmax(ts))], **kw)


ALT = ("A circle with the centre O and four points A, B, C, D on it. The lines AB and CD meet at P on the left, the "
       "lines AD and BC meet at Q above, and the diagonals AC and BD meet at R inside. The triangle PQR is "
       "coloured. Grey dashed segments of the altitudes from P and Q end at O.")


@figure("g24-plh-brocard", size=(3.0, 2.9), alt=ALT)
def brocard(cv):
    cv.circle(W[0], W[1], color="ink", width=1.0)
    for pts in ((A, B, P), (C, D, P), (A, D, Q), (B, C, Q), (A, C), (B, D)):
        span(cv, list(pts), color="ink", width=0.6)
    cv.polygon([P, Q, R], color="accent", width=1.0)
    for V, X, Y in ((P, Q, R), (Q, R, P)):
        span(cv, [V, W[0], foot(V, X, Y)], color="muted", width=0.6, dash="dashed")
    for X, name, pos in ((A, "A", 30), (B, "B", 150), (C, "C", -120), (D, "D", -30), (P, "P", 180),
                         (Q, "Q", 90), (R, "R", 15), (W[0], "O", 0)):
        cv.point(X, name, pos=pos)
