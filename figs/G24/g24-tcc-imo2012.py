"""G24, Chapter 5, fig:tcc-imo2012: the figure of IMO 2012, Problem 1.

The program takes the excentre J opposite A and the points of contact M, K, L of the excircle with BC, AB, AC. It
computes F on LM and BJ, G on KM and CJ, and the points S and T where AF and AG meet BC. It asserts that AF is
perpendicular to BJ and AG to CJ, that |BS| = |AB| and |CT| = |AC| with S and T beyond B and C, that M is the
midpoint of ST, and that F and G differ from L, K and J.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dist, excircle, foot, line_meet, right_mark, triangle_from_sides  # noqa: E402

from mhb.figlib import figure  # noqa: E402

a, b, c = 4.0, 4.8, 3.6
A, B, C = triangle_from_sides(a, b, c)
s = (a + b + c) / 2
J, rho = excircle(A, B, C)
M, K, L = foot(J, B, C), foot(J, A, B), foot(J, A, C)
F, G = line_meet(L, M, B, J), line_meet(K, M, C, J)
S, T = line_meet(A, F, B, C), line_meet(A, G, B, C)
assert abs(float((F - A) @ (J - B))) < 1e-9 and abs(float((G - A) @ (J - C))) < 1e-9
assert np.isclose(dist(B, S), c) and np.isclose(dist(C, T), b)
assert float((S - B) @ (C - B)) < 0 and float((T - C) @ (B - C)) < 0
assert np.allclose((S + T) / 2, M) and np.isclose(dist(S, M), s)
for X in (F, G):
    for Y in (L, K, J, A):
        assert dist(X, Y) > 0.3

ALT = ("A triangle ABC and its excircle opposite A, with the centre J. The excircle touches BC at M and the "
       "extensions of AB and AC at K and L. The line LM meets BJ at F, and KM meets CJ at G. The lines AF and AG "
       "are perpendicular to BJ and CJ and meet the line BC at S and T, on either side of M.")


def span(cv, pts, color="muted", width=0.6, extra=0.08):
    u = pts[1] - pts[0]
    ts = [float((P - pts[0]) @ u) / float(u @ u) for P in pts]
    lo, hi = min(ts), max(ts)
    cv.segment(pts[0] + (lo - extra) * u, pts[0] + (hi + extra) * u, color=color, width=width)


@figure("g24-tcc-imo2012", size=(3.2, 3.0), alt=ALT)
def imo2012(cv):
    cv.circle(J, rho, color="accent", width=0.8)
    span(cv, [S, T, B, C], color="ink", width=0.7)
    cv.segment(A, K, color="ink", width=0.7)
    cv.segment(A, L, color="ink", width=0.7)
    cv.polygon([A, B, C], color="ink", width=1.0)
    span(cv, [L, M, F])
    span(cv, [K, M, G])
    span(cv, [B, J, F])
    span(cv, [C, J, G])
    cv.segment(A, S, color="accent", width=0.8)
    cv.segment(A, T, color="accent", width=0.8)
    right_mark(cv, F, A, J)
    right_mark(cv, G, A, J)
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=230)
    cv.point(C, "C", pos=30)
    cv.point(J, "J", pos=-90)
    cv.point(M, "M", pos=-90)
    cv.point(K, "K", pos=180)
    cv.point(L, "L", pos=0)
    cv.point(F, "F", pos=180)
    cv.point(G, "G", pos=50)
    cv.point(S, "S", pos=90)
    cv.point(T, "T", pos=90)
