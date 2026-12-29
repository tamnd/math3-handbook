"""G24, Chapter 12, fig:pbf-opening: the same six points of a circle joined in two orders, with the Pascal lines.

Six points of the unit circle at the angles 17, 48, 86, 130, 218 and 344 degrees. Panel (a) joins them in the order of
the angles, panel (b) in the order 1, 6, 2, 4, 3, 5; in each panel the letters A to F follow the order of the path.
The program computes the meeting points X, Y, Z of the opposite sides and asserts that they are collinear, different
and not on the circle, and that the two Pascal lines are different.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, orient, pt  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

ANG = [17, 48, 86, 130, 218, 344]
PTS = [pt(np.cos(np.radians(t)), np.sin(np.radians(t))) for t in ANG]
ORDERS = [(0, 1, 2, 3, 4, 5), (0, 5, 1, 3, 2, 4)]


def hexagon(order):
    H = [PTS[i] for i in order]
    A, B, C, D, E, F = H
    X, Y, Z = line_meet(A, B, D, E), line_meet(B, C, E, F), line_meet(C, D, F, A)
    return H, (X, Y, Z)


DATA = [hexagon(o) for o in ORDERS]
for H, (X, Y, Z) in DATA:
    assert abs(orient(X, Y, Z)) < 1e-9
    for P in (X, Y, Z):
        assert abs(dist(P, pt(0, 0)) - 1) > 0.1
    assert min(dist(X, Y), dist(Y, Z), dist(Z, X)) > 0.5
d0 = DATA[0][1][1] - DATA[0][1][0]
d1 = DATA[1][1][1] - DATA[1][1][0]
assert abs(d0[0] * d1[1] - d0[1] * d1[0]) > 1e-3

ALT = ("Two panels with the same circle and the same six points on it. In each panel the points are joined by a closed "
       "path of six segments, labelled A to F along the path; in the second panel the path crosses itself. The opposite "
       "sides are extended by thin lines to their meeting points X, Y and Z, and a dashed line passes through these "
       "three points.")


@figure("g24-pbf-opening", size=(5.3, 2.6), panels=2, share=True, alt=ALT)
def opening(a, b):
    for cv, (H, (X, Y, Z)), cap in ((a, DATA[0], "the order $ABCDEF$ of the circle"), (b, DATA[1], "a path that crosses itself")):
        L = Lines(cv)
        cv.circle(pt(0, 0), 1.0, color="ink", width=0.8)
        A, B, C, D, E, F = H
        for (P, Q), M in (((A, B), X), ((D, E), X), ((B, C), Y), ((E, F), Y), ((C, D), Z), ((F, A), Z)):
            L.span([P, Q, M], circles=[(pt(0, 0), 1.0)])
        for i in range(6):
            L.seg(H[i], H[(i + 1) % 6], color="ink", width=0.9)
        L.span([X, Y, Z], color="accent", width=0.8, ext=0.3, dash="dashed")
        for P, n in zip(H, "ABCDEF"):
            cv.point(P, n, pos=L.free(P, [(pt(0, 0), 1.0)]))
        for P, n in zip((X, Y, Z), "XYZ"):
            cv.point(P, n, color="accent", pos=L.free(P))
        cv.caption = cap
