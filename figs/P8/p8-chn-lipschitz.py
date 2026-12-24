"""P8, Chapter 10, fig:chn-lipschitz. A Lipschitz function and its rounded path.

The function is a sum of two sines with a slope of at most 1. On the grid with step h = 1/8 its values are rounded
down to multiples of h. The program checks the slope, that each step of the rounded path is -h, 0 or h, and that the
distance is below 2h. It counts 40,503 paths with values 0, h, ..., 1.
"""

import math
from itertools import pairwise

from mhb.figlib import FULL, figure

M = 8


def f(x):
    return 0.5 + 0.16 * math.sin(5.4 * x - 0.3) + 0.01 * math.sin(11 * x)


XS = [k / 400 for k in range(401)]
assert max(abs(f(x) - f(y)) / abs(x - y) for x, y in pairwise(XS)) <= 1
assert all(0 <= f(x) <= 1 for x in XS)
LEVELS = [math.floor(M * f(i / M)) for i in range(M + 1)]
MOVES = {q - p for p, q in pairwise(LEVELS)}
assert MOVES == {-1, 0, 1}
for x in XS:
    i = min(int(M * x), M - 1)
    path = (LEVELS[i] + (M * x - i) * (LEVELS[i + 1] - LEVELS[i])) / M
    assert abs(f(x) - path) < 2 / M

count = [1] * (M + 1)
for _ in range(M):
    count = [sum(count[max(v - 1, 0):v + 2]) for v in range(M + 1)]
assert sum(count) == 40503

ALT = ("(a) On a square grid with eight cells per side a thin smooth curve and below it a thick polygon with corners "
       "on the grid. (b) The same grid. From each grid point, segments go to the next column on the right, to each "
       "point there that is at most one step higher or lower.")


@figure("p8-chn-lipschitz", size=(0.9 * FULL, 2.3), panels=2, alt=ALT)
def lipschitz(a, b):
    for c in (a, b):
        c.grid(0, 1, 0, 1, step=1 / M)
    a.path([(x, f(x)) for x in XS[::4]], color="ink", width=0.8)
    a.path([(i / M, v / M) for i, v in enumerate(LEVELS)], color="accent", width=1.6)
    for i, v in enumerate(LEVELS):
        a.point((i / M, v / M), color="accent", r=1.4)
    for i in range(M):
        for v in range(M + 1):
            for s in (-1, 0, 1):
                if 0 <= v + s <= M:
                    b.segment((i / M, v / M), ((i + 1) / M, (v + s) / M), color="accent", width=0.6)
    b.points([(i / M, v / M) for i in range(M + 1) for v in range(M + 1)], color="ink", r=0.9)
    a.caption = "a function and its path"
    b.caption = "the possible steps"
