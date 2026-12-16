"""P2, Chapter 11, fig:anova-two-way-table (05-anova-two-way.md). A 3 by 4 table of cell means split into four parts.

The made-up table is the sum of the grand mean 20, the row effects (-2, 0, 2), the column effects (-3, -1, 1, 3) and
interactions with zero row and column sums. The program checks that the parts are the means, the row and column
deviations and the residual of the table, and that each cell is the sum of its parts.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

G = np.array([[1.0, 0, -1, 0], [0, 0, 0, 0], [-1, 0, 1, 0]])
ROW, COL = np.array([-2.0, 0, 2]), np.array([-3.0, -1, 1, 3])
CELL = 20 + ROW[:, None] + COL[None, :] + G
assert CELL.mean() == 20 and np.allclose(CELL.mean(axis=1) - 20, ROW) and np.allclose(CELL.mean(axis=0) - 20, COL)
assert np.allclose(CELL - CELL.mean(axis=1, keepdims=True) - CELL.mean(axis=0, keepdims=True) + 20, G)
assert np.allclose(G.sum(axis=0), 0) and np.allclose(G.sum(axis=1), 0)
ALT = ("Five small tables joined by an equals sign and plus signs. The 3 by 4 table of cell means, from 16 to 25, "
       "equals the grand mean 20, plus the column of row effects -2, 0, 2, plus the row of column effects -3, -1, 1, "
       "3, plus the 3 by 4 table of interactions with entries 1, 0, -1 and 0 that add to 0 along rows and columns.")


def table(c, x0, y0, m, color="ink", cap=""):
    rows, cols = m.shape
    for i in range(rows + 1):
        c.segment((x0, y0 - i), (x0 + cols, y0 - i), color="light", width=style.GRID)
    for j in range(cols + 1):
        c.segment((x0 + j, y0), (x0 + j, y0 - rows), color="light", width=style.GRID)
    for i in range(rows):
        for j in range(cols):
            c.label((x0 + j + 0.5, y0 - i - 0.5), f"{m[i, j]:g}", pos="center", size="scriptsize", color=color)
    if cap:
        c.text((x0 + cols / 2, y0), cap, pos="above", size="scriptsize", color="muted")


@figure("p2-anova-two-way-table", size=(FULL, 1.5), aspect="equal", alt=ALT)
def twoway(c):
    table(c, 0, 3, CELL, cap="cell means")
    c.label((4.6, 1.5), "=", pos="center")
    table(c, 5.2, 2, np.array([[20.0]]), cap="grand")
    c.label((6.6, 1.5), "+", pos="center")
    table(c, 7.2, 3, ROW[:, None], color="series1", cap="rows")
    c.label((8.6, 1.5), "+", pos="center")
    table(c, 9.2, 2, COL[None, :], color="series2", cap="columns")
    c.label((13.6, 1.5), "+", pos="center")
    table(c, 14.2, 3, G, color="series3", cap="interactions")
