"""D7, Chapter 7, fig:sunf-product. The product of two copies of the family of two triangles, as a table with 36 cells.
Checked: the 36 unions are distinct, have four points each, and no three of them form a sunflower."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

ROWS = ["12", "13", "23", "45", "46", "56"]
COLS = ["ab", "ac", "bc", "de", "df", "ef"]
CELLS = [frozenset(r + c) for r in ROWS for c in COLS]
assert len(set(CELLS)) == 36 and all(len(s) == 4 for s in CELLS)
for x, y, z in combinations(CELLS, 3):
    core = x & y & z
    assert not (x & y == core and x & z == core and y & z == core)

ALT = ("A table with six rows 12, 13, 23, 45, 46, 56 and six columns ab, ac, bc, de, df, ef. Each of the 36 cells shows "
       "the union of its row and its column, such as 12ab. The row of 12 is shaded.")


@figure("d7-sunf-product", size=(FULL, 2.6), aspect="auto", alt=ALT)
def draw(c):
    c.region([(0, 5), (6, 5), (6, 6), (0, 6)], color="accent", k=style.REGION_STRONG)
    for i in range(7):
        c.segment((0, i), (6, i), color="muted", width=style.CTRL)
        c.segment((i, 0), (i, 6), color="muted", width=style.CTRL)
    for i, r in enumerate(ROWS):
        y = 5.5 - i
        c.label((-0.35, y), r, pos="center", color="accent" if i == 0 else "ink")
        for j, k in enumerate(COLS):
            c.label((j + 0.5, y), r + k, pos="center", size="footnotesize")
    for j, k in enumerate(COLS):
        c.label((j + 0.5, 6.45), k, pos="center")
