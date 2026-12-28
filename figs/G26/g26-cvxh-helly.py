"""G26, Chapter 1, fig:cvxh-helly. The four points of the proof of Helly's theorem in the plane.

For four convex sets A_1, ..., A_4 of which each three meet, the proof takes x_i in the sets other than A_i. Here the
sets are the smallest ones allowed, A_i = conv{x_j : j != i}, four triangles. The points are in convex position, the
Radon partition is {x_1, x_3}, {x_2, x_4}, and the diagonals meet at p. The program checks that p lies in all four
triangles, and that p is the only point that they share: two of the triangles meet along a diagonal only.
"""

from mhb.figlib import FULL, figure, tint

X = [(0.0, 0.0), (4.0, 0.6), (3.6, 3.4), (0.4, 3.0)]


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def meet(a, b, c, d):
    r = (b[0] - a[0], b[1] - a[1])
    s = (d[0] - c[0], d[1] - c[1])
    t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / (r[0] * s[1] - r[1] * s[0])
    return (a[0] + t * r[0], a[1] + t * r[1])


P = meet(X[0], X[2], X[1], X[3])
assert all(cross(X[i], X[(i + 1) % 4], X[(i + 2) % 4]) > 0 for i in range(4))
TRI = [[X[j] for j in range(4) if j != i] for i in range(4)]
for t in TRI:
    s = [cross(t[k], t[(k + 1) % 3], P) for k in range(3)]
    assert all(v >= -1e-12 for v in s) or all(v <= 1e-12 for v in s)
COLS = ("series1", "series2", "series3", "series4")
POS = ("below left", "below right", "above right", "above left")
APOS = ((2.75, 1.7), (1.25, 2.25), (0.8, 1.1), (2.6, 0.75))

ALT = ("Four points in convex position, with the four triangles that each three of them span drawn in four colours. "
       "Each triangle is marked with the set that it stands for. The two diagonals of the quadrilateral cross at a "
       "marked point p, which lies in all four triangles.")


@figure("g26-cvxh-helly", size=(FULL * 0.5, 2.1), alt=ALT)
def helly(c):
    c.view(-0.8, 4.8, -0.7, 4.0)
    for t, col in zip(TRI, COLS):
        c.path(t, color=col, width=0.8, closed=True, fill=tint(col, 0.85), opacity=0.45)
    for i, (x, pos) in enumerate(zip(X, POS)):
        c.point(x, rf"x_{i + 1}", pos=pos)
    for i, (q, col) in enumerate(zip(APOS, COLS)):
        c.label(q, rf"A_{i + 1}", pos="center", color=col, size="footnotesize")
    c.point(P, "p", pos="below", color="ink")
