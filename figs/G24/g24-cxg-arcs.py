"""G24, Chapter 8, fig:cxg-arcs: the midpoints of the arcs and the incentre.

A, B, C on the unit circle. The program finds the midpoints K, L, M of the arcs AB, BC, CA away from C, A, B from
their definition (on the perpendicular bisector, on the far side of the chord). It asserts that exactly two triples
of square roots u, v, w give k = -uv, l = -vw, m = -wu (lem:cxg-square-roots), that -(uv + vw + wu) is the incentre
(thm:cxg-incentre), and that AL, BM, CK are perpendicular to KM, LK, ML, so they are the altitudes of KLM.
"""

import cmath
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import incircle, on_circle, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def z(P):
    return complex(P[0], P[1])


def p_(c):
    return pt(c.real, c.imag)


G = (pt(0.0, 0.0), 1.0)
A, B, C = on_circle(G, 100), on_circle(G, 215), on_circle(G, 330)


def arc_mid(P, Q, away):
    s = z(P) + z(Q)
    for m in (s / abs(s), -s / abs(s)):
        if orient(P, Q, p_(m)) * orient(P, Q, away) < 0:
            return m
    raise AssertionError("no midpoint")


k, l, m = arc_mid(A, B, C), arc_mid(B, C, A), arc_mid(C, A, B)
a, b, c = z(A), z(B), z(C)
roots = [(s1 * cmath.sqrt(a), s2 * cmath.sqrt(b), s3 * cmath.sqrt(c)) for s1, s2, s3 in itertools.product((1, -1), repeat=3)]
good = [(u, v, w) for u, v, w in roots if abs(-u * v - k) + abs(-v * w - l) + abs(-w * u - m) < 1e-12]
assert len(good) == 2
u, v, w = good[0]
I = p_(-(u * v + v * w + w * u))
assert np.allclose(I, incircle(A, B, C)[0])
K, L, M = p_(k), p_(l), p_(m)
for V, F, P, Q in ((A, L, K, M), (B, M, L, K), (C, K, M, L)):
    assert abs(float((F - V) @ (Q - P))) < 1e-12

ALT = ("The unit circle with a triangle ABC: A at the top, B at the lower left, C at the lower right. The points K, "
       "L and M are the midpoints of the arcs AB, BC and CA that do not contain the third vertex: K on the left, L at "
       "the bottom, M on the right. The segments AL, BM and CK meet at the incentre I. A dashed triangle KLM is "
       "drawn; its altitudes lie on AL, BM and CK.")


@figure("g24-cxg-arcs", size=(3.0, 3.0), alt=ALT)
def arcs(cv):
    cv.circle(*G, color="ink", width=0.8)
    cv.polygon([K, L, M], color="accent", width=0.9, dash="dashed")
    for V, F in ((A, L), (B, M), (C, K)):
        cv.segment(V, F, color="muted", width=0.6)
    cv.polygon([A, B, C], color="ink", width=1.1)
    for P, name in ((A, "A"), (B, "B"), (C, "C"), (K, "K"), (L, "L"), (M, "M")):
        cv.point(P, name, pos=float(np.degrees(np.arctan2(P[1], P[0]))))
    cv.point(I, "I", pos=-58, color="accent")
