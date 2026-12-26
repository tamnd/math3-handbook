"""C7, Chapter 2, fig:pldy-integer-hull. A polytope in the plane and its integer hull.

P is x >= 0, -x1 + 2 x2 <= 3, 2 x1 + x2 <= 7. The program finds its corners in exact arithmetic, lists the ten
integer points, computes their convex hull with Andrew's monotone chain, and checks the six facets of the hull."""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import figure, tint

P = [((-1, 0), 0), ((0, -1), 0), ((-1, 2), 3), ((2, 1), 7)]
HULL = P[:2] + [((-1, 1), 1), ((0, 1), 2), ((1, 1), 4), ((1, 0), 3)]


def inside(rows, x):
    return all(a[0] * x[0] + a[1] * x[1] <= b for a, b in rows)


def corners(rows):
    out = set()
    for (a, p), (b, q) in combinations(rows, 2):
        d = a[0] * b[1] - a[1] * b[0]
        if d:
            x = (F(p * b[1] - q * a[1], d), F(a[0] * q - b[0] * p, d))
            if inside(rows, x):
                out.add(x)
    return out


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def chain(pts):
    h = []
    for p in pts:
        while len(h) > 1 and cross(h[-2], h[-1], p) <= 0:
            h.pop()
        h.append(p)
    return h[:-1]


VP = [(0, 0), (F(7, 2), 0), (F(11, 5), F(13, 5)), (0, F(3, 2))]
assert corners(P) == set(VP)
Z = sorted((i, j) for i in range(-1, 9) for j in range(-1, 9) if inside(P, (i, j)))
assert len(Z) == 10
VI = chain(Z) + chain(Z[::-1])
assert VI == [(0, 0), (3, 0), (3, 1), (2, 2), (1, 2), (0, 1)]
assert corners(HULL) == set(VI)
assert all(sum(a[0] * x + a[1] * y == b for x, y in VI) == 2 for a, b in HULL)

ALT = ("A light polygon with a dashed border and the corners (0, 0), (0, 3/2), (11/5, 13/5), (7/2, 0). Inside it a "
       "dark polygon with a solid border and six filled corners (0, 0), (0, 1), (1, 2), (2, 2), (3, 1), (3, 0). "
       "Hollow dots mark the four other integer points of the polygon.")


@figure("c7-pldy-integer-hull", size=(3.9, 2.9), alt=ALT)
def integer_hull(c):
    c.view(-0.5, 4.4, -0.45, 3.1)
    c.axes(0, 4.1, 0, 2.95, xlabel="x_1", ylabel="x_2", xticks=[1, 2, 3], yticks=[1, 2])
    c.polygon([(float(x), float(y)) for x, y in VP], fill=tint("accent", 0.9), color=None)
    c.polygon(VI, fill=tint("accent", 0.65), color="ink", width=1.2)
    for i in range(4):
        p, q = VP[i], VP[(i + 1) % 4]
        c.segment((float(p[0]), float(p[1])), (float(q[0]), float(q[1])), color="ink", width=0.9, dash="dashed")
    for z in Z:
        c.point(z, color="ink", hollow=z not in VI)
    c.label((2.24, 2.64), r"(\frac{11}{5}, \frac{13}{5})", pos="right", size="footnotesize")
    c.label((3.5, 0.06), r"(\frac{7}{2}, 0)", pos="above right", size="footnotesize")
    c.label((0, 1.5), r"(0, \frac{3}{2})", pos="above right", size="footnotesize")
    c.label((1.35, 1.0), "P_I", pos="center", size="footnotesize")
