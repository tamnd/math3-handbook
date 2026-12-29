"""G24, Chapter 8, fig:cxg-napoleon: the outer and the inner Napoleon triangles.

The triangle ABC runs counterclockwise. Left: x = -w^2 b - w c and so on give the equilateral triangles outside ABC,
and their centres P, Q, R (thm:cxg-napoleon (a)). Right: x' = -w b - w^2 c and so on give the triangles on the same
side as ABC, and their centres P', Q', R'. The program asserts that both triangles of centres are equilateral with
the centre G, that PQR runs counterclockwise and P'Q'R' clockwise, and that P'Q'R' is the smaller one.
"""

import cmath
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, dist, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W = cmath.exp(2j * cmath.pi / 3)


def z(P):
    return complex(P[0], P[1])


def p_(c):
    return pt(c.real, c.imag)


A, B, C = pt(-0.3, 1.2), pt(-1.4, 0.0), pt(2.2, 0.0)
assert orient(A, B, C) > 0
G = centroid(A, B, C)


def apexes(s, t):
    """The third vertices on BC, CA, AB of the triangles with x = -s b - t c."""
    a, b, c = z(A), z(B), z(C)
    return p_(-s * b - t * c), p_(-s * c - t * a), p_(-s * a - t * b)


def check(apx, outside):
    for (U, V, S), T in zip(((B, C, A), (C, A, B), (A, B, C)), apx):
        assert np.isclose(dist(U, T), dist(U, V)) and np.isclose(dist(V, T), dist(U, V))
        assert (orient(U, V, T) * orient(U, V, S) < 0) == outside
    cs = [centroid(U, T, V) for (U, V, _), T in zip(((B, C, A), (C, A, B), (A, B, C)), apx)]
    P, Q, R = cs
    assert np.isclose(dist(P, Q), dist(Q, R)) and np.isclose(dist(Q, R), dist(R, P))
    assert np.allclose(centroid(P, Q, R), G)
    return cs


OUT = apexes(W * W, W)
IN = apexes(W, W * W)
PQR = check(OUT, True)
PQR_IN = check(IN, False)
assert orient(*PQR) > 0 and orient(*PQR_IN) < 0
assert dist(PQR_IN[0], PQR_IN[1]) < dist(PQR[0], PQR[1])

ALT = ("Two panels with the same triangle ABC: A at the top, B at the lower left, C at the lower right. Left: an "
       "equilateral triangle stands outside ABC on each side, and a dashed equilateral triangle PQR joins their "
       "centres. Right: the three equilateral triangles are drawn on the same side of each side as ABC, so they "
       "overlap the triangle, and a smaller dashed equilateral triangle joins their centres P', Q', R'. A dot marks "
       "the centroid G in both panels.")


def panel(cv, apx, cs, primes):
    for (U, V, _), T in zip(((B, C, A), (C, A, B), (A, B, C)), apx):
        cv.polygon([U, T, V], color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.1)
    cv.polygon(cs, color="accent", width=1.0, dash="dashed")
    cv.point(A, "A", pos=90)
    cv.point(B, "B", pos=180)
    cv.point(C, "C", pos=0)
    cv.point(G, None if primes else "G", pos=30, r=1.3)
    for T, name in zip(cs, ("P", "Q", "R")):
        d = T - G
        lab = name + "'" if primes else name
        cv.point(T, lab, pos=float(np.degrees(np.arctan2(d[1], d[0]))), color="accent")


@figure("g24-cxg-napoleon", size=(5.3, 3.4), panels=2, alt=ALT)
def napoleon(left, right):
    panel(left, OUT, PQR, False)
    left.caption = "outside"
    panel(right, IN, PQR_IN, True)
    right.caption = "on the inner sides"
