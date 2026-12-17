"""A6, Chapter 1, fig:lmod-rows-columns. One matrix acting on columns from the left and on rows from the right.

Left: A times a column v; the first row of A and the first entry of Av are shaded, since that entry is the first row
of A times v. Right: a row u times A; the first column of A and the first entry of uA are shaded. Under the panels:
doing A and then B gives BAv on columns and uAB on rows. The program checks these rules with numbers.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

rng = np.random.default_rng(1)
A, B = rng.integers(-3, 4, (3, 3)), rng.integers(-3, 4, (3, 3))
v, u = rng.integers(-3, 4, 3), rng.integers(-3, 4, 3)
assert (A @ v)[0] == A[0] @ v and (u @ A)[0] == u @ A[:, 0]     # entry = row times v, u times column
assert (B @ (A @ v) == (B @ A) @ v).all() and ((u @ A) @ B == u @ (A @ B)).all()

ALT = ("Two panels. Left: a three by three grid A, a column v of three cells, an equals sign and a column Av; the "
       "top row of A and the top cell of Av are shaded. Below: first A, then B gives B A v. Right: a row u of three "
       "cells, the grid A, an equals sign and a row uA; the left column of A and the left cell of uA are shaded. "
       "Below: first A, then B gives u A B.")

S = 0.36


def grid(c, x, y, rows, cols, name, shade=None):
    """A grid of cells with its top left corner at (x, y). shade lists the cells to fill."""
    for i in range(rows):
        for j in range(cols):
            fill = tint("accent", 0.7) if shade and (i, j) in shade else "white"
            c.path([(x + j * S, y - i * S), (x + (j + 1) * S, y - i * S), (x + (j + 1) * S, y - (i + 1) * S),
                    (x + j * S, y - (i + 1) * S)], closed=True, fill=fill, color="ink", width=0.5)
    c.label((x + cols * S / 2, y), name, pos="above")


@figure("a6-lmod-rows-columns", size=(FULL, 1.8), panels=2, share=True, alt=ALT)
def rows_columns(a, b):
    grid(a, 0, 0, 3, 3, "A", {(0, 0), (0, 1), (0, 2)})
    grid(a, 1.3, 0, 3, 1, "v")
    a.label((1.95, -1.5 * S), "=", pos="center")
    grid(a, 2.25, 0, 3, 1, "Av", {(0, 0)})
    a.label((1.3, -1.55), r"A,\ \text{then } B:\ BAv", pos="center")
    a.caption = "columns: a left module"
    grid(b, 0, -S, 1, 3, "u")
    grid(b, 1.3, 0, 3, 3, "A", {(0, 0), (1, 0), (2, 0)})
    b.label((2.65, -1.5 * S), "=", pos="center")
    grid(b, 2.95, -S, 1, 3, "uA", {(0, 0)})
    b.label((2.0, -1.55), r"A,\ \text{then } B:\ uAB", pos="center")
    b.caption = "rows: a right module"
