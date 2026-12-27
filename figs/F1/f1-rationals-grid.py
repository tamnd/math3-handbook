"""F1, Chapter 10, fig:rationals-grid. The positive fractions a/b in a grid, listed along the diagonals.

The fraction a/b sits in column a and row b, for a, b = 1, ..., 6. The path walks the diagonals a + b = 2, 3, ..., 7,
on odd sums from the left column to the top row, and on even sums back again. Fractions not in lowest terms are grey;
the list skips them. The method: the program walks the path, keeps the fractions with gcd(a, b) = 1, and checks that
the list begins 1, 1/2, 2, 3, 1/3, 1/4, 2/3, 3/2, 4, 5, 1/5, as in the text, and that no kept value repeats.
"""

from fractions import Fraction
from math import gcd

import numpy as np

from mhb.figlib import figure, style

N = 6
path = []
for s in range(2, N + 2):
    cells = [(a, s - a) for a in range(1, s)]
    path += cells if s % 2 == 1 else cells[::-1]
kept = [(a, b) for a, b in path if gcd(a, b) == 1]
values = [Fraction(a, b) for a, b in kept]
assert len(set(values)) == len(values)
want = ["1", "1/2", "2", "3", "1/3", "1/4", "2/3", "3/2", "4", "5", "1/5"]
assert [str(v) for v in values[:len(want)]] == want
assert all(Fraction(a, b) in values for a, b in path)       # each skipped fraction is an earlier value

ALT = ("The upper left half of a six by six grid of fractions a over b, with a from 1 to 6 across the top and b from "
       "1 to 6 down the side. A path zigzags along the diagonals from 1/1: to 1/2, 2/1, then 3/1, 2/2, 1/3, and so "
       "on. The fractions not in lowest terms, such as 2/2, 4/2 and 2/4, are grey.")

S = 0.5


@figure("f1-rationals-grid", size=(3.3, 3.1), alt=ALT)
def grid(c):
    def at(a, b):
        return np.array([a * S, -b * S])
    for (a, b), (p, q) in zip(path, path[1:]):
        x, y = at(a, b), at(p, q)
        u = (y - x) / np.linalg.norm(y - x)
        c.arrow(x + 0.15 * u, y - 0.15 * u, color="accent", width=style.CTRL)
    for a in range(1, N + 1):
        c.label(at(a, 0) + np.array([0, -0.05]), str(a), pos="center", color="muted", size="footnotesize")
        for b in range(1, N + 2 - a):
            ok = gcd(a, b) == 1
            c.label(at(a, b), rf"\tfrac{{{a}}}{{{b}}}", pos="center", color="ink" if ok else "muted")
    for b in range(1, N + 1):
        c.label(at(0, b), str(b), pos="center", color="muted", size="footnotesize")
    c.label(at(0, 0) + np.array([0, -0.05]), r"b \backslash a", pos="center", color="muted", size="footnotesize")
