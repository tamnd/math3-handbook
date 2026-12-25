"""A8, Chapter 3, fig:chor-sum-squares. The degrees 1, 1, 2, 3, 3 of S_4 as squares that fill 24 cells.

The program checks that 1 + 1 + 4 + 9 + 9 = 24 = |S_4|, that (1, 1, 2, 3, 3) is the only list of five positive
integers with two entries 1 (the trivial and sign characters) whose squares add up to 24, and that the cells of the
4 x 6 strip, filled in reading order, give each square its own block of cells.
"""

import itertools
import math

from mhb.figlib import FULL, figure

DEGREES = [1, 1, 2, 3, 3]
assert sum(d * d for d in DEGREES) == 24 == math.factorial(4)
sols = {tuple(sorted(t)) for t in itertools.product(range(1, 5), repeat=5) if sum(x * x for x in t) == 24
        and sorted(t)[:2] == [1, 1] and sorted(t)[2] > 1}
assert sols == {(1, 1, 2, 3, 3)}
ROWS, COLS = 4, 6
OWNER = []
for k, d in enumerate(DEGREES):
    OWNER += [k] * (d * d)
assert len(OWNER) == ROWS * COLS

ALT = ("Left: five squares side by side with sides 1, 1, 2, 3 and 3, in five colors, labeled with the squares 1, 1, "
       "4, 9 and 9 of the degrees. Right, after an equals sign: a strip of 4 rows of 6 unit cells, colored in "
       "reading order by the same five colors in blocks of 1, 1, 4, 9 and 9 cells.")

SERIES = ["series1", "series2", "series3", "series4", "series5"]


def cell(c, x, y, col, s=1.0):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=f"{col}!35", color=col, width=0.5)


@figure("a8-chor-sum-squares", size=(0.9 * FULL, 1.5), alt=ALT)
def sum_squares(c):
    x = 0.0
    for k, d in enumerate(DEGREES):
        for i in range(d):
            for j in range(d):
                cell(c, x + i, j, SERIES[k])
        c.label((x + d / 2, -0.45), rf"{d}^2", pos="center", size="footnotesize")
        x += d + 0.3
    c.label((x + 0.4, 2.0), "=", pos="center", size="normalsize")
    x0 = x + 1.0
    for n, k in enumerate(OWNER):
        r, q = divmod(n, COLS)
        cell(c, x0 + q, ROWS - 1 - r, SERIES[k])
    c.label((x0 + COLS / 2, -0.45), r"24 = |S_4|", pos="center", size="footnotesize")
