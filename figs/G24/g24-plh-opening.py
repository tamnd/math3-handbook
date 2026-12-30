"""G24, Chapter 11, fig:plh-opening: the tangents from P with a ruler only, and the polar of a point.

Panel (a): the unit circle, P = (2.4, 0.35), and two lines through P at the directions 168 and 195 degrees. The
program computes A, B and C, D on them, X = AD meet BC and Y = AC meet BD, and the points U, V where XY meets the
circle. It asserts that U and V are the points of contact of the tangents from P, and that XY is the polar of P,
the line of the points X with P . X = 1. Panel (b): O = (0, 0), the radius 1, P = (2.2, 0), its inverse P' and its
polar x = 1/2.2, and a point Q of this polar. The program asserts that the polar of Q passes through P.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, inverse, line_circle, line_meet, perp, pt, right_mark, tangent_points  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = (pt(0.0, 0.0), 1.0)


def direction(deg):
    return pt(np.cos(np.radians(deg)), np.sin(np.radians(deg)))


P = pt(2.4, 0.35)
A, B = line_circle(P, P + direction(168.0), W)
C, D = line_circle(P, P + direction(195.0), W)
X = line_meet(A, D, B, C)
Y = line_meet(A, C, B, D)
U, V = line_circle(X, Y, W)
for T in (U, V):
    assert np.isclose(float(P @ T), 1.0)
    assert min(dist(T, S) for S in tangent_points(P, W)) < 1e-9
assert np.isclose(float(P @ X), 1.0) and np.isclose(float(P @ Y), 1.0)

P2 = pt(2.2, 0.0)
P2i = inverse(P2, W[0], 1.0)
Q = P2i + 1.45 * perp(P2) / np.linalg.norm(P2)
assert np.isclose(float(P2 @ Q), 1.0)
Qi = inverse(Q, W[0], 1.0)
assert np.isclose(float(Q @ P2), 1.0) and np.isclose(float(Q @ (P2 - Qi)), 0.0)

def span(cv, pts, **kw):
    """The segment between the two extreme points of a list of collinear points."""
    u = pts[1] - pts[0]
    ts = [float((S - pts[0]) @ u) for S in pts]
    cv.segment(pts[int(np.argmin(ts))], pts[int(np.argmax(ts))], **kw)


ALT = ("Two panels. (a) A circle without its centre and a point P to its right. Two lines from P cut the circle at "
       "A, B and at C, D. The lines AD and BC meet at X, and the lines AC and BD meet at Y. A coloured line through "
       "X and Y cuts the circle at U and V, and the segments PU and PV touch the circle. (b) A circle with the "
       "centre O and a point P to its right. A coloured line, perpendicular to OP, passes through the inverse point "
       "P' between O and P. A point Q on this line has its own polar, a grey line that passes through P.")


@figure("g24-plh-opening", size=(4.8, 2.4), panels=2, alt=ALT)
def opening(a, b):
    a.circle(W[0], W[1], color="ink", width=1.0)
    for S in (B, D):
        a.segment(P, S, color="muted", width=0.7)
    for S, T, Z in ((A, D, X), (B, C, X), (A, C, Y), (B, D, Y)):
        span(a, [S, T, Z], color="muted", width=0.6)
    E1, E2 = X + 1.5 * (X - Y) / dist(X, Y), Y + 0.25 * (Y - X) / dist(X, Y)
    a.segment(E1, E2, color="accent", width=1.0)
    a.segment(P, U, color="ink", width=0.8)
    a.segment(P, V, color="ink", width=0.8)
    a.point(P, "P", pos=0)
    a.point(A, "A", pos=60)
    a.point(B, "B", pos=120)
    a.point(C, "C", pos=-115)
    a.point(D, "D", pos=-150)
    a.point(X, "X", pos=180)
    a.point(Y, "Y", pos=-20)
    a.point(U, "U", pos=150)
    a.point(V, "V", pos=-45)
    a.caption = "tangents with a ruler"

    b.circle(W[0], W[1], color="ink", width=1.0)
    b.view(-1.25, 2.5, -1.25, 1.75)
    b.segment(W[0], P2, color="muted", width=0.7)
    b.segment(W[0], Q, color="muted", width=0.6, dash="dashed")
    b.line(P2i, P2i + perp(P2), color="accent", width=1.0)
    b.line(P2, P2 + perp(Q), color="muted", width=0.7)
    right_mark(b, P2i, W[0], Q)
    b.point(W[0], "O", pos=-135)
    b.point(P2, "P", pos=-60)
    b.point(P2i, "P'", pos=-45)
    b.point(Q, "Q", pos=0)
    b.caption = "a polar and La Hire"
