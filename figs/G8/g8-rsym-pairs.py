"""G8, Chapter 11, fig:rsym-pairs.

Left: the table of the brackets of k and p, with one colour for k and one for p. Right: a symmetric 3 x 3 matrix with
trace 0 and a skew one, as squares of nine cells. Cells with the same entry, or with opposite entries, have the same
colour.

The program checks with random matrices that [k, k] and [p, p] are skew and [k, p] is symmetric.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

rng = np.random.default_rng(3)
for _ in range(20):
    x, y, u, v = rng.normal(size=(4, 3, 3))
    x, y, u, v = x + x.T, y + y.T, u - u.T, v - v.T
    for a, b, sign in ((u, v, -1), (x, y, -1), (u, x, 1)):
        c = a @ b - b @ a
        assert abs(c - sign * c.T).max() < 1e-12
KC, PC = "series1", "series2"
SYM = [["a", "x", "y"], ["x", "b", "z"], ["y", "z", "-a-b"]]
SKEW = [["0", "-x", "-y"], ["x", "0", "-z"], ["y", "z", "0"]]
SHARE = {"x": 0.45, "y": 0.62, "z": 0.8}
ALT = ("On the left a table with two rows and two columns. The cells on the diagonal have the letter k and the others the letter "
       "p. On the right two squares of nine cells: one with equal letters across the diagonal, and one with opposite signs "
       "across the diagonal and zeros on it.")


def cell(ax, x, y, s, fill, text, size=""):
    ax.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="ink", width=0.5, closed=True, fill=fill)
    ax.label((x + s / 2, y + s / 2), text, pos="center", size=size)


@figure("g8-rsym-pairs", size=(FULL, 1.75), panels=2, ratios=(1.0, 2.1), share=False, alt=ALT)
def picture(a, b):
    k, p = r"\mathfrak{k}", r"\mathfrak{p}"
    a.label((-0.5, 2.5), r"[\,\cdot\,,\cdot\,]", pos="center", size="footnotesize")
    for i, t in enumerate((k, p)):
        a.label((i + 0.5, 2.5), t, pos="center")
        a.label((-0.5, 1.5 - i), t, pos="center")
    for i in range(2):
        for j in range(2):
            col, t = (KC, k) if i == j else (PC, p)
            cell(a, j, 1 - i, 1.0, tint(col, 0.6), t)
    for x0, rows, col, name in ((0.0, SYM, PC, p), (4.6, SKEW, KC, k)):
        for i, row in enumerate(rows):
            for j, t in enumerate(row):
                share = SHARE.get(t.strip("-"))
                cell(b, x0 + j, 2 - i, 1.0, tint(col, share) if share else tint("muted", 0.93), t, size="footnotesize")
        b.label((x0 + 1.5, 3), r"\in " + name, pos="above", gap=4)
