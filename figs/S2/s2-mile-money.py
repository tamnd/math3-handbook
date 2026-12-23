"""S2, milestone check, fig:s2-mile-money. A purse to count: a 50 note, a 20 note, and the coins 10, 5, 2 and 2, worth 89 in all.

Method: money_row() of the Chapter 10 helper s2money, from the biggest piece to the smallest. The code checks the sum 89 of the answers.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row

PURSE = (50, 20, 10, 5, 2, 2)


ALT = ("A row of money from the biggest to the smallest: a 50 note, a 20 note, and the coins 10, 5, 2 and 2.")


@figure("s2-mile-money", size=(FULL, 1.1), alt=ALT)
def money(c):
    kid(c)
    check("purse", sum(PURSE), 89)
    money_row(c, PURSE, 0.0, 0.0, gap=0.2)
