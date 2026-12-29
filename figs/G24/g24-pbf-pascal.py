"""G24, Chapter 12, fig:pbf-pascal: the proof of Pascal's theorem with two pencils.

Six points of the unit circle at the angles 309, 114, 26, 216, 82 and 355 degrees, named A to F along the path. The
program computes X, Y, Z (opposite sides), U = AB.CD and V = BC.FA, and asserts: the lines DA, DB, DC, DE meet AB at
A, B, U, X; the lines ZA, ZB, ZU, ZX meet BC at V, B, C, Y; the two cross ratios (A, B; U, X) and (V, B; C, Y) are
equal; and X, Y, Z are collinear.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, line_meet, orient, pt  # noqa: E402
from g24pbf import Lines  # noqa: E402

from mhb.figlib import figure  # noqa: E402

ANG = [309, 114, 26, 216, 82, 355]
A, B, C, D, E, F = [pt(np.cos(np.radians(t)), np.sin(np.radians(t))) for t in ANG]
X, Y, Z = line_meet(A, B, D, E), line_meet(B, C, E, F), line_meet(C, D, F, A)
U, V = line_meet(A, B, C, D), line_meet(B, C, F, A)


def coord(P, O, Q):
    u = (Q - O) / dist(Q, O)
    return float(np.dot(P - O, u))


def cr(P, Q, R, S, O, W):
    p, q, r, s = (coord(T, O, W) for T in (P, Q, R, S))
    return (r - p) * (s - q) / ((r - q) * (s - p))


assert abs(orient(X, Y, Z)) < 1e-9
assert abs(cr(A, B, U, X, A, B) - cr(V, B, C, Y, B, C)) < 1e-9
assert np.allclose(line_meet(Z, A, B, C), V) and np.allclose(line_meet(Z, X, B, C), Y)
assert min(dist(P, Q) for P, Q in ((X, Y), (Y, Z), (Z, X), (U, X), (V, Y), (U, Z), (V, Z))) > 0.4

ALT = ("A circle with six points A to F on it, joined by a closed path that crosses itself. The line AB carries the "
       "points U and X, and the line BC carries V and Y. Thin lines join D to A and to B. A dashed line through Z, X "
       "and Y, and a thin line from Z to B, form the pencil at Z.")


@figure("g24-pbf-pascal", size=(3.3, 3.3), alt=ALT)
def pascal(cv):
    L = Lines(cv)
    span = L.span
    cv.circle(pt(0, 0), 1.0, color="ink", width=0.8)
    span([A, B, U, X], circles=[(pt(0, 0), 1.0)])
    span([B, C, V, Y], circles=[(pt(0, 0), 1.0)])
    span([C, D, U, Z], circles=[(pt(0, 0), 1.0)])
    span([D, E, X], circles=[(pt(0, 0), 1.0)])
    span([E, F, Y], circles=[(pt(0, 0), 1.0)])
    span([F, A, V, Z], circles=[(pt(0, 0), 1.0)])
    span([D, A], color="muted", dash="dashed", ext=0)
    span([D, B], color="muted", dash="dashed", ext=0)
    span([Z, B], color="accent", width=0.6, circles=[(pt(0, 0), 1.0)])
    span([Z, X, Y], color="accent", width=0.8, ext=0.25, dash="dashed")
    H = [A, B, C, D, E, F]
    for i in range(6):
        L.seg(H[i], H[(i + 1) % 6], color="ink", width=0.9)
    for P, n in zip(H, "ABCDEF"):
        cv.point(P, n, pos=L.free(P, [(pt(0, 0), 1.0)]))
    for P, n in ((U, "U"), (V, "V")):
        cv.point(P, n, pos=L.free(P))
    for P, n in ((X, "X"), (Y, "Y"), (Z, "Z")):
        cv.point(P, n, color="accent", pos=L.free(P))
