"""G24, Chapter 11, fig:plh-harmonic-quad: a harmonic quadrilateral and the tangents at A and C.

The unit circle with A at 205 degrees, C at 335 degrees and B at 95 degrees. The tangents at A and C meet at T, and
D is the second point of the line TB on the circle. The program asserts that |AB||CD| = |BC||DA|, that A and C
separate B and D, and that BD is the symmedian from B: it makes equal angles with BA and with the median BM.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import angle, dist, line_meet, midpoint, on_circle, orient, pt, second_point, tangent_dir  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = (pt(0.0, 0.0), 1.0)
A, C, B = (on_circle(W, t) for t in (205.0, 335.0, 95.0))
T = line_meet(A, A + tangent_dir(W, A), C, C + tangent_dir(W, C))
D = second_point(B, T, W)
M = midpoint(A, C)
assert np.isclose(dist(A, B) * dist(C, D), dist(B, C) * dist(D, A))
assert orient(A, C, B) * orient(A, C, D) < 0
assert np.isclose(angle(A, B, D), angle(M, B, C))

ALT = ("A circle with the points B at the top, A at the lower left, C at the lower right and D near the bottom. The "
       "quadrilateral ABCD is drawn. The tangents at A and C meet at T below the circle, and a coloured line from B "
       "through D runs on to T.")


@figure("g24-plh-harmonic-quad", size=(2.6, 2.8), alt=ALT)
def harmonic_quad(cv):
    cv.circle(W[0], W[1], color="ink", width=1.0)
    cv.polygon([A, B, C, D], color="ink", width=0.8)
    cv.segment(A, T, color="muted", width=0.7)
    cv.segment(C, T, color="muted", width=0.7)
    cv.segment(B, T, color="accent", width=1.0)
    for P, name, pos in ((A, "A", 180), (B, "B", 90), (C, "C", 0), (D, "D", -30), (T, "T", -90)):
        cv.point(P, name, pos=pos)
