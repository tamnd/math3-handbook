"""T8, Chapter 1, fig:dgeo-octahedron. A convex body K in the plane with its largest inscribed octahedron.

K is an octagon that is symmetric about 0. The determinant of two points is linear in each point, so its largest value
on K is attained at two vertices. The program finds them, and checks that E is in K, K in P and P in 2E.
"""

import math

from mhb.figlib import figure

H = [(2.0, 0.1), (1.5, 1.0), (0.5, 1.5), (-1.0, 1.25)]
K = H + [(-x, -y) for x, y in H]


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


assert all(det((K[i][0] - K[i - 1][0], K[i][1] - K[i - 1][1]),
               (K[(i + 1) % 8][0] - K[i][0], K[(i + 1) % 8][1] - K[i][1])) > 0 for i in range(8))
BIG = sorted(((det(p, q), p, q) for p in H for q in H if det(p, q) > 0), reverse=True)
assert BIG[0][0] > BIG[1][0] + 0.05
D, X1, X2 = BIG[0]


def at(s, t):
    return (s * X1[0] + t * X2[0], s * X1[1] + t * X2[1])


def coord(p):
    return det(p, X2) / D, det(X1, p) / D


P = [at(1, 1), at(-1, 1), at(-1, -1), at(1, -1)]
E = [at(math.cos(a * math.pi / 90) / math.sqrt(2), math.sin(a * math.pi / 90) / math.sqrt(2)) for a in range(181)]
assert all(max(map(abs, coord(p))) <= 1 + 1e-12 for p in K)
assert all(sum(map(abs, coord(p))) <= 1 + 1e-12 for p in E)
assert all(sum(t * t for t in coord(p)) <= 4 * 0.5 + 1e-12 for p in P)

ALT = ("A shaded octagon K with the center 0. A parallelogram inside it has its corners x1, x2, -x1 and -x2 on the "
       "boundary of K. A larger parallelogram P contains K and has these four points as the middles of its sides. "
       "A dashed ellipse E is inside the small parallelogram and touches its sides.")


@figure("t8-dgeo-octahedron", size=(3.3, 2.6), alt=ALT)
def plot(c):
    c.polygon(P, color="ink", width=0.8)
    c.region(K, color="accent", edge="accent", width=1.2)
    c.polygon([X1, X2, at(-1, 0), at(0, -1)], color="ink", width=0.8)
    c.curve(E, color="ink", width=0.7, dash="dashed")
    c.point((0, 0), color="ink", r=1.4)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=3)
    for p, s, w in ((X1, "x_1", "right"), (X2, "x_2", "above"), (at(-1, 0), "-x_1", "left"),
                    (at(0, -1), "-x_2", "below")):
        c.point(p, color="ink", r=2.0)
        c.label(p, s, pos=w, gap=3)
    c.label((-0.85, 0.9), "K", pos="center")
    c.label(P[0], "P", pos="above right", gap=2)
    c.label((-0.62, 0.05), "E", pos="center")
