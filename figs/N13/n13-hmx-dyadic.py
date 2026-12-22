"""N13, Chapter 1, fig:hmx-dyadic. The stopping squares of one function on the unit square at two heights.

The function f is constant on the 1024 dyadic squares of side 1/32. Its value on a square with center c is
0.06/(d + 0.02) + 0.01/(|c - p|^2 + 0.003) - 0.06/0.35, or 0 if this is negative. Here d is the distance of c from the
circle of radius 0.7 around the origin, and p = (0.36, 0.6) is a point near this circle. The program goes down from the unit square and stops at the first square whose mean is above the
height. It asserts that the means of the chosen squares are above the height and at most 4 times the height, that the
squares are disjoint, and that each square of the larger height lies in one of the smaller height.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

M = 32
P = (0.36, 0.6)


def value(i, j):
    x, y = (i + 0.5) / M, (j + 0.5) / M
    d = abs(math.hypot(x, y) - 0.7)
    v = 0.06 / (d + 0.02) + 0.01 / ((x - P[0]) ** 2 + (y - P[1]) ** 2 + 0.003) - 0.06 / 0.35
    return max(0.0, round(v, 2))


F = [[value(i, j) for j in range(M)] for i in range(M)]


def mean(i, j, s):
    return sum(F[a][b] for a in range(i, i + s) for b in range(j, j + s)) / s ** 2


def stopping(alpha, i=0, j=0, s=M):
    if mean(i, j, s) > alpha:
        return [(i, j, s)]
    if s == 1:
        return []
    h = s // 2
    return [q for a in (0, h) for b in (0, h) for q in stopping(alpha, i + a, j + b, h)]


HEIGHTS = (1, 2)
CUBES = [stopping(a) for a in HEIGHTS]
AREAS = [Fr(sum(s * s for _, _, s in c), M * M) for c in CUBES]
assert mean(0, 0, M) < 1 and [len(c) for c in CUBES] == [15, 22]
for alpha, cubes in zip(HEIGHTS, CUBES):
    assert all(alpha < mean(*q) <= 4 * alpha for q in cubes)
    cells = [(a, b) for i, j, s in cubes for a in range(i, i + s) for b in range(j, j + s)]
    assert len(cells) == len(set(cells))
    assert all(F[a][b] <= alpha for a in range(M) for b in range(M) if (a, b) not in set(cells))
    # the weak bound with the constant 1
    assert alpha * sum(s * s for _, _, s in cubes) <= sum(mean(*q) * q[2] ** 2 for q in cubes)
for i, j, s in CUBES[1]:
    assert any(a <= i and b <= j and i + s <= a + t and j + s <= b + t for a, b, t in CUBES[0])

ALT = ("Three unit squares. Left: a function in shades of gray that is dark along an arc of a circle and darkest near one "
       "point of the arc. Middle: the 15 stopping squares at the height 1, of several sizes, along the arc. Right: "
       "the 22 stopping squares at the height 2, most of them small, which are inside those of the height 1.")


def square(i, j, s):
    a, b, t = i / M, j / M, s / M
    return [(a, b), (a + t, b), (a + t, b + t), (a, b + t)]


@figure("n13-hmx-dyadic", size=(FULL * 0.95, 1.85), panels=3, share=True, alt=ALT)
def dyadic(f, one, two):
    top = max(map(max, F))
    for i in range(M):
        for j in range(M):
            if F[i][j] > 0:
                f.region(square(i, j, 1), color="ink", k=round(0.95 - 0.87 * (F[i][j] / top) ** 0.8, 3))
    f.caption = r"$f$"
    for c, cubes, a in ((one, CUBES[0], 1), (two, CUBES[1], 2)):
        for q in cubes:
            c.polygon(square(*q), fill=None, color="accent", width=0.8)
            c.region(square(*q), color="accent", k=0.65)
        c.caption = rf"$\alpha = {a}$"
    for q in CUBES[0]:
        two.polygon(square(*q), color="muted", width=0.5, dash="dashed")
    for c in (f, one, two):
        c.polygon(square(0, 0, M), color="ink", width=0.8)
