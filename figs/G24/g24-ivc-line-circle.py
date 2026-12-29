"""G24, Chapter 10, fig:ivc-line-circle: the image of a line, and the image of a circle that does not pass through O.

(a) The line l does not pass through O, and A is the foot of the perpendicular from O. The program asserts that the
images of A and of a point X of l lie on the circle with the diameter OA', and that the angle OX'A' is right.
(b) The circle omega has the centre P and does not pass through O. The program inverts 400 points of omega and
asserts that they lie on the circle with the centre Q = O + (k^2/p)(P - O) and the radius k^2 rho/p, where p is the
power of O. It asserts that Q is not the image P' of P, that the line OP meets omega at U and V, and that U' and V'
are the ends of a diameter of the image.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, foot, inverse, midpoint, perp, pt, right_mark  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O = pt(0, 0)
# (a)
K1 = 1.25
A = pt(1.0, 0.35)
W = perp(A - O) / dist(A, O)
X = A + 0.9 * W
A1, X1 = inverse(A, O, K1), inverse(X, O, K1)
C1 = midpoint(O, A1)
assert np.allclose(foot(O, A, X), A)
assert np.isclose(dist(C1, X1), dist(C1, O)) and abs(float((O - X1) @ (A1 - X1))) < 1e-9

# (b)
K2 = 1.05
P, RHO = 2.0 * pt(np.cos(np.radians(12.0)), np.sin(np.radians(12.0))), 0.9
POW = dist(O, P) ** 2 - RHO**2
Q, RQ = O + (K2**2 / POW) * (P - O), K2**2 * RHO / POW
P1 = inverse(P, O, K2)
for t in np.linspace(0, 2 * np.pi, 400, endpoint=False):
    Z = P + RHO * pt(np.cos(t), np.sin(t))
    assert np.isclose(dist(inverse(Z, O, K2), Q), RQ)
assert dist(Q, P1) > 0.1
E = (P - O) / dist(P, O)
U, V = P - RHO * E, P + RHO * E
U1, V1 = inverse(U, O, K2), inverse(V, O, K2)
assert np.allclose(midpoint(U1, V1), Q) and np.isclose(dist(U1, V1), 2 * RQ)

ALT = ("Two panels. (a) A point O, a line l to the right of it with the foot A of the perpendicular from O, and a "
       "point X of l. The circle with the diameter OA' passes through O, through A' beyond A on the ray OA, and through "
       "X' on the segment OX, with a right angle at X'. (b) A point O, a circle omega with the centre P on the right, "
       "and its image, a smaller circle between O and omega with the centre Q. The image P' of P is a different "
       "point near Q on the line OP.")


@figure("g24-ivc-line-circle", size=(5.2, 2.4), panels=2, share=False, alt=ALT)
def line_circle(a, b):
    a.segment(A - 1.1 * W, A + 1.25 * W, color="ink", width=0.9)
    a.circle(C1, dist(C1, O), color="accent", width=0.9)
    a.segment(O, A, color="muted", width=0.6)
    a.segment(O, X, color="muted", width=0.6)
    a.segment(X1, A1, color="muted", width=0.6, dash="dashed")
    right_mark(a, A, O, X)
    right_mark(a, X1, O, A1)
    a.point(O, "O", pos=-150)
    a.point(A, "A", pos=-30)
    a.point(X, "X", pos=10)
    a.point(A1, "A'", pos=20)
    a.point(X1, "X'", pos=120)
    a.label(A - 1.0 * W, "\\ell", pos=0)
    a.caption = "a line"

    b.segment(O, V + 0.2 * E, color="muted", width=0.6)
    b.circle(P, RHO, color="ink", width=0.9)
    b.circle(Q, RQ, color="accent", width=0.9)
    b.point(O, "O", pos=-150)
    b.point(P, "P", pos=90)
    b.point(Q, "Q", pos=80)
    b.point(P1, "P'", pos=-70, gap=2)
    b.label(P + RHO * pt(np.cos(np.radians(-60)), np.sin(np.radians(-60))), "\\omega", pos=-60)
    b.caption = "a circle"
