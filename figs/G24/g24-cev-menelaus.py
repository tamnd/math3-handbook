"""G24, Chapter 4, fig:cev-menelaus: Menelaus's theorem in two positions.

(a) a line crosses the sides CA and AB at E and F inside them, and meets the line BC at D beyond C; (b) a line below
the base misses the triangle and meets the three side lines outside the sides. The program computes D, E, F as
meeting points and asserts the product -1 of thm:cev-menelaus and the signs of the caption.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import centroid, line_meet, point_out, pt  # noqa: E402

from mhb.figlib import figure  # noqa: E402


def ratio(B, D, C):
    """The signed ratio BD/DC for three points of one line."""
    u = C - B
    return float((D - B) @ u) / float((C - D) @ u)


A, B, C = pt(1.3, 3.0), pt(0.0, 0.0), pt(4.2, 0.0)
CASES = []
for E0, F0 in ((C + 0.25 * (A - C), A + 0.35 * (B - A)), (C + 0.65 * (C - A), B + 0.25 * (B - A))):
    D = line_meet(E0, F0, B, C)
    E, F = line_meet(D, E0, C, A), line_meet(D, E0, A, B)
    rs = (ratio(B, D, C), ratio(C, E, A), ratio(A, F, B))
    assert np.isclose(np.prod(rs), -1.0)
    CASES.append(((D, E, F), rs))
assert [r > 0 for r in CASES[0][1]] == [False, True, True]
assert all(r < 0 for r in CASES[1][1])

ALT = ("Two panels with one triangle ABC, B and C on a horizontal base. (a) A line meets the side CA at E and the "
       "side AB at F, inside them, and meets the line BC at D beyond C; the base is extended to D by a dashed line. "
       "(b) A line below the base misses the triangle. It meets the line BC at D to the left of B, the line CA at E "
       "beyond C and the line AB at F beyond B; dashed lines extend the three sides to these points.")


def panel(c, pts, rs, pos, vpos):
    G = centroid(A, B, C)
    for (X, Y), T, r in zip(((B, C), (C, A), (A, B)), pts, rs):
        if r < 0:
            near = X if np.linalg.norm(T - X) < np.linalg.norm(T - Y) else Y
            c.segment(near, T, color="ink", width=0.8, dash="dashed")
    c.polygon([A, B, C], color="ink", width=1.1)
    u = pts[1] - pts[0]
    u = u / np.linalg.norm(u)
    s = sorted(pts, key=lambda X: float(X @ u))
    c.segment(s[0] - 0.4 * u, s[-1] + 0.4 * u, color="accent", width=1.0)
    point_out(c, A, "A", G)
    c.point(B, "B", pos=vpos[0])
    c.point(C, "C", pos=vpos[1])
    for X, n in zip(pts, "DEF"):
        c.point(X, n, pos=pos[n])


@figure("g24-cev-menelaus", size=(5.2, 2.3), panels=2, share=False, ratios=(1.0, 1.4), alt=ALT)
def menelaus(a, b):
    panel(a, *CASES[0], dict(D=-90, E=45, F=210), (-135, -90))
    a.caption = "two points inside the sides"
    panel(b, *CASES[1], dict(D=-120, E=-60, F=-100), (120, 60))
    b.caption = "no point inside the sides"
