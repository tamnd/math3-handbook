"""T2, Chapter 5, fig:geon-blichfeldt. A disc of area more than 1, cut by the cells of Z^2 and moved into one cell.

The program clips the disc by the four unit squares that it meets. It checks that the areas of the pieces add up to the
area 1.33 of the disc, that all moved pieces lie in the unit square, and that the marked points differ by (1, 0).
"""

import math

from mhb.figlib import FULL, figure

M, R = (0.72, 0.68), 0.65
DISC = [(M[0] + R * math.cos(2 * math.pi * k / 180), M[1] + R * math.sin(2 * math.pi * k / 180)) for k in range(180)]


def half(poly, axis, bound, sign):
    """The part of the polygon with sign * (coordinate - bound) >= 0."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        a, b = sign * (p[axis] - bound), sign * (q[axis] - bound)
        if a >= 0:
            out.append(p)
        if (a > 0) != (b > 0) and a != b:
            t = a / (a - b)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def area(poly):
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


PIECES = []
for i in (-1, 0, 1):
    for j in (-1, 0, 1):
        q = DISC
        for axis, bound, sign in ((0, i, 1), (0, i + 1, -1), (1, j, 1), (1, j + 1, -1)):
            q = half(q, axis, bound, sign) if q else q
        if q and area(q) > 1e-9:
            PIECES.append(((i, j), q))
assert [p[0] for p in PIECES] == [(0, 0), (0, 1), (1, 0), (1, 1)]
assert abs(sum(area(q) for _, q in PIECES) - area(DISC)) < 1e-9 and 1.32 < area(DISC) < math.pi * R * R < 1.33
MOVED = [[(x - i, y - j) for x, y in q] for (i, j), q in PIECES]
assert all(-1e-9 <= t <= 1 + 1e-9 for q in MOVED for p in q for t in p)
A, B = (0.17, 0.55), (1.17, 0.55)
assert all(math.dist(p, M) < R for p in (A, B)) and abs(B[0] - A[0] - 1) < 1e-12 and A[1] == B[1]

ALT = ("Two panels. Left, a disc over four unit squares of the grid, which cut it into four pieces, with two marked points "
       "at a horizontal distance of 1. Right, one unit square with the four pieces moved into it. They overlap near the "
       "left and lower sides, where the colour is darker, and the two points are now one.")


@figure("t2-geon-blichfeldt", size=(FULL, 2.5), panels=2, alt=ALT, ratios=(1.35, 1))
def plot(a, b):
    a.path(DISC, color="accent", closed=True, fill="accent", opacity=0.3, width=1.0, layer=1)
    a.grid(-0.4, 1.8, -0.4, 1.8, color="muted", width=0.5)
    for x in (0, 1):
        for y in (0, 1):
            a.point((x, y), color="ink", r=1.8)
            a.segment((x, -0.4), (x, 1.8), color="muted", width=0.5)
            a.segment((-0.4, y), (1.8, y), color="muted", width=0.5)
    a.point(A, "x", pos="above", size="footnotesize")
    a.point(B, "y", pos="above", size="footnotesize")
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    for q in MOVED:
        b.path(q, color="accent", closed=True, fill="accent", opacity=0.3, width=0.6, layer=1)
    b.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=0.8)
    b.point(A, color="ink")
    b.label((0, 0), "0", pos="below left", size="footnotesize")
    b.label((0.5, 1), "x = y - (1, 0)", pos="above", size="footnotesize")
