"""C7, Chapter 7, fig:tuni-hull. The polygon of a program in the plane, its whole points and their hull.

P is x, y >= 0, x + y <= 6, 5x + 9y <= 45. The program finds the corners in exact arithmetic, the 25 whole points and
their hull, and checks the best values 165/4 and 40 of 5x + 8y."""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import figure, tint

ROWS = [((-1, 0), 0), ((0, -1), 0), ((1, 1), 6), ((5, 9), 45)]


def corners(rows):
    out = set()
    for (a, p), (b, q) in combinations(rows, 2):
        if d := a[0] * b[1] - a[1] * b[0]:
            x = (F(p * b[1] - q * a[1], d), F(a[0] * q - b[0] * p, d))
            if all(u[0] * x[0] + u[1] * x[1] <= r for u, r in rows):
                out.add(x)
    return out


P = [(0, 0), (6, 0), (F(9, 4), F(15, 4)), (0, 5)]
HULL = [(0, 0), (6, 0), (3, 3), (0, 5)]
Z = [(x, y) for x in range(7) for y in range(7) if x + y <= 6 and 5 * x + 9 * y <= 45]
assert corners(ROWS) == set(P) and len(Z) == 25
assert corners(ROWS + [((2, 3), 15)]) == set(HULL) and all(2 * x + 3 * y <= 15 for x, y in Z)
assert max(5 * x + 8 * y for x, y in P) == F(165, 4)
assert [z for z in Z if 5 * z[0] + 8 * z[1] == max(5 * x + 8 * y for x, y in Z)] == [(0, 5)]

ALT = ("A light polygon with a dashed border and the corners (0, 0), (6, 0), (9/4, 15/4) and (0, 5). Inside it a darker polygon with a "
       "solid border and the corners (0, 0), (6, 0), (3, 3) and (0, 5). Filled dots mark the 25 whole points. A square marks the corner "
       "(9/4, 15/4) and a ring marks the best whole point (0, 5).")


@figure("c7-tuni-hull", size=(3.9, 3.3), alt=ALT)
def hull(c):
    c.view(-0.7, 7.2, -0.6, 6.0)
    c.axes(0, 6.8, 0, 5.7, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4, 5])
    c.polygon([(float(x), float(y)) for x, y in P], fill=tint("accent", 0.9), color=None)
    c.polygon(HULL, fill=tint("accent", 0.65), color="ink", width=1.1)
    for p, q in zip(P, P[1:] + P[:1]):
        c.segment((float(p[0]), float(p[1])), (float(q[0]), float(q[1])), color="ink", width=0.9, dash="dashed")
    for z in Z:
        c.point(z, r=1.7)
    c.circle((0, 5), 0.17, color="accent", width=1.2)
    x, y, h = 2.25, 3.75, 0.08
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="accent", color="accent", width=0.4)
    c.label((2.3, 3.85), r"(\frac{9}{4}, \frac{15}{4})", pos="above right", color="accent", size="footnotesize")
    c.label((0.1, 5.1), "(0, 5)", pos="above right", color="accent", size="footnotesize")
    c.label((1.5, 1.5), "P_I", pos="center", size="footnotesize")
