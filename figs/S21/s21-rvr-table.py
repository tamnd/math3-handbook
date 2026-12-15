"""S21, Chapter 11, fig:rvr-table (04-rvr-linearity.md).

The 6 deals of 3 cards to 3 pupils. Row: the deal (the card of pupil 1, 2, 3), the indicators I_1, I_2, I_3 of
"pupil i gets card i", and their sum X. Each indicator column has two 1s, so the X column adds to 6 and E(X) = 1.
"""
from itertools import permutations

from mhb.figlib import FULL, figure, tint

DEALS = list(permutations((1, 2, 3)))
ROWS = [(d, [int(d[i] == i + 1) for i in range(3)]) for d in DEALS]
assert all(sum(r[1][i] for r in ROWS) == 2 for i in range(3))
assert sum(sum(ind) for _, ind in ROWS) == 6 and sorted(sum(ind) for _, ind in ROWS) == [0, 0, 1, 1, 1, 3]
COLS = [0.0, 1.6, 2.4, 3.2, 4.3]
DY = 0.42


@figure("s21-rvr-table", size=(FULL * 0.6, 2.4), alt="A table with six rows, one for each deal of three cards: 123, 132, 213, 231, 312 and 321. The columns I1, I2 and I3 show 1 when that pupil gets their own card. The column X gives the sums 3, 1, 1, 0, 0 and 1. A bottom row gives the column totals 2, 2, 2 and 6.")
def table(c):
    heads = ["\\text{deal}", "I_1", "I_2", "I_3", "X"]
    for x, h in zip(COLS, heads):
        c.label((x, 0), h, pos="center", size="small")
    for r, (d, ind) in enumerate(ROWS):
        y = -(r + 1) * DY
        c.label((COLS[0], y), "".join(map(str, d)), pos="center", size="small")
        for k, v in enumerate(ind):
            if v:
                c.polygon([(COLS[k + 1] - 0.22, y - 0.17), (COLS[k + 1] + 0.22, y - 0.17),
                           (COLS[k + 1] + 0.22, y + 0.17), (COLS[k + 1] - 0.22, y + 0.17)],
                          fill=tint("accent", 0.6), color=None)
            c.label((COLS[k + 1], y), str(v), pos="center", size="small")
        c.label((COLS[4], y), str(sum(ind)), pos="center", size="small")
    y = -7 * DY - 0.1
    c.segment((-0.5, y + 0.25), (4.7, y + 0.25), color="ink")
    c.segment((-0.5, -0.25), (4.7, -0.25), color="ink")
    c.label((COLS[0], y), "\\text{total}", pos="center", size="small")
    for k in range(3):
        c.label((COLS[k + 1], y), "2", pos="center", size="small")
    c.label((COLS[4], y), "6", pos="center", size="small")
