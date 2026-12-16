"""G2, Chapter 9, fig:pmap-pascal. Pascal's line.

Six points A, ..., F lie on an ellipse. The opposite sides AB and DE, BC and EF, CD and FA of the hexagon ABCDEF meet at
X, Y, Z. The program computes the three points by cross products and checks that they lie on one line
(thm:pmap-pascal).
"""

import numpy as np

from mhb.figlib import figure

AX, BX = 1.6, 1.0
ANG = (34, 120, 233, 257, 304, 340)
ORDER = (0, 2, 4, 5, 3, 1)
PTS = [np.array([AX * np.cos(np.radians(ANG[i])), BX * np.sin(np.radians(ANG[i]))]) for i in ORDER]


def h(p):
    return np.array([p[0], p[1], 1.0])


def meet(p, q, r, s):
    v = np.cross(np.cross(h(p), h(q)), np.cross(h(r), h(s)))
    return v[:2] / v[2]


A, B, C, D, E, F = PTS
X, Y, Z = meet(A, B, D, E), meet(B, C, E, F), meet(C, D, F, A)
assert abs(np.linalg.det(np.array([h(X), h(Y), h(Z)]))) < 1e-9

ALT = ("An ellipse with six points A to F on it. The six sides of the self-crossing hexagon ABCDEF are drawn and "
       "extended. The pairs of opposite sides meet at three points X, Y, Z, two of them outside the ellipse, and a "
       "line in colour passes through all three.")


def extend(c, p, q, r):
    """The segment pq extended to reach the point r on its line."""
    t = [0.0, 1.0, np.dot(r - p, q - p) / np.dot(q - p, q - p)]
    a, b = min(t), max(t)
    c.segment(p + a * (q - p), p + b * (q - p), width=0.6)


@figure("g2-pmap-pascal", size=(4.4, 2.6), alt=ALT)
def pascal(c):
    t = np.linspace(0, 2 * np.pi, 200)
    c.curve(np.stack([AX * np.cos(t), BX * np.sin(t)], axis=1), color="muted", width=0.8)
    for p, q, r in ((A, B, X), (D, E, X), (B, C, Y), (E, F, Y), (C, D, Z), (F, A, Z)):
        extend(c, p, q, r)
    ends = sorted([X, Y, Z], key=lambda p: p[0])
    d = ends[-1] - ends[0]
    c.segment(ends[0] - 0.08 * d, ends[-1] + 0.08 * d, color="accent", width=1.2)
    for p, n in zip(PTS, "ABCDEF"):
        c.point(p, n)
    for p, n, pos in ((X, "X", "above left"), (Y, "Y", "above left"), (Z, "Z", "below right")):
        c.point(p, n, pos=pos, color="accent")
