"""T4, Chapter 2, fig:glaw-e1-table.

Left: the five affine rational points of y^2 = x^3 + 1, labelled by the multiples of P = (2, 3): 2P = (0, 1),
3P = (-1, 0), 4P = (0, -1), 5P = (2, -3); the sixth point is O at infinity. Right: the addition table of the group,
with rows and columns O, P, ..., 5P; the entry in row kP and column lP is (k + l mod 6)P. The cells equal to O are
shaded, one in each row and column.

The method: the program computes the multiples of P with exact fractions and checks that 6P = O, and fills the table
by adding the points themselves, then checks that it is the table of Z/6Z.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def g(x):
    return x ** 3 + 1


def add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and y1 + y2 == 0:
        return None
    lam = (y2 - y1) / (x2 - x1) if x1 != x2 else 3 * x1 * x1 / (2 * y1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)


P = (Fr(2), Fr(3))
MULT = [None]
for _ in range(6):
    MULT.append(add(MULT[-1], P))
assert MULT[6] is None and MULT[1:6] == [(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3)]
INDEX = {m: k for k, m in enumerate(MULT[:6])}
TABLE = [[INDEX[add(MULT[k], MULT[l])] for l in range(6)] for k in range(6)]
assert all(TABLE[k][l] == (k + l) % 6 for k in range(6) for l in range(6))


def name(k):
    return "O" if k == 0 else ("P" if k == 1 else f"{k}P")


def branch(x1, n=300):
    xs = [-1 + (x1 + 1) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(g(x), 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels. On the left, a curve that opens to the right from the point (-1, 0), with five marked points "
       "labelled P at (2, 3), 2P at (0, 1), 3P at (-1, 0), 4P at (0, -1) and 5P at (2, -3). On the right, a six by six "
       "table with rows and columns headed O, P, 2P, 3P, 4P, 5P. Each row is the row above shifted one place to the "
       "left, and the cells that hold O are shaded.")


@figure("t4-glaw-e1-table", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.25), alt=ALT)
def table(a, b):
    a.view(-1.9, 3.0, -4.2, 4.2)
    a.axes(-1.5, 2.6, -3.8, 3.8, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[-3, 3], over=0.2, zero="")
    a.curve(branch(2.35))
    pos = {1: "right", 2: "above left", 3: "above left", 4: "below left", 5: "right"}
    for k in range(1, 6):
        a.point((float(MULT[k][0]), float(MULT[k][1])), name(k), pos=pos[k])
    s = 1.0
    b.view(-0.2, 7.2, -0.2, 7.2)
    for k in range(6):
        for l in range(6):
            if TABLE[k][l] == 0:
                x, y = (l + 1) * s, (5 - k) * s
                b.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="accent", k=0.8)
    b.region([(0, 6), (7, 6), (7, 7), (0, 7)], color="muted", k=0.88)
    b.region([(0, 0), (1, 0), (1, 6), (0, 6)], color="muted", k=0.88)
    for i in range(8):
        b.segment((i * s, 0), (i * s, 7 * s), color="muted", width=0.4)
        b.segment((0, i * s), (7 * s, i * s), color="muted", width=0.4)
    b.label((0.5, 6.5), "+", pos="center")
    for k in range(6):
        b.label((k + 1.5, 6.5), name(k), pos="center")
        b.label((0.5, 5.5 - k), name(k), pos="center")
        for l in range(6):
            b.label((l + 1.5, 5.5 - k), name(TABLE[k][l]), pos="center")
