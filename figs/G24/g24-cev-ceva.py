"""G24, Chapter 4, fig:cev-ceva: Ceva's theorem in three positions.

(a) the cevians meet at P inside ABC, and the feet are inside the sides; (b) they meet at P across the side BC, and E,
F are outside the sides; (c) three parallel cevians, with BD/DC = -2, so that C is the midpoint of BD and of AE and F
is the midpoint of AB. The program computes the feet as meeting points and asserts the product 1 of
thm:cev-ceva, the signs that the text states, and the parallels.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, line_meet, midpoint, orient, point_out, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def ratio(B, D, C):
    """The signed ratio BD/DC for three points of one line."""
    u = C - B
    return float((D - B) @ u) / float((C - D) @ u)


def ratios(A, B, C, D, E, F):
    return ratio(B, D, C), ratio(C, E, A), ratio(A, F, B)


A, B, C = pt(1.3, 3.0), pt(0.0, 0.0), pt(4.2, 0.0)
FEET = []
for P in (pt(1.9, 1.1), pt(2.4, -0.55)):
    FEET.append((line_meet(A, P, B, C), line_meet(B, P, C, A), line_meet(C, P, A, B), P))
D3, E3, F3 = 2 * C - B, 2 * C - A, midpoint(A, B)
FEET.append((D3, E3, F3, None))
for D, E, F, P in FEET:
    assert np.isclose(np.prod(ratios(A, B, C, D, E, F)), 1.0)
assert all(r > 0 for r in ratios(A, B, C, *FEET[0][:3]))
r2 = ratios(A, B, C, *FEET[1][:3])
assert r2[0] > 0 and r2[1] < 0 and r2[2] < 0  # the signs +, -, - of the text
assert orient(B, C, FEET[1][3]) * orient(B, C, A) < 0  # P across BC
for U, V in ((B, E3), (C, F3)):
    assert abs(orient(A, D3, A + (V - U))) < 1e-9  # AD, BE, CF parallel
assert np.isclose(ratio(B, D3, C), -2.0)

ALT = ("Three panels with one triangle ABC, B and C on a horizontal base. (a) Three cevians AD, BE and CF meet at a "
       "point P inside the triangle; D, E and F are inside the sides. (b) The cevians meet at a point P below the "
       "base BC. D is inside BC, but E lies on the line CA beyond C and F on the line AB beyond B; dashed lines extend "
       "the sides to them. (c) Three parallel cevians: D on the line BC beyond C, E on the line CA beyond C, and F "
       "the midpoint of AB.")


def span(c, pts, color, width, margin=0.0):
    """The segment of one line that covers the points, longer by `margin` at each end."""
    u = pts[1] - pts[0]
    u = u / np.linalg.norm(u)
    s = sorted(pts, key=lambda X: float(X @ u))
    c.segment(s[0] - margin * u, s[-1] + margin * u, color=color, width=width)


def panel(c, D, E, F, P, margin, pos):
    G = centroid(A, B, C)
    for X, Y, T in ((B, C, D), (C, A, E), (A, B, F)):
        if ratio(X, T, Y) < 0:
            near = X if np.linalg.norm(T - X) < np.linalg.norm(T - Y) else Y
            c.segment(near, T, color="ink", width=0.8, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    for V, T in ((A, D), (B, E), (C, F)):
        span(c, [V, T] + ([P] if P is not None else []), "accent", 0.8, margin)
    point_out(c, A, "A", G)
    for X, n in ((B, "B"), (C, "C"), (D, "D"), (E, "E"), (F, "F"), (P, "P")):
        if X is not None:
            c.point(X, n, pos=pos[n])


@figure("g24-cev-ceva", size=(5.35, 2.4), panels=3, share=False, ratios=(1.0, 1.25, 1.45), alt=ALT)
def ceva(a, b, c):
    panel(a, *FEET[0], 0.0, dict(B=-135, C=-45, D=-90, E=30, F=150, P=68))
    a.caption = "meeting inside"
    panel(b, *FEET[1], 0.0, dict(B=170, C=10, D=60, E=0, F=180, P=-90))
    b.caption = "meeting outside"
    panel(c, *FEET[2], 0.5, dict(B=-100, C=70, D=-90, E=40, F=212, P=0))
    c.caption = "parallel"
