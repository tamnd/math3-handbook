"""S2, Chapter 10, fig:money-practice. Three purses to count: (a) 10, 10, 10, 5, 1; (b) 50, 20, 2, 2, 2; (c) 100, 50, 20, 10, 5, 5.

Method: money_row() of the chapter helper s2money, one row for each purse with its letter on the left. The code checks the totals 36, 76 and 190 of the solutions.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row

PURSES = (("(a)", (10, 10, 10, 5, 1), 36), ("(b)", (50, 20, 2, 2, 2), 76), ("(c)", (100, 50, 20, 10, 5, 5), 190))


@figure("s2-money-practice", size=(FULL, 2.4))
def practice(c):
    kid(c)
    for i, (name, row, total) in enumerate(PURSES):
        check(name, sum(row), total)
        y = -1.15 * i
        c.text((-0.5, y), name, size="large")
        money_row(c, row, 0.0, y, gap=0.16)
