"""D4, Chapter 10, fig:dsc-opening. Eight sets on eight points as the rows of a 0-1 matrix, with two colorings.

The system has n = 8 points and m = 8 sets. Each pair (set i, point j) is an incidence with probability 1/2, drawn
with random.Random(5) row by row. A coloring is a sign vector x in {-1, 1}^8, drawn as a row of signs above the
columns, and the set sums x(S_i) stand at the right of the rows. Panel (a) colors every point +1, so the sums are the
set sizes. Panel (b) uses the first coloring with the least largest |x(S_i)| among all 2^8 colorings, in the order of
the bits of c = 0, ..., 255 with bit j = 1 for x_j = +1, as ExactDisc in examples/D4/discrepancy does. The program
checks the sizes, that the discrepancy is 1, and that the bound of thm:dsc-random, sqrt(2 n ln(2m)), is between 6.6
and 6.7.
"""

import random
from math import log, sqrt

from mhb.figlib import FULL, figure

N = M = 8
rng = random.Random(5)
ROWS = [[1 if rng.random() < 0.5 else 0 for _ in range(N)] for _ in range(M)]


def sums(x):
    return [sum(a * v for a, v in zip(row, x)) for row in ROWS]


ALL = [1] * N
BEST = None
for c in range(1 << N):
    x = [1 if c >> j & 1 else -1 for j in range(N)]
    if BEST is None or max(map(abs, sums(x))) < max(map(abs, sums(BEST))):
        BEST = x
SIZES = sums(ALL)
DISC = max(map(abs, sums(BEST)))
assert SIZES == [2, 3, 5, 4, 2, 6, 6, 3], SIZES
assert DISC == 1
assert 6.6 < sqrt(2 * N * log(2 * M)) < 6.7

ALT = ("Two copies of an 8 by 8 grid. Each row is a set and each column a point; a shaded cell means that the point "
       "lies in the set. Above each grid a row of plus and minus signs gives a coloring, and at the right of each "
       "row stands its set sum. (a) All signs are plus, and the sums are the set sizes, from 2 to 6. (b) The signs "
       "are mixed, and every set sum is -1, 0 or 1.")


def draw(c, x):
    for i, row in enumerate(ROWS):
        for j, a in enumerate(row):
            pts = [(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)]
            if a:
                c.region(pts, color="accent", k=0.55, edge="muted", width=0.4)
            else:
                c.polygon(pts, color="light", width=0.4)
    for j, v in enumerate(x):
        c.label((j + 0.5, 0.45), "+" if v > 0 else "-", pos="center", size="footnotesize")
    for i, s in enumerate(sums(x)):
        c.label((N + 0.75, -i - 0.5), str(s), pos="center", size="footnotesize")
    c.label((N + 0.75, 0.45), r"\chi(S_i)", pos="center", size="scriptsize")


@figure("d4-dsc-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    draw(a, ALL)
    a.caption = r"$\chi = (1, \dots, 1)$"
    draw(b, BEST)
    b.caption = r"$\max_i \lvert \chi(S_i) \rvert = 1$"
