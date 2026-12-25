"""D7, Chapter 11, fig:glim-martingale. Averages of min(x, y) / max(x, y) over squares, a martingale.

The averages over the squares of side 1/8 are exact integrals. Each picture is the mean of the next one, and the
program checks that the mean of all is 1/2.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glimkit import frame, shade  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402


def mean(i, j, n):
    """The mean of min/max over the square [i/n, (i+1)/n] x [j/n, (j+1)/n]."""
    if i == j:                      # 2 * the integral over x < y of x / y, times n^2, in units of 1/n
        def f(y):                   # the integral over x from i to y of x / y
            return (y * y - i * i) / (2 * y)
        a, b = i, i + 1
        inner = (b * b - a * a) / 4 - (i * i * math.log(b / a) / 2 if i else 0)
        assert abs(inner - sum(f(a + (k + 0.5) / 1000) for k in range(1000)) / 1000) < 1e-5
        return 2 * inner
    i, j = min(i, j), max(i, j)
    return (i + 0.5) * math.log((j + 1) / j)


def coarse(m):
    return [[(m[2 * i][2 * j] + m[2 * i + 1][2 * j] + m[2 * i][2 * j + 1] + m[2 * i + 1][2 * j + 1]) / 4
             for j in range(len(m) // 2)] for i in range(len(m) // 2)]


P3 = [[mean(i, j, 8) for j in range(8)] for i in range(8)]
P2 = coarse(P3)
P1 = coarse(P2)
assert all(abs(P1[i][j] - mean(i, j, 2)) < 1e-12 for i in range(2) for j in range(2))
assert abs(sum(map(sum, P1)) / 4 - 0.5) < 1e-12

ALT = ("Four squares. The first has four even blocks, the second 16, the third 64, and the last has smooth shades of "
       "gray. In all of them the cells near the diagonal from the upper left to the lower right are dark, and the "
       "upper right and lower left corners are light.")
SIDE, STEP = 10, 11.2


@figure("d7-glim-martingale", size=(FULL, 1.5), alt=ALT)
def draw(c):
    for s, m in enumerate((P1, P2, P3)):
        shade(c, m, s * STEP, SIDE, SIDE)
        c.label((s * STEP + SIDE / 2, 0), r"\frac{1}{%d}" % len(m), pos="below", size="footnotesize")
    x, levels = 3 * STEP, 40
    for k in range(levels):         # the points with min(x, y) / max(x, y) >= t
        t = k / levels
        wedge = [(0, 0), (t, 1), (1, 1), (1, t)] if k else [(0, 0), (0, 1), (1, 1), (1, 0)]
        c.region([(x + SIDE * u, SIDE - SIDE * v) for u, v in wedge], color="ink", k=1 - (k + 0.5) / levels)
    frame(c, x, x + SIDE, 0, SIDE)
    c.label((x + SIDE / 2, 0), "W", pos="below", size="footnotesize")
