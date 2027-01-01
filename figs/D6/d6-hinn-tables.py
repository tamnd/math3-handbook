"""D6, Chapter 3, fig:hinn-tables. The four contingency tables with row sums (2, 2) and column sums (2, 1, 1),
and their transposes.

The program lists all 2 x 3 tables of integers >= 0 with row sums (2, 2) and column sums (2, 1, 1), and all
3 x 2 tables with row sums (2, 1, 1) and column sums (2, 2). It checks that there are four of each and that the
transpose maps the first set onto the second.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint


def tables(rows, cols):
    out = []
    for flat in product(range(max(rows) + 1), repeat=len(rows) * len(cols)):
        t = tuple(tuple(flat[i * len(cols) + j] for j in range(len(cols))) for i in range(len(rows)))
        if all(sum(t[i]) == rows[i] for i in range(len(rows))) and all(
                sum(t[i][j] for i in range(len(rows))) == cols[j] for j in range(len(cols))):
            out.append(t)
    return out


def transpose(t):
    return tuple(tuple(t[i][j] for i in range(len(t))) for j in range(len(t[0])))


TOP = tables((2, 2), (2, 1, 1))
TOP.sort(reverse=True)
BOTTOM = [transpose(t) for t in TOP]
assert len(TOP) == 4
assert sorted(BOTTOM) == sorted(tables((2, 1, 1), (2, 2)))
assert all(transpose(transpose(t)) == t for t in TOP)

S = 0.3  # side of a cell
STEP = 1.45

ALT = ("Two rows of small grids filled with the numbers 0, 1 and 2. The top row has four grids of two rows and "
       "three columns: every row sum is 2 and the column sums are 2, 1, 1, written at the right and below in grey. "
       "The bottom row has four grids of three rows and two columns, the transposes of the grids above them, with "
       "row sums 2, 1, 1 and column sums 2, 2. Cells that are not 0 are shaded, darker for 2.")


def grid(c, x0, y0, t):
    nr, nc = len(t), len(t[0])
    for i in range(nr):
        for j in range(nc):
            x, y = x0 + j * S, y0 - i * S
            v = t[i][j]
            fill = "white" if v == 0 else tint("accent", 0.7 if v == 1 else 0.35)
            c.rounded_rect(x, y - S, x + S, y, 0.0, fill=fill, color="ink", width=style.CTRL)
            c.label((x + S / 2, y - S / 2), str(v), pos="center", size="small")
        c.label((x0 + nc * S + 0.08, y0 - i * S - S / 2), str(sum(t[i])), pos="right", size="footnotesize",
                color="muted")
    for j in range(nc):
        s = sum(t[i][j] for i in range(nr))
        c.label((x0 + j * S + S / 2, y0 - nr * S - 0.12), str(s), pos="center", size="footnotesize",
                color="muted")


@figure("d6-hinn-tables", size=(FULL * 0.85, 2.3), alt=ALT)
def tables_figure(c):
    for k, t in enumerate(TOP):
        grid(c, k * STEP, 0.0, t)
    for k, t in enumerate(BOTTOM):
        grid(c, k * STEP + 0.15, -1.05, t)
