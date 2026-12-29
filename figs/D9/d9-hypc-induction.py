"""D9, Chapter 6, fig:hypc-induction. A function on Omega_1 x Omega_2 with Omega_1 = {-1,1}^2 (four columns) and
Omega_2 = {-1,1} (two rows), drawn as a table of eight dots. A tinted box marks one column, where T_2 acts with x
fixed, and a second box marks one row, where T_1 acts with y fixed.

The program checks that the table has 2^3 = 8 dots, one for each point of {-1,1}^3, and that the two boxes meet
in exactly one dot.
"""

from itertools import product

from mhb.figlib import figure, style

COLS = list(product([1, -1], repeat=2))
ROWS = [1, -1]
DOTS = [(i, j) for i in range(len(COLS)) for j in range(len(ROWS))]
assert len(DOTS) == 8 == len(set(product(COLS, ROWS)))
COL, ROW = 2, 0
BOXC = [(COL - 0.3, -0.35), (COL + 0.3, -0.35), (COL + 0.3, 1.35), (COL - 0.3, 1.35)]
BOXR = [(-0.4, ROW - 0.25), (3.4, ROW - 0.25), (3.4, ROW + 0.25), (-0.4, ROW + 0.25)]
inside = [d for d in DOTS if abs(d[0] - COL) < 0.3 and abs((1 - d[1]) - ROW) < 0.25]
assert len(inside) == 1


def name(x):
    return "(" + ", ".join("1" if v == 1 else "-1" for v in x) + ")"


ALT = ("A table of eight dots in four columns and two rows. The columns are the points (1, 1), (1, -1), (-1, 1) "
       "and (-1, -1) of the first factor, and the rows are y = 1 and y = -1. A tinted box around the third column "
       "is marked T_2, acting in y. A tinted box around the lower row is marked T_1, acting in x.")


@figure("d9-hypc-induction", size=(3.6, 1.9), aspect="auto", alt=ALT)
def induction(c):
    c.region(BOXC, color="series2", k=style.REGION)
    c.region(BOXR, color="series1", k=style.REGION)
    for i, j in DOTS:
        c.point((i, 1 - j))
    for i, x in enumerate(COLS):
        c.label((i, -0.55), name(x), pos="center", size="footnotesize")
    for j, y in enumerate(ROWS):
        c.label((-0.6, 1 - j), "y = " + str(y), pos="left", size="footnotesize")
    c.label((COL, 1.55), r"T_2 \text{ in } y", pos="center", size="footnotesize")
    c.label((3.6, 1 - ROW - 1), r"T_1 \text{ in } x", pos="right", size="footnotesize")
