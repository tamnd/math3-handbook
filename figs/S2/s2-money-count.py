"""S2, Chapter 10, fig:money-count. Count a purse from the biggest piece: 50, 20, 10, 10, 5, 2, 1, with the running total 50, 70, 80, 90, 95, 97, 98 under each piece.

Method: money_row() of the chapter helper s2money; the running totals in the accent under each piece. The code checks the last total 98.
"""
from itertools import accumulate

from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row

PURSE = (50, 20, 10, 10, 5, 2, 1)


ALT = ("A row of money from the biggest piece to the smallest: a 50 note, a 20 note, and the coins 10, 10, 5, 2 and "
       "1. Under them, the running totals read 50, 70, 80, 90, 95, 97 and 98.")


@figure("s2-money-count", size=(FULL, 1.3), alt=ALT)
def count(c):
    kid(c)
    totals = list(accumulate(PURSE))
    check("total", totals[-1], 98)
    xs = money_row(c, PURSE, 0.0, 0.0, gap=0.16)
    for x, t in zip(xs, totals):
        c.label((x, -0.6), str(t), pos="below", color="accent", size="large", math=False)
