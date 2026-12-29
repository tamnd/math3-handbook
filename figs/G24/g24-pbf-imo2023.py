"""G24, Chapter 12, fig:pbf-imo2023: the figure of IMO 2023, Problem 2, with the hexagon PPMBDT of the solution.

The circle Omega is the unit circle, with S = (0, 1), S' = (0, -1), B and C at the polar angles 215 and 325 degrees,
and A at 117 degrees. The program asserts that L, P, S are collinear, that T and M lie on omega, and that the tangent
to omega at P meets BS at a point X of the line AS'.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import circle_through, dist, line_meet, orient, pt, reflect  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def on_unit(deg):
    return pt(math.cos(math.radians(deg)), math.sin(math.radians(deg)))


O = pt(0.0, 0.0)
A, B, C = on_unit(117), on_unit(215), on_unit(325)
S, Sp = pt(0.0, 1.0), pt(0.0, -1.0)
E = pt(A[0], -A[1])
D = line_meet(A, E, B, S)
L = line_meet(B, E, D, D + pt(1, 0))
W = circle_through(B, D, L)
P = reflect(B, O, W[0])
T = line_meet(A, E, P, Sp)
M = line_meet(A, P, B, Sp)
tdir = np.array([-(P - W[0])[1], (P - W[0])[0]])
X = line_meet(P, P + tdir, B, S)
assert dist(A, B) < dist(A, C) and abs(orient(L, P, S)) < 1e-9
for Q in (T, M, P):
    assert abs(dist(Q, W[0]) - W[1]) < 1e-9
assert abs(dist(P, O) - 1) < 1e-9 and abs(orient(X, A, Sp)) < 1e-9

ALT = ("A triangle ABC in its circumcircle Omega, with the midpoints S and S' of the two arcs BC. The altitude from A "
       "meets BS at D and Omega again at E. The circle omega through B, D and L meets Omega again at P. The points T "
       "and M lie on omega, and the tangent to omega at P meets BS at X on the bisector AS'.")


@figure("g24-pbf-imo2023", size=(3.6, 3.6), alt=ALT)
def imo2023(cv):
    Lw = Lines(cv)
    Om, om = (O, 1.0), W
    cv.circle(O, 1.0, color="ink", width=0.8)
    cv.circle(W[0], W[1], color="accent", width=0.8)
    Lw.seg(A, B, color="ink", width=0.8)
    Lw.seg(B, C, color="ink", width=0.8)
    Lw.seg(C, A, color="ink", width=0.8)
    Lw.seg(A, E, color="ink", width=0.6)
    Lw.seg(B, S, color="ink", width=0.6)
    Lw.seg(L, D, color="ink", width=0.6)
    Lw.seg(L, E, color="ink", width=0.6)
    Lw.seg(S, Sp, color="muted", width=0.5, dash="dotted")
    Lw.seg(L, S, color="muted", width=0.5, dash="dotted")
    Lw.seg(A, M, color="muted", width=0.5)
    Lw.seg(M, Sp, color="muted", width=0.5)
    Lw.seg(P, Sp, color="muted", width=0.5)
    Lw.span([P, X], color="accent", width=0.8, ext=0.25)
    Lw.span([A, X, Sp], color="accent", width=0.7, dash="dashed", ext=0.0)
    for Q, n in ((A, "A"), (B, "B"), (C, "C"), (S, "S"), (Sp, "S'"), (E, "E")):
        cv.point(Q, n, pos=Lw.free(Q, [Om]))
    for Q, n in ((P, "P"), (L, "L"), (D, "D"), (T, "T"), (M, "M")):
        cv.point(Q, n, pos=Lw.free(Q, [om]))
    cv.point(X, "X", color="accent", pos=Lw.free(X))
    cv.label(on_unit(20) * 1.1, "\\Omega")
    cv.label(W[0] + W[1] * pt(math.cos(2.3), math.sin(2.3)) * 1.15, "\\omega", color="accent")
