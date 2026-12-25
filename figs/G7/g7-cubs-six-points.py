"""G7, Chapter 11, fig:cubs-six-points. Six points with their 15 lines and 6 conics.

The points are the corners of a regular pentagon and its centre. The program computes the six conics and checks that no
three points are on a line and that no conic contains all six points.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

P = [np.array([np.sin(t), np.cos(t)]) for t in 2 * np.pi * np.arange(5) / 5] + [np.zeros(2)]
for a, b, c in itertools.combinations(P, 3):
    assert abs(np.linalg.det([b - a, c - a])) > 0.1
mono = lambda p: np.array([p[0] ** 2, p[0] * p[1], p[1] ** 2, p[0], p[1], 1.0])
CONICS = []
for j in range(6):
    five = [mono(P[i]) for i in range(6) if i != j]
    s, V = np.linalg.svd(five)[1:]
    assert s[-1] > 1e-3 and abs(V[5] @ mono(P[j])) > 1e-2
    CONICS.append(V[5])
W = 1.75


def branches(q, base):
    """The conic q as pieces in the window: the lines through the point base of the conic meet it once more."""
    A = np.array([[q[0], q[1] / 2], [q[1] / 2, q[2]]])
    g = 2 * A @ base + q[3:5]
    out, now = [], []
    for t in np.linspace(0, np.pi, 1441):
        v = np.array([np.cos(t), np.sin(t)])
        h = v @ A @ v
        p = base - (g @ v) / h * v if abs(h) > 1e-9 else np.array([99.0, 99.0])
        if abs(p).max() < W * 1.15:
            assert abs(q @ mono(p)) < 1e-6
            now.append(p)
        else:
            out, now = out + [now], []
    return [b[::3] + b[-1:] for b in out + [now] if len(b) > 2]


ALT = ("Two pictures of the same six points, the corners of a regular pentagon and its centre. Left all fifteen lines "
       "through two of the points. Right a circle through the corners and five hyperbolas through the centre and four "
       "corners.")


@figure("g7-cubs-six-points", size=(FULL, 2.75), panels=2, alt=ALT)
def six_points(cvs):
    left, right = cvs
    for cv in cvs:
        cv.view(-W, W, -W, W)
    for a, b in itertools.combinations(P, 2):
        left.line(a, b, color="ink", width=0.7)
    for j, q in enumerate(CONICS):
        for piece in branches(q, P[0] if j != 0 else P[1]):
            right.path(piece, color="ink", width=0.8)
    for cv, n in zip(cvs, ("15 lines", "6 conics")):
        for p in P:
            cv.point(p, color="accent", r=2.6)
        cv.caption = n
