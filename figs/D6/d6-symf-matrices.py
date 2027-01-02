"""D6, Chapter 2, fig:symf-matrices. The 0-1 matrices with row sums (2, 1) and column sums (1, 1, 1) or (2, 1).

The program lists all 0-1 matrices with two rows, three columns and row sums (2, 1), keeps those with the
column sums (1, 1, 1) and (2, 1, 0), and checks that there are 3 and 1 of them. These are the coefficients
of m_111 and m_21 in e_21 = m_21 + 3 m_111.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint

ALL = [((a, b, c), (d, e, f)) for a, b, c, d, e, f in product((0, 1), repeat=6)]
ROWS21 = [m for m in ALL if sum(m[0]) == 2 and sum(m[1]) == 1]


def cols(m):
    return tuple(m[0][j] + m[1][j] for j in range(3))


LEFT = [m for m in ROWS21 if cols(m) == (1, 1, 1)]
RIGHT = [m for m in ROWS21 if cols(m) == (2, 1, 0)]
assert len(LEFT) == 3 and len(RIGHT) == 1
assert RIGHT[0] == ((1, 1, 0), (1, 0, 0))  # the diagram of (2, 1)
LEFT.sort(key=lambda m: m[1], reverse=True)

S = 0.3  # side of a cell

ALT = ("Four small grids of two rows and three columns, filled with 0 and 1. Row sums 2 and 1 are written at the "
       "right of each grid and column sums below. The first three grids have column sums 1, 1, 1: the single 1 of "
       "the second row is in column 1, 2 or 3, and the first row has ones in the other two columns. The last grid, "
       "set apart, has column sums 2, 1, 0: ones at the first two places of row 1 and the first place of row 2, the "
       "shape of the diagram of (2, 1). Cells with a 1 are shaded.")


def grid(c, x0, m):
    for i in range(2):
        for j in range(3):
            x, y = x0 + j * S, -i * S
            one = m[i][j] == 1
            c.rounded_rect(x, y - S, x + S, y, 0.0, fill=tint("accent", 0.45) if one else "white", color="ink",
                           width=style.CTRL)
            c.label((x + S / 2, y - S / 2), str(m[i][j]), pos="center", size="small")
        c.label((x0 + 3 * S + 0.08, -i * S - S / 2), str(sum(m[i])), pos="right", size="footnotesize",
                color="muted")
    for j, s in enumerate(cols(m)):
        c.label((x0 + j * S + S / 2, -2 * S - 0.12), str(s), pos="center", size="footnotesize", color="muted")


@figure("d6-symf-matrices", size=(FULL * 0.8, 1.2), alt=ALT)
def matrices(c):
    for k, m in enumerate(LEFT):
        grid(c, k * 1.25, m)
    c.segment((3 * 1.25 + 0.05, 0.1), (3 * 1.25 + 0.05, -2 * S - 0.25), color="muted", width=style.CONSTR)
    grid(c, 3 * 1.25 + 0.45, RIGHT[0])
