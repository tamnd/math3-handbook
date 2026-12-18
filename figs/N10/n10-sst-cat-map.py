"""N10, Chapter 4, fig:sst-cat-map. The unit square, its image under the cat matrix, and the pieces put back.

The matrix A with rows (2, 1) and (1, 1) maps the unit square onto the parallelogram with the corners (0, 0), (2, 1),
(3, 2) and (1, 1), of area det A = 1. The program cuts the parallelogram by the lines x = i and y = j into pieces,
by clipping it against each unit cell (Sutherland and Hodgman), translates each piece by an integer vector into the
unit square, and checks that the areas add up to 1 and that the translated pieces lie in the square without
overlapping: a grid of test points of the square is covered exactly once. This is the cat map f_A of the torus
(def:sst-cat-map).
"""

from mhb.figlib import FULL, figure, style

A = ((2, 1), (1, 1))
PAR = [(0, 0), (2, 1), (3, 2), (1, 1)]


def clip(poly, inside, cross):
    out = []
    for k in range(len(poly)):
        p, q = poly[k - 1], poly[k]
        if inside(q):
            if not inside(p):
                out.append(cross(p, q))
            out.append(q)
        elif inside(p):
            out.append(cross(p, q))
    return out


def cut(poly, i, j):
    """The part of poly in the cell [i, i + 1] x [j, j + 1]."""
    def xc(c):
        return lambda p, q: (c, p[1] + (q[1] - p[1]) * (c - p[0]) / (q[0] - p[0]))

    def yc(c):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (c - p[1]) / (q[1] - p[1]), c)

    for inside, cross in ((lambda p: p[0] >= i, xc(i)), (lambda p: p[0] <= i + 1, xc(i + 1)),
                          (lambda p: p[1] >= j, yc(j)), (lambda p: p[1] <= j + 1, yc(j + 1))):
        if poly:
            poly = clip(poly, inside, cross)
    # drop repeated corners
    out = []
    for q in poly:
        if not out or abs(q[0] - out[-1][0]) + abs(q[1] - out[-1][1]) > 1e-12:
            out.append(q)
    while len(out) > 1 and abs(out[0][0] - out[-1][0]) + abs(out[0][1] - out[-1][1]) < 1e-12:
        out.pop()
    return out


def area(poly):
    return abs(sum(poly[k - 1][0] * poly[k][1] - poly[k][0] * poly[k - 1][1] for k in range(len(poly)))) / 2


PIECES = []
for i in range(3):
    for j in range(2):
        p = cut(PAR, i, j)
        if p and area(p) > 1e-12:
            PIECES.append(((i, j), p))
assert abs(sum(area(p) for _, p in PIECES) - 1) < 1e-12
assert len(PIECES) == 4


def contains(poly, z):
    s = 0
    for k in range(len(poly)):
        p, q = poly[k - 1], poly[k]
        c = (q[0] - p[0]) * (z[1] - p[1]) - (q[1] - p[1]) * (z[0] - p[0])
        if abs(c) < 1e-12:
            return None
        s += 1 if c > 0 else -1
    return abs(s) == len(poly)


BACK = [[(x - i, y - j) for x, y in p] for (i, j), p in PIECES]
for a in range(1, 40):
    for b in range(1, 40):
        z = (a / 40 + 0.0013, b / 40 + 0.0007)
        hits = [contains(p, z) for p in BACK]
        assert hits.count(True) == 1 and None not in hits
# the corners of the square go to the corners of the parallelogram
for (x, y), q in zip([(0, 0), (1, 0), (1, 1), (0, 1)], PAR):
    assert (A[0][0] * x + A[0][1] * y, A[1][0] * x + A[1][1] * y) == q

COLORS = ["series1", "series2", "series3", "series4"]

ALT = ("Two panels. On the left, the unit square, shaded, and its image under the matrix with rows 2, 1 and 1, 1: a "
       "long thin parallelogram from the origin to the point (3, 2), drawn over the integer grid and cut by the grid "
       "lines into four coloured pieces. On the right, the four pieces moved back by whole numbers into the unit "
       "square, where they fit together and fill it.")


@figure("n10-sst-cat-map", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def cat_map(a, b):
    a.axes(0, 3.15, 0, 2.15, xticks=[1, 2, 3], yticks=[1, 2], grid=True, over=0.15)
    a.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", k=0.8, edge="ink")
    for (ij, p), col in zip(PIECES, COLORS):
        a.region(p, color=col, k=0.6, edge=col, width=style.CONSTR)
    a.polygon(PAR, color="ink", width=style.VECTOR)
    a.caption = "the square and its image"
    b.axes(0, 1.15, 0, 1.15, xticks=[1], yticks=[1], over=0.12)
    for p, col in zip(BACK, COLORS):
        b.region(p, color=col, k=0.6, edge=col, width=style.VECTOR)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
    b.caption = "the pieces, moved back"
