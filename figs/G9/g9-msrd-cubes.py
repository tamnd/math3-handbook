"""G9, Chapter 1, fig:msrd-cubes. The count of squares for a set A in the unit square and a function f on A.

A is a product of two Cantor sets. Its first two steps lie inside the squares 0, 2, 6, 8 of a grid with s = 9 in each
direction, so A meets exactly 16 of the 81 squares. The function numbers the 16 parts by i/16, with the four large parts
first, and it changes by less than 1/81 on each part. The program checks the squares, and that the values of two
different parts differ by at most 7 times the square of their distance.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

S = 9
CELLS = [0, 2, 6, 8]
PARTS = [(0.015, 0.096), (0.237, 0.318), (0.682, 0.763), (0.904, 0.985)]
for i, (a, b) in zip(CELLS, PARTS):
    assert i / S < a < b < (i + 1) / S


def split(ends, r=0.27):
    return [e for a, b in ends for e in ((a, a + r * (b - a)), (b - r * (b - a), b))]


DUST = split(split(PARTS))
assert len(DUST) == 16


def value(i, j):
    """The number of the part (i, j), 0 to 15: first the large square, then the small one in it."""
    return 4 * (2 * (j // 2) + i // 2) + 2 * (j % 2) + i % 2


def gap(p, q):
    return max(0.0, max(p[0], q[0]) - min(p[1], q[1]))


INDEX = list(itertools.product(range(4), repeat=2))
assert sorted(value(i, j) for i, j in INDEX) == list(range(16))
for (i, j), (k, l) in itertools.combinations(INDEX, 2):
    d2 = gap(PARTS[i], PARTS[k]) ** 2 + gap(PARTS[j], PARTS[l]) ** 2
    assert abs(value(i, j) - value(k, l)) / 16 <= 7 * d2

ALT = ("Two panels. On the left, a square with a grid of 81 small squares. A set A of small dots lies in 16 of them, four "
       "near each corner, and these squares are shaded. An arrow f leads to the right panel, a vertical line with 16 "
       "short bars, the images of the shaded squares.")


@figure("g9-msrd-cubes", size=(FULL, 2.9), alt=ALT)
def cubes(c):
    c.view(-0.12, 1.95, -0.1, 1.06)
    for i, j in itertools.product(CELLS, repeat=2):
        q = [(i / S, j / S), ((i + 1) / S, j / S), ((i + 1) / S, (j + 1) / S), (i / S, (j + 1) / S)]
        c.region(q, color="series1", k=0.75)
    for i in range(S + 1):
        c.segment((i / S, 0), (i / S, 1), color="light", width=0.5)
        c.segment((0, i / S), (1, i / S), color="light", width=0.5)
    for (a, b), (d, e) in itertools.product(DUST, repeat=2):
        c.region([(a, d), (b, d), (b, e), (a, e)], color="ink", k=0.0)
    c.brace((4 / 9, 0), (1 / 3, 0), "1/s")
    c.label((-0.02, 0.5), "A", pos="left")
    c.arrow((1.12, 0.5), (1.42, 0.5), label="f", pos="above", at=0.5)
    c.segment((1.62, -0.03), (1.62, 1.03), color="muted", width=0.7)
    for v in range(16):
        y = (v + 0.5) / 16
        c.segment((1.62, y - 1 / 162), (1.62, y + 1 / 162), color="series2", width=5.0)
    c.label((1.68, 0.5), "f(A)", pos="right", color="series2")
