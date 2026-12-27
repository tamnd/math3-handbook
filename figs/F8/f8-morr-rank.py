"""F8, Chapter 10, fig:morr-rank. A set of rank 2 as infinitely many rows of rank 1.

The points stand on a grid, and two points are equivalent if they have the same second number. The program checks that
the rows that are drawn are disjoint, and that each has the same number of points.
"""

from mhb.figlib import FULL, figure, tint

ROWS, COLS = 5, 9
CLASSES = [{(i, j) for i in range(COLS)} for j in range(ROWS)]
assert all(not (CLASSES[a] & CLASSES[b]) for a in range(ROWS) for b in range(a))
assert all(len(k) == COLS for k in CLASSES) and (ROWS, COLS) == (5, 9)

ALT = ("Five shaded rows of nine dots each, one row above the other. Each row ends with three dots to the right, and "
       "three dots below the last row show that the rows go on. A label names the first row a class of rank 1, and a "
       "brace at the right end takes all rows together as the set of rank 2.")


@figure("f8-morr-rank", size=(FULL * 0.72, 2.0), alt=ALT)
def rank(c):
    dx, dy = 0.42, 0.42
    for j in range(ROWS):
        y = -j * dy
        c.rounded_rect(-0.22, y - 0.14, (COLS + 0.75) * dx, y + 0.14, 0.14, fill=tint("accent", 0.85),
                       color=tint("accent", 0.5), width=0.5)
        for i in range(COLS):
            c.point((i * dx, y), r=1.7, color="accent")
        c.label(((COLS + 0.1) * dx, y), r"\cdots", pos="center", size="footnotesize")
    c.label((4 * dx, -ROWS * dy + 0.02), r"\vdots", pos="center", size="footnotesize")
    c.text((-0.3, 0), "a class, rank 1", pos="left", size="footnotesize")
    end = (COLS + 0.75) * dx + 0.1
    c.brace((end, 0.16), (end, -(ROWS - 1) * dy - 0.16), "the set, rank 2", math=False, size="footnotesize")
