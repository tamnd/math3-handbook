"""G24, Chapter 4, fig:cev-areas: the ratio of a cevian as a ratio of signed areas.

Panel (a): P inside the triangle ABC; the line AP meets BC at D between B and C. Panel (b): P outside; the line AP meets
BC at D beyond C. The triangles PAB and PCA are shaded in two colours. The program computes D as a meeting point and
asserts the equation BD/DC = [PAB]/[PCA] of lem:cev-area-ratio, the signs, and the positions that the caption states.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, line_meet, orient, point_out, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def sarea(X, Y, Z):
    return 0.5 * orient(X, Y, Z)


def ratio(B, D, C):
    """The signed ratio BD/DC for three points of one line."""
    u = C - B
    return float((D - B) @ u) / float((C - D) @ u)


A, B, C = pt(1.3, 3.0), pt(0.0, 0.0), pt(4.2, 0.0)
P1 = pt(1.9, 1.15)
P2 = pt(4.25, 1.05)
D1 = line_meet(A, P1, B, C)
D2 = line_meet(A, P2, B, C)
for P, D in ((P1, D1), (P2, D2)):
    assert np.isclose(ratio(B, D, C), sarea(P, A, B) / sarea(P, C, A))
assert sarea(P1, A, B) > 0 and sarea(P1, C, A) > 0  # both counterclockwise
assert sarea(P2, A, B) * sarea(P2, C, A) < 0  # opposite senses
assert 0 < ratio(B, D1, C) and ratio(B, D2, C) < -1  # D1 inside BC, C between B and D2
assert all(orient(X, Y, P1) * orient(X, Y, Z) > 0 for X, Y, Z in ((A, B, C), (B, C, A), (C, A, B)))
assert orient(C, A, P2) * orient(C, A, B) < 0  # P2 is outside, across the line CA

ALT = ("Two panels with the same triangle ABC, B and C on a horizontal base. (a) A point P inside the triangle. The "
       "line from A through P meets the side BC at D between B and C. The triangle PAB is shaded in one colour and "
       "the triangle PCA in another. (b) A point P outside the triangle, across the side CA. The line AP meets the "
       "line BC at D beyond C, and the base is extended to D. The triangles PAB and PCA are shaded in the same two "
       "colours.")


def panel(c, P, D):
    G = centroid(A, B, C)
    c.region([P, A, B], color="series1")
    c.region([P, C, A], color="series2")
    if np.linalg.norm(D - C) > 1e-9 and (D - C) @ (C - B) > 0:
        c.segment(C, D, color="ink", width=0.8, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    c.segment(A, D, color="ink", width=0.8)
    c.segment(P, B, color="muted", width=0.6)
    c.segment(P, C, color="muted", width=0.6)
    point_out(c, A, "A", G)
    point_out(c, B, "B", G)
    c.point(C, "C", pos=-90)
    c.point(D, "D", pos=-90)
    c.point(P, "P", pos=10 if P is P1 else 0)


@figure("g24-cev-areas", size=(5.2, 2.2), panels=2, alt=ALT)
def areas(a, b):
    panel(a, P1, D1)
    a.caption = "$P$ inside"
    panel(b, P2, D2)
    b.caption = "$P$ outside"
