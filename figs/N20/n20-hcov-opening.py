"""N20, Chapter 1, fig:hcov-opening. A disc of area 1 with the grid squares, the hexagons and the discs that meet it.

The program checks the three limits d^2/a of the chapter, that the squares and the hexagons cover the disc, and that
the small discs do not overlap and leave gaps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

RHO = 1 / math.sqrt(math.pi)
H = 0.14          # the side of a square
S = 0.1           # the side of a hexagon


def square(i, j):
    return [(i * H, j * H), ((i + 1) * H, j * H), ((i + 1) * H, (j + 1) * H), (i * H, (j + 1) * H)]


def hexagon(x, y, s):
    return [(x + s * math.cos(k * math.pi / 3), y + s * math.sin(k * math.pi / 3)) for k in range(6)]


def area(p):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1])) / 2


def diameter(p):
    return max(math.dist(a, b) for a in p for b in p)


def distance(p):
    """The distance from 0 to the convex polygon p, whose corners go counterclockwise."""
    if all(a[0] * b[1] - a[1] * b[0] >= 0 for a, b in zip(p, p[1:] + p[:1])):
        return 0.0
    best = math.inf
    for a, b in zip(p, p[1:] + p[:1]):
        u = (b[0] - a[0], b[1] - a[1])
        t = min(1, max(0, -(a[0] * u[0] + a[1] * u[1]) / (u[0] ** 2 + u[1] ** 2)))
        best = min(best, math.hypot(a[0] + t * u[0], a[1] + t * u[1]))
    return best


R = range(-9, 10)
SQUARES = [p for p in (square(i, j) for i in R for j in R) if distance(p) <= RHO]
CENTERS = [(1.5 * S * i, math.sqrt(3) * S * (j + (i % 2) / 2)) for i in R for j in R]
HEXAGONS = [p for p in (hexagon(x, y, S) for x, y in CENTERS) if distance(p) <= RHO]
IN = S * math.sqrt(3) / 2     # the radius of the disc inside a hexagon
DISCS = [(x, y) for x, y in CENTERS if math.hypot(x, y) <= RHO + IN]

assert math.isclose(math.pi * RHO ** 2, 1)
assert math.isclose(diameter(SQUARES[0]) ** 2 / area(SQUARES[0]), 2)
assert math.isclose(diameter(HEXAGONS[0]) ** 2 / area(HEXAGONS[0]), 8 / (3 * math.sqrt(3)))
assert math.isclose((2 * IN) ** 2 / (math.pi * IN ** 2), 4 / math.pi)


def holds(p, q):
    return all((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) >= -1e-12
               for a, b in zip(p, p[1:] + p[:1]))


GRID = [(x, y) for x in np.linspace(-RHO, RHO, 41) for y in np.linspace(-RHO, RHO, 41) if x * x + y * y <= RHO ** 2]
assert all(any(holds(p, q) for p in SQUARES) for q in GRID)
assert all(any(holds(p, q) for p in HEXAGONS) for q in GRID)
assert all(math.dist(a, b) > 2 * IN - 1e-12 for a in DISCS for b in DISCS if a != b)
GAPS = sum(all(math.dist(a, q) > IN for a in DISCS) for q in GRID) / len(GRID)
assert abs(GAPS - (1 - math.pi / math.sqrt(12))) < 0.03     # the gaps have about 9 percent of the area

ALT = ("The same circle three times. (a) Small squares of a grid cover its disc and stick out a little. (b) Regular "
       "hexagons cover it like a honeycomb. (c) Small round discs in the same order leave dark gaps with three corners.")


@figure("n20-hcov-opening", size=(FULL * 0.95, 1.75), panels=3, aspect="equal", alt=ALT)
def draw(one, two, three):
    for c in (one, two, three):
        c.view(-0.76, 0.76, -0.74, 0.74)
    for p in SQUARES:
        one.path(p, color="ink", width=0.5, closed=True, fill=tint("accent", 0.85), layer=0)
    for p in HEXAGONS:
        two.path(p, color="ink", width=0.5, closed=True, fill=tint("accent", 0.85), layer=0)
    three.circle((0, 0), RHO, color=None, fill=tint("accent", 0.35), layer=0)
    for q in DISCS:
        three.circle(q, IN, n=24, color="ink", width=0.5, fill=tint("accent", 0.85), layer=0)
    for c in (one, two, three):
        c.circle((0, 0), RHO, color="accent", width=1.3)
