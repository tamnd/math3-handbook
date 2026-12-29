"""G24, Chapter 6, fig:hmt-homothety: homotheties of a triangle, and two triangles with parallel sides.

(a) The images of a triangle ABC under the homotheties with the centre O and the factors 2 and -1/2. The program
asserts that O, A, A', A'' (and so on) are collinear, that A'B' = 2 AB and A''B'' = -AB/2 as vectors, and that the
three triangles have the same sense. (b) A triangle A'B'C' with B' - A' = k (B - A) and C' - A' = k (C - A) for
k = -0.6. The program finds O as the meeting point of AA' and BB', and asserts that CC' passes through O and that
O = (A' - kA) / (1 - k), as in thm:hmt-parallel-triangles.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import line_meet, orient, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def hom(O, k, X):
    return O + k * (X - O)


O = pt(0.0, 0.0)
A, B, C = pt(1.1, 0.95), pt(0.95, 0.35), pt(1.6, 0.5)
T1 = [hom(O, 2.0, X) for X in (A, B, C)]
T2 = [hom(O, -0.5, X) for X in (A, B, C)]
for X, X1, X2 in zip((A, B, C), T1, T2):
    assert abs(orient(O, X, X1)) < 1e-12 and abs(orient(O, X, X2)) < 1e-12
assert np.allclose(T1[1] - T1[0], 2.0 * (B - A)) and np.allclose(T2[1] - T2[0], -0.5 * (B - A))
assert orient(A, B, C) > 0 and orient(*T1) > 0 and orient(*T2) > 0

k = -0.6
P, Q, S = pt(0.0, 1.2), pt(-0.3, 0.0), pt(1.4, 0.2)
P1 = pt(2.6, 0.1)
Q1, S1 = P1 + k * (Q - P), P1 + k * (S - P)
O2 = line_meet(P, P1, Q, Q1)
assert abs(orient(S, S1, O2)) < 1e-12
assert np.allclose(O2, (P1 - k * P) / (1 - k))
for X, X1 in ((P, P1), (Q, Q1), (S, S1)):
    assert np.allclose(X1, hom(O2, k, X))

ALT = ("Two panels. (a) A point O and a small triangle ABC to its right. The triangle A'B'C', twice as far from O, "
       "has sides parallel to those of ABC and twice as long. The triangle A''B''C'' is on the other side of O, half as "
       "large and turned through half a turn. Dashed lines from O pass through each vertex and its two images. (b) "
       "A triangle ABC and a smaller triangle A'B'C' with parallel sides, turned through half a turn. The lines AA', "
       "BB' and CC' meet at one point O between them.")


@figure("g24-hmt-homothety", size=(5.3, 2.5), panels=2, share=False, ratios=(1.45, 1.0), alt=ALT)
def homothety(a, b):
    for X, X1, X2 in zip((A, B, C), T1, T2):
        a.segment(X2, X1, color="muted", width=0.5, dash="dashed")
    a.polygon([A, B, C], color="ink", width=1.0)
    a.polygon(T1, color="accent", width=1.0)
    a.polygon(T2, color="accent", width=1.0)
    a.point(O, "O", pos=-60)
    for X, n, p in zip((A, B, C), "ABC", (160, -110, -40)):
        a.point(X, n, pos=p)
    for X, n, p in zip(T1, ("A'", "B'", "C'"), (90, 150, 0)):
        a.point(X, n, pos=p)
    for X, n, p in zip(T2, ("A''", "B''", "C''"), (-90, 120, 180)):
        a.point(X, n, pos=p)
    a.caption = "the factors $2$ and $-\\tfrac12$"
    for X, X1 in ((P, P1), (Q, Q1), (S, S1)):
        b.segment(X, X1, color="muted", width=0.5, dash="dashed")
    b.polygon([P, Q, S], color="ink", width=1.0)
    b.polygon([P1, Q1, S1], color="accent", width=1.0)
    b.point(O2, "O", pos=-90)
    for X, n, p in zip((P, Q, S), "ABC", (90, 180, -90)):
        b.point(X, n, pos=p)
    for X, n, p in zip((P1, Q1, S1), ("A'", "B'", "C'"), (-90, 0, 90)):
        b.point(X, n, pos=p)
    b.caption = "parallel sides"
