"""D11, Chapter 10, fig:cgeo-pick. Pick's theorem on a lattice polygon, and the triangle step of its proof.

Left: a lattice polygon with 9 corners. The 19 lattice points inside are filled dots and the 16 lattice points on the
boundary are hollow dots, and the area is 19 + 16/2 - 1 = 26. Right: a lattice triangle in the smallest lattice
rectangle that holds it. The rectangle minus three right triangles with legs on the grid lines (shaded) is the
triangle, so Pick's formula for the triangle follows from the formula for rectangles and right triangles. The
method: the program counts the lattice points inside and on the boundary of each polygon, computes the area by the
shoelace formula with fractions, checks Pick's formula for both, and checks the area of the triangle as the area of
the rectangle minus the three right triangles.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

POLY = [(0, 0), (4, 0), (6, 2), (6, 4), (4, 4), (3, 6), (1, 5), (1, 3), (-1, 2)]
TRI = [(0, 0), (5, 2), (2, 4)]


def area(poly):
    return Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))), 2)


def on_seg(p, a, b):
    cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    return cr == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def inside(p, poly):
    c = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]):
            x = a[0] + Fraction(p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if p[0] < x:
                c = not c
    return c


def points(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    bd, inn = [], []
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            p = (x, y)
            if any(on_seg(p, a, b) for a, b in zip(poly, poly[1:] + poly[:1])):
                bd.append(p)
            elif inside(p, poly):
                inn.append(p)
    return inn, bd


IN, BD = points(POLY)
assert (len(IN), len(BD)) == (19, 16)
assert area(POLY) == len(IN) + Fraction(len(BD), 2) - 1 == 26
assert sum(math.gcd(abs(b[0] - a[0]), abs(b[1] - a[1])) for a, b in zip(POLY, POLY[1:] + POLY[:1])) == len(BD)
TIN, TBD = points(TRI)
assert area(TRI) == len(TIN) + Fraction(len(TBD), 2) - 1
CUTS = [[(0, 0), (5, 0), (5, 2)], [(5, 2), (5, 4), (2, 4)], [(2, 4), (0, 4), (0, 0)]]
assert area(TRI) == 5 * 4 - sum(area(c) for c in CUTS)

ALT = ("Left: a polygon with nine corners on a square grid. Grid points inside it are filled dots and grid points on "
       "its boundary are hollow dots. Right: a triangle with corners on the grid inside a five by four rectangle; the "
       "three right triangles between the triangle and the rectangle are shaded.")


@figure("d11-cgeo-pick", size=(FULL, 2.4), panels=2, alt=ALT, share=True)
def pick(left, right):
    left.grid(-1, 6, 0, 6, step=1.0, color="light")
    left.polygon(POLY + POLY[:1], color="ink", width=1.1)
    for p in IN:
        left.point(p, r=1.9)
    for p in BD:
        left.point(p, r=1.9, hollow=True)
    right.grid(0, 5, 0, 4, step=1.0, color="light")
    for cut in CUTS:
        right.polygon(cut + cut[:1], fill="light", color="muted", width=0.5)
    right.polygon([(0, 0), (5, 0), (5, 4), (0, 4), (0, 0)], color="muted", width=0.8)
    right.polygon(TRI + TRI[:1], color="ink", width=1.1)
    for p in TIN:
        right.point(p, r=1.9)
    for p in TBD:
        right.point(p, r=1.9, hollow=True)
