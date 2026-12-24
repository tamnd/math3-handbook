"""N20, Chapter 6, fig:fper-dense. Ten discs of the radii 2^-j, j = 3, ..., 12, around points of a dense set in a square.

The points are the first points of the sequence (frac(j a), frac(j b)) with a = sqrt(2), b = sqrt(3), which is dense in the square
because 1, a, b are independent over the rational numbers. The program checks the area of all the discs with j > 12.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

FIRST, LAST = 3, 12
rest = math.pi * 4.0 ** -LAST / 3
assert rest < 1e-7
assert abs(math.pi * 4.0 ** -(FIRST - 1) / 3 - 0.0654) < 1e-4


def q(j):
    return (j * math.sqrt(2)) % 1, (j * math.sqrt(3)) % 1


MANY = np.array([q(j) for j in range(LAST + 1, 320)])
cells = {(int(8 * x), int(8 * y)) for x, y in MANY}
assert len(cells) == 64
ALT = ("A unit square with ten discs of quickly decreasing size, the smallest ones like points. Many light dots, the centers of further "
       "discs, fill the square evenly.")


@figure("n20-fper-dense", size=(FULL * 0.5, 2.5), alt=ALT)
def draw(c):
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="muted", width=0.6)
    for p in MANY:
        c.point(p, color="light", r=0.5)
    for j in range(FIRST, LAST + 1):
        c.circle(q(j), max(2.0 ** -j, 0.0022), color="accent", width=0.9, fill=tint("accent", 0.8))
