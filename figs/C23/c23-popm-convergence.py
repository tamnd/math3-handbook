"""C23, Chapter 3, fig:popm-convergence. The age distributions n(t)/sum n(t) of the changed beetle of
eq:popm-beetle-two on the triangle of the distributions of three classes, from the corner of class 3 (whose path
visits the other two corners next), from the center and from the middle of the side of classes 2 and 3, for
t = 0, ..., 30. All paths tend to w = (0.6444, 0.2765, 0.0791).

The program checks w by the power method and that each path ends within 0.01 of w.
"""

import math

from mhb.figlib import figure

A = ((0, 1, 6), (0.5, 0, 0), (0, 1 / 3, 0))
CORNER = ((0.0, 0.0), (1.0, 0.0), (0.5, math.sqrt(3) / 2))


def mul(n):
    return tuple(sum(A[i][j] * n[j] for j in range(3)) for i in range(3))


def plane(p):
    return (sum(p[i] * CORNER[i][0] for i in range(3)), sum(p[i] * CORNER[i][1] for i in range(3)))


def path(n0):
    n, out = n0, []
    for _ in range(31):
        s = sum(n)
        out.append(tuple(x / s for x in n))
        n = mul(n)
    return out


n = (1.0, 1.0, 1.0)
for _ in range(500):
    n = mul(n)
    n = tuple(x / sum(n) for x in n)
W = n
assert max(abs(x - y) for x, y in zip(W, (0.6444, 0.2765, 0.0791))) < 5e-5
STARTS = ((0, 0, 1.0), (1.0, 1.0, 1.0), (0, 1.0, 1.0))
PATHS = [path(s) for s in STARTS]
assert PATHS[0][1] == (1.0, 0.0, 0.0) and PATHS[0][2] == (0.0, 1.0, 0.0)
for p in PATHS:
    assert max(abs(x - y) for x, y in zip(p[-1], W)) < 0.01

ALT = ("An equilateral triangle whose corners stand for all members in class 1 (lower left), class 2 (lower "
       "right) and class 3 (top). One broken path starts at the top corner and visits the "
       "other two corners; two more start at the center and at the middle of the right side. They jump "
       "between the sides at first, then turn around a black dot near the lower left, at the stable distribution "
       "w, and end at it.")
COLS = ("series1", "series2", "series3")


@figure("c23-popm-convergence", size=(0.7 * 5.3, 3.0), aspect="equal", alt=ALT)
def convergence(c):
    c.polygon(list(CORNER), color="muted")
    for k, pos in ((0, "below left"), (1, "below right"), (2, "above")):
        c.text(CORNER[k], "class %d" % (k + 1), pos=pos, size="footnotesize")
    for p, col in zip(PATHS, COLS):
        pts = [plane(x) for x in p]
        c.polyline(pts, color=col, width=0.5)
        for q in pts:
            c.point(q, r=1.0, color=col)
    c.point(plane(W), label="w", pos="below right", r=2.2, halo=True, gap=6)
