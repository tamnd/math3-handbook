"""S2, Chapter 10, fig:money-opening. Ben empties his money box: two coins of 10, two of 5, two of 2 and one of 1. A toy car in the shop has a price tag of 35. Is his money enough?

Method: money_row() and tag() and toy_car() of the chapter helper s2money; the coins in a row on the left, the car with its tag on the right. The code checks that the coins make 35.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row, tag, toy_car

COINS = (10, 10, 5, 5, 2, 2, 1)


ALT = ("On the left, Ben's coins in a row: 10, 10, 5, 5, 2, 2 and 1. On the right, the toy car with a price tag of "
       "35.")


@figure("s2-money-opening", size=(FULL, 1.5), alt=ALT)
def opening(c):
    kid(c)
    check("coins", sum(COINS), 35)
    xs = money_row(c, COINS, 0.0, 0.0)
    c.text(((xs[0] + xs[-1]) / 2, -0.75), "Ben's coins", size="large")
    toy_car(c, 8.2, -0.5, s=1.0)
    tag(c, (11.3, 0.15), "35")
    c.segment((10.2, 0.0), (10.8 - 0.28, 0.15), color="ink", width=0.4)
    c.text((9.2, -0.95), "the toy car", size="large")
