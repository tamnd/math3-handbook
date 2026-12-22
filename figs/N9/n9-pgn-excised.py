"""N9, Chapter 4, fig:pgn-excised. A region with a small ball around x removed, and the outward normals.

The normals of the outer boundary are computed from the parametrization. On the small circle the outward normal of the
remaining set points to x. The program checks that the small ball lies in the region and that the normals are units.
"""

import math

from mhb.figlib import WIDE, figure


def outer(a):
    r = 1 + 0.10 * math.cos(2 * a + 0.5) + 0.07 * math.sin(3 * a)
    return (1.75 * r * math.cos(a), 1.1 * r * math.sin(a))


def normal(a):
    h = 1e-5
    p, q = outer(a - h), outer(a + h)
    d = math.dist(p, q)
    return ((q[1] - p[1]) / d, -(q[0] - p[0]) / d)


BLOB = [outer(2 * math.pi * i / 240) for i in range(241)]
X, EPS = (0.35, 0.1), 0.42
assert min(math.dist(X, p) for p in BLOB) > EPS + 0.2
for t in (0.3, 2.0, 4.0):
    n, p = normal(t), outer(t)
    assert abs(math.hypot(*n) - 1) < 1e-12 and n[0] * p[0] + n[1] * p[1] > 0

ALT = ("A region with a smooth curved boundary. A small disc of radius epsilon around the point x is removed. Arrows "
       "on the outer boundary point out of the region, and arrows on the small circle point toward x.")


@figure("n9-pgn-excised", size=(WIDE * 0.75, 2.2), aspect="equal", alt=ALT)
def draw(c):
    c.region(BLOB, color="accent")
    hole = [(X[0] + EPS * math.cos(2 * math.pi * i / 90), X[1] + EPS * math.sin(2 * math.pi * i / 90))
            for i in range(91)]
    c.path(hole, color=None, fill="white")
    c.path(BLOB, color="accent", width=1.2)
    c.path(hole, color="accent", width=1.0)
    for t in (0.7, 2.2, 3.7, 5.2):
        p, n = outer(t), normal(t)
        c.arrow(p, (p[0] + 0.36 * n[0], p[1] + 0.36 * n[1]), color="ink", width=0.8)
    p, n = outer(0.7), normal(0.7)
    c.label((p[0] + 0.36 * n[0], p[1] + 0.36 * n[1]), r"\nu", pos="right", size="footnotesize", gap=3)
    for d in (45, 135, 225):
        e = (math.cos(math.radians(d)), math.sin(math.radians(d)))
        c.arrow((X[0] + EPS * e[0], X[1] + EPS * e[1]), (X[0] + 0.45 * EPS * e[0], X[1] + 0.45 * EPS * e[1]),
                color="ink", width=0.8)
    c.point(X, color="ink")
    c.label(X, "x", pos="below", size="footnotesize", gap=3)
    c.segment(X, (X[0] + EPS, X[1]), color="muted", width=0.7)
    c.label((X[0] + EPS, X[1]), r"\varepsilon", pos="right", size="footnotesize", gap=3)
    c.label((-0.85, 0.05), r"U \setminus \bar B(x, \varepsilon)", pos="center", size="footnotesize")
