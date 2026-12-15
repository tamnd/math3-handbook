"""S18, Chapter 8, fig:logl-table (05-logl-tables.md).

A four-figure table of log x for x = 2.00..2.99: rows 2.0..2.9, columns 0..9 (the second decimal). The cells for
2.47 (0.3927) and 2.86 (0.4564) are shaded.
"""
import math

from mhb.figlib import FULL, figure

ROWS = [2 + i / 10 for i in range(10)]
VAL = lambda r, j: f"{math.log10(round(r + j / 100, 2)):.4f}"[1:]
assert VAL(2.4, 7) == ".3927" and VAL(2.8, 6) == ".4564" and VAL(2.0, 0) == ".3010"
MARK = {(4, 7), (8, 6)}


@figure("s18-logl-table", size=(FULL, 2.0), aspect="auto", alt="A table with ten rows labelled 2.0 to 2.9 and ten columns labelled 0 to 9. Each cell holds four decimals of a common logarithm. The cell in row 2.4 and column 7 holds .3927, and the cell in row 2.8 and column 6 holds .4564; both are shaded.")
def fig(c):
    c.segment((-0.6, 10.5), (10.5, 10.5), color="ink", width=0.6)
    c.segment((0.5, 11.4), (0.5, 0.5), color="ink", width=0.6)
    c.text((0, 11), "$x$", size="scriptsize")
    for j in range(10):
        c.label((j + 1, 11), str(j), pos="center", size="scriptsize")
    for i, r in enumerate(ROWS):
        y = 10 - i
        c.label((0, y), f"{r:.1f}", pos="center", size="scriptsize")
        for j in range(10):
            if (i, j) in MARK:
                c.region([(j + 0.5, y - 0.5), (j + 1.5, y - 0.5), (j + 1.5, y + 0.5), (j + 0.5, y + 0.5)], color="accent")
            c.label((j + 1, y), VAL(r, j), pos="center", size="scriptsize", color="accent" if (i, j) in MARK else "ink")
