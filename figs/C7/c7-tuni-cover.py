"""C7, Chapter 7, fig:tuni-cover. Three things of the knapsack in space: the linear relaxation, and the cover inequality.

The things 1, 2, 5 weigh 7, 4, 8 and the limit is 15. The program finds the corners of the relaxation in exact arithmetic and
checks that x1 + x2 + x5 <= 2 with the cube gives the hull of the seven sets that fit."""

from fractions import Fraction as Q
from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

CUBE = [((-1, 0, 0), 0), ((0, -1, 0), 0), ((0, 0, -1), 0), ((1, 0, 0), 1), ((0, 1, 0), 1), ((0, 0, 1), 1)]


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def corners(rows):
    out = set()
    for t in combinations(rows, 3):
        m, r = [k[0] for k in t], [k[1] for k in t]
        if d := det(m):
            x = tuple(Q(det([[r[i] if j == k else m[i][j] for j in range(3)] for i in range(3)]), d) for k in range(3))
            if all(sum(a * b for a, b in zip(row, x)) <= s for row, s in rows):
                out.add(x)
    return out


FIT = {p for p in product((0, 1), repeat=3) if 7 * p[0] + 4 * p[1] + 8 * p[2] <= 15}
A, B, C = (1, 1, Q(1, 2)), (1, 0, 1), (Q(3, 7), 1, 1)
assert len(FIT) == 7 and (1, 1, 1) not in FIT
assert corners(CUBE + [((7, 4, 8), 15)]) == FIT | {A, C}
assert corners(CUBE + [((1, 1, 1), 2)]) == FIT

FACES = [[[(1, 0, 0), (1, 1, 0), A, B], [(0, 1, 0), (1, 1, 0), A, C, (0, 1, 1)], [(0, 0, 1), B, C, (0, 1, 1)], [A, B, C]],
         [[(1, 0, 0), (1, 1, 0), B], [(0, 1, 0), (1, 1, 0), (0, 1, 1)], [(0, 0, 1), B, (0, 1, 1)], [(1, 1, 0), B, (0, 1, 1)]]]
ALT = ("Two bodies in space, each a cube without a piece at its front corner (1, 1, 1). Left: the piece is cut off by a shaded triangle with the "
       "corners (1, 1, 1/2), (1, 0, 1) and (3/7, 1, 1). Two of them are drawn as squares, since they are not whole. Right: the shaded triangle has "
       "the corners (1, 1, 0), (1, 0, 1) and (0, 1, 1), and all corners of the body are whole. A hollow dot marks the point (1, 1, 1).")


def flat(p):
    x, y, z = (float(t) for t in p)
    return (-0.62 * x + 0.95 * y, -0.45 * x - 0.25 * y + 1.0 * z)


@figure("c7-tuni-cover", size=(FULL, 2.3), panels=2, alt=ALT)
def cover(a, b):
    for c, faces in zip((a, b), FACES):
        c.view(-1.3, 1.65, -1.0, 1.3)
        for f in faces:
            c.polygon([flat(p) for p in f], fill=tint("accent", 0.6 if f is faces[-1] else 0.94), color="ink", width=0.9)
        for p in ((1, 0, 1), (0, 1, 1), (1, 1, 0)):
            c.segment(flat((1, 1, 1)), flat(p), color="muted", width=0.6, dash="dotted")
        for p in FIT - {(0, 0, 0)}:
            c.point(flat(p), r=1.9)
        c.point(flat((1, 1, 1)), hollow=True, r=1.9)
        c.label(flat((1, 0, 0)), "x_1", pos="below left", size="footnotesize")
        c.label(flat((0, 1, 0)), "x_2", pos="below right", size="footnotesize")
        c.label(flat((0, 0, 1)), "x_5", pos="above", size="footnotesize")
    h = 0.04
    for p, name, at in ((A, r"(1, 1, \frac12)", (0.8, -0.72)), (C, r"(\frac37, 1, 1)", (0.95, 1.08))):
        x, y = flat(p)
        a.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="accent", color="accent", width=0.4)
        a.segment(at, (x + 0.12 * (at[0] - x), y + 0.12 * (at[1] - y)), color="accent", width=0.5)
        a.label(at, name, pos="right", color="accent", size="footnotesize")
