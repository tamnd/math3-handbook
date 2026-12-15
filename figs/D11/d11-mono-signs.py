"""D11, Chapter 3, fig:mono-signs. A table of integers before and after the sign changes, with the sum rising.

A step changes the signs of all entries of a row or a column whose sum is negative. The method: the program starts
from a table of 3 rows and 4 columns with total -2, always takes the first row with a negative sum and otherwise the
first such column, and checks that the process stops after 4 steps with the totals -2, 2, 6, 14, 16, each step
raising the total by twice the absolute value of the sum it changed, and that at the end no row or column has a
negative sum.
"""

from mhb.figlib import FULL, figure, tint

START = [[1, -2, 3, -4], [-3, 2, 0, 1], [2, -1, -2, 1]]


def rows(t):
    return [sum(r) for r in t]


def cols(t):
    return [sum(t[i][j] for i in range(len(t))) for j in range(len(t[0]))]


def run(t):
    t = [r[:] for r in t]
    totals, flips = [sum(rows(t))], []
    while True:
        rs, cs = rows(t), cols(t)
        if all(v >= 0 for v in rs + cs):
            return t, totals, flips
        if any(v < 0 for v in rs):
            i = next(i for i, v in enumerate(rs) if v < 0)
            t[i] = [-x for x in t[i]]
            flips.append(("row", i, rs[i]))
        else:
            j = next(j for j, v in enumerate(cs) if v < 0)
            for i in range(len(t)):
                t[i][j] = -t[i][j]
            flips.append(("col", j, cs[j]))
        totals.append(sum(rows(t)))


END, TOTALS, FLIPS = run(START)
assert TOTALS == [-2, 2, 6, 14, 16]
assert all(TOTALS[k + 1] - TOTALS[k] == -2 * FLIPS[k][2] for k in range(len(FLIPS)))
assert END == [[1, 2, 3, 4], [3, 2, 0, 1], [2, 1, -2, -1]]
assert all(v >= 0 for v in rows(END) + cols(END))
CHANGED_ROWS = {i for kind, i, _ in FLIPS if kind == "row"}
CHANGED_COLS = {j for kind, j, _ in FLIPS if kind == "col"}
assert CHANGED_ROWS == {0, 2} and CHANGED_COLS == {0, 2}

ALT = ("Two tables of 3 rows and 4 columns with the row sums at the right and the column sums below. Left, the start: "
       "rows 1, -2, 3, -4 and -3, 2, 0, 1 and 2, -1, -2, 1, row sums -2, 0, 0, column sums 0, -1, 1, -2, total -2. "
       "Right, the end after 4 sign changes: rows 1, 2, 3, 4 and 3, 2, 0, 1 and 2, 1, -2, -1, row sums 10, 6, 0, "
       "column sums 6, 5, 1, 4, total 16. The rows 1 and 3 and the columns 1 and 3 are shaded on the right.")

D = 0.36


@figure("d11-mono-signs", size=(FULL, 1.7), panels=2, alt=ALT)
def signs(left, right):
    for c, t in ((left, START), (right, END)):
        rs, cs = rows(t), cols(t)
        for i, row in enumerate(t):
            for j, v in enumerate(row):
                x, y = j * D, -i * D
                shade = c is right and (i in CHANGED_ROWS or j in CHANGED_COLS)
                c.polygon([(x, y), (x + D, y), (x + D, y + D), (x, y + D)], color="ink", width=0.4,
                          fill=tint("accent", 0.75) if shade else "white")
                c.label((x + D / 2, y + D / 2), str(v), pos="center", size="footnotesize")
            c.label((4 * D + 0.12, -i * D + D / 2), str(rs[i]), pos="right", size="footnotesize", color="accent")
        for j, v in enumerate(cs):
            c.label((j * D + D / 2, -2 * D - 0.1), str(v), pos="below", size="footnotesize", color="accent")
        c.label((2 * D, -2 * D - 0.48), rf"\text{{total }} {{{sum(rs)}}}", pos="below", size="footnotesize")
