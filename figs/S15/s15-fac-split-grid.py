"""S15, Chapter 5, fig:fac-split-grid.

The grid of 6x^2 + 7x - 3 after the split 7x = 9x - 2x: columns 2x and 3, rows 3x and -1; cells 6x^2, 9x, -2x,
-3. The two cells of the split are shaded. Checked with the coefficients of the products.
"""
from mhb.figlib import HALF, figure, style

COLS = [(2, 1), (3, 0)]    # (coefficient, power of x)
ROWS = [(3, 1), (-1, 0)]
cells = {(i, j): (r[0] * k[0], r[1] + k[1]) for i, r in enumerate(ROWS) for j, k in enumerate(COLS)}
assert cells[(0, 0)] == (6, 2) and cells[(0, 1)][0] + cells[(1, 0)][0] == 7 and cells[(1, 1)] == (-3, 0)
assert cells[(0, 1)] == (9, 1) and cells[(1, 0)] == (-2, 1)
W, H = 1.2, 0.7


def mono(a, n):
    s = "-" if a < 0 else ""
    a = abs(a)
    if n == 0:
        return s + str(a)
    return s + ("" if a == 1 else str(a)) + ("x" if n == 1 else f"x^{n}")


@figure("s15-fac-split-grid", size=(HALF, 1.4), alt="A grid of two rows and two columns. Above the columns are 2x and 3; left of the rows are 3x and minus 1. The cells are 6x squared, 9x, minus 2x and minus 3; the cells 9x and minus 2x are shaded.")
def split_grid(c):
    for i in range(2):
        for j in range(2):
            x0, y0 = j * W, (1 - i) * H
            split = (i, j) in ((0, 1), (1, 0))
            c.region([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], color="accent",
                     k=0.8 if split else 0.96, edge="ink")
            c.label((x0 + W / 2, y0 + H / 2), mono(*cells[(i, j)]), pos="center", size="footnotesize")
    for j, k in enumerate(COLS):
        c.label((j * W + W / 2, 2 * H), mono(*k), pos="above", size="footnotesize", color="accent")
    for i, r in enumerate(ROWS):
        c.label((0, (1 - i) * H + H / 2), mono(*r), pos="left", size="footnotesize", color="accent")
