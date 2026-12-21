"""A9, Chapter 1, fig:lalg-heisenberg. The Heisenberg algebra as the strictly upper triangular 3 x 3 matrices.

The grid is a 3 x 3 matrix with x = E_12, y = E_23 and z = E_13 written in their places above the diagonal; the
diagonal and the places below it are grey, since n_3 has zeros there. Two arrows run from x and y to z for the one
nonzero bracket [x, y] = z. The program checks the brackets of the three matrix units.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint


def unit(i, j):
    m = np.zeros((3, 3), dtype=int)
    m[i - 1, j - 1] = 1
    return m


def br(a, b):
    return a @ b - b @ a


X, Y, Z = unit(1, 2), unit(2, 3), unit(1, 3)
assert (br(X, Y) == Z).all()
assert not br(X, Z).any() and not br(Y, Z).any()

ALT = ("A 3 by 3 grid. The diagonal and the cells below it are grey. Above the diagonal, the cell in row 1, column 2 "
       "holds x, the cell in row 2, column 3 holds y, and the cell in row 1, column 3 holds z. Curved arrows run "
       "from x and from y to z, marked [x, y] = z.")


@figure("a9-lalg-heisenberg", size=(WIDE, 2.2), alt=ALT)
def heisenberg(c):
    s = 0.7
    names = {(1, 2): "x", (2, 3): "y", (1, 3): "z"}
    for i in range(1, 4):
        for j in range(1, 4):
            x, y = (j - 1) * s, (3 - i) * s
            fill = tint("muted", 0.8) if j <= i else (tint("accent", 0.6) if (i, j) == (1, 3) else tint("accent", 0.85))
            c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=fill, color="muted", width=0.5)
            c.label((x + s / 2, y + s / 2), names.get((i, j), "0"), pos="center")
    cx, cy = 2.5 * s, 2.5 * s
    c.path([(1.5 * s, 3.05 * s), (2 * s, 3.35 * s), (cx - 0.05, 3.05 * s)], color="accent", arrow="->", smooth=True)
    c.path([(3.05 * s, 1.5 * s), (3.35 * s, 2 * s), (3.05 * s, cy - 0.05)], color="accent", arrow="->", smooth=True)
    c.label((3.4 * s, 2.9 * s), "[x, y] = z", pos="right", size="footnotesize")
