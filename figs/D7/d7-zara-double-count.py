"""D7, Chapter 3, fig:zara-double-count. The pairs of ones in the columns of a matrix, counted in two ways.

The method: the 4 by 5 matrix has the columns {1,2,3}, {1,4}, {2,4}, {3,4}, {1,2}. The program counts the pairs of each
column and, for each pair of rows, the columns that contain it. Both totals are 7, and only the pair 12 occurs twice.
"""

from itertools import combinations

from mhb.figlib import FULL, figure
from zarakit import board, cell, rectangles

COLS = [{1, 2, 3}, {1, 4}, {2, 4}, {3, 4}, {1, 2}]
PAIRS = list(combinations(range(1, 5), 2))
COUNT = {p: sum(set(p) <= s for s in COLS) for p in PAIRS}
assert [len(s) * (len(s) - 1) // 2 for s in COLS] == [3, 1, 1, 1, 1]
assert sum(COUNT.values()) == 7 and [p for p in PAIRS if COUNT[p] > 1] == [(1, 2)] and COUNT[1, 2] == 2
assert rectangles(COLS) == 1

ALT = ("Three panels. First, a board with 4 rows and 5 columns, whose columns have 3, 2, 2, 2 and 2 filled cells. Second, "
       "the same columns with an arc for each pair of filled places: 3, 1, 1, 1 and 1 arcs. Third, the six pairs of rows "
       "with one box for each arc: the pair 12 has two boxes and each other pair has one.")


@figure("d7-zara-double-count", size=(FULL, 1.75), panels=3, aspect="equal", alt=ALT)
def double_count(a, b, c):
    board(a, COLS, 4, color="series1")
    for j, col in enumerate(COLS, 1):
        for i in range(1, 5):
            b.point((j, 5 - i), r=2.0, hollow=i not in col, color="ink" if i in col else "muted")
        for u, v in combinations(sorted(col), 2):
            y0, y1 = 5 - u, 5 - v
            bulge = 0.34 if v - u == 1 else 0.62
            pts = [(j + 4 * bulge * t * (1 - t), y0 + (y1 - y0) * t) for t in [i / 24 for i in range(25)]]
            b.curve(pts, color="series1" if (u, v) == (1, 2) else "series2", width=1.2)
        b.label((j, 5.0), str(j), pos="center", size="footnotesize", color="muted")
    for i in range(1, 5):
        b.label((0.4, 5 - i), str(i), pos="center", size="footnotesize", color="muted")
    for k, p in enumerate(PAIRS):
        y = 4.4 - 0.76 * k
        c.label((0.3, y), f"{p[0]}{p[1]}", pos="center", size="footnotesize")
        for t in range(COUNT[p]):
            col = "series1" if p == (1, 2) else "series2"
            c.region(cell(1.1 + 0.75 * t, y, 0.56), color=col, k=0.35)
        c.label((3.2, y), str(COUNT[p]), pos="center", size="footnotesize")
