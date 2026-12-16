"""G2, Chapter 8, fig:rpp-pappus. Pappus's theorem.

A1, A2, A3 lie on one line and B1, B2, B3 on another. The cross points X3 = A1B2 . A2B1, X2 = A1B3 . A3B1 and
X1 = A2B3 . A3B2 lie on one line. The program computes them by cross products and checks the determinant.
"""

import numpy as np

from mhb.figlib import figure

A = [np.array([x, 0.0]) for x in (0.0, 1.6, 3.6)]
B = [np.array([x, 1.6 + 0.12 * x]) for x in (0.3, 2.0, 3.3)]


def h(p):
    return np.array([p[0], p[1], 1.0])


def meet(p, q, r, s):
    v = np.cross(np.cross(h(p), h(q)), np.cross(h(r), h(s)))
    return v[:2] / v[2]


X = {(i, j): meet(A[i], B[j], A[j], B[i]) for i, j in ((0, 1), (0, 2), (1, 2))}
assert abs(np.linalg.det(np.array([h(v) for v in X.values()]))) < 1e-9

ALT = ("Two lines, a lower one with points A1, A2, A3 and an upper one with points B1, B2, B3. Segments join each "
       "A to the B points with other indices, forming a zigzag of crossing segments. The three crossing points "
       "lie on one line between the two given lines, drawn in colour.")


@figure("g2-rpp-pappus", size=(4.2, 2.2), alt=ALT)
def pappus(c):
    c.segment(A[0] - (0.4, 0), A[2] + (0.4, 0), color="muted", width=0.6)
    c.segment(B[0] - 0.4 * (B[1] - B[0]) / np.linalg.norm(B[1] - B[0]),
              B[2] + 0.4 * (B[2] - B[1]) / np.linalg.norm(B[2] - B[1]), color="muted", width=0.6)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        c.segment(A[i], B[j], color="series1", width=0.8)
        c.segment(A[j], B[i], color="series1", width=0.8)
    pts = list(X.values())
    xs = sorted(pts, key=lambda p: p[0])
    d = xs[-1] - xs[0]
    c.segment(xs[0] - 0.15 * d, xs[-1] + 0.15 * d, color="series2", width=1.2)
    for k in range(3):
        c.point(A[k], f"A_{k + 1}", pos="below")
        c.point(B[k], f"B_{k + 1}", pos="above")
    for p in pts:
        c.point(p, color="series2")
