"""Helpers for the area models of S6 Chapter 5. A helper module, not a figure.

area_grid() draws unit squares of 10 x 10 cells side by side and shades a rectangle of cells from the bottom left
corner: cols x rows cells, so a product of tenths is a count of hundredths. Columns that are only in the first number
are tinted light, rows that are only in the second number are hatched, and the cells in both are shaded.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s6 import LIGHT, SHADE, THIN, hatch, rect  # noqa: E402


def area_grid(c, cols, rows, squares=1, at=(0.0, 0.0), w=2.4, bands=True, outline=1.1):
    """`squares` unit squares of 10 x 10 cells in a row, each w wide. The cells in the first `cols` columns and the
    bottom `rows` rows are shaded. With bands, the other cells of those columns are tinted light and the other cells
    of those rows are hatched. Gives back the cell size."""
    assert 0 <= cols <= 10 * squares and 0 <= rows <= 10
    x0, y0 = at
    s = w / 10
    for k in range(10 * squares):
        for r in range(10):
            x, y = x0 + k * s, y0 + r * s
            in_c, in_r = k < cols, r < rows
            if in_c and in_r:
                rect(c, x, y, x + s, y + s, fill=SHADE, width=THIN)
            elif in_c and bands:
                rect(c, x, y, x + s, y + s, fill=LIGHT, width=THIN)
            elif in_r and bands:
                rect(c, x, y, x + s, y + s, fill="white", width=THIN)
                hatch(c, x, y, x + s, y + s, step=s / 2.2)
            else:
                rect(c, x, y, x + s, y + s, fill="white", width=THIN)
    for q in range(squares):
        rect(c, x0 + q * w, y0, x0 + (q + 1) * w, y0 + w, fill=None, width=outline)
    return s
