"""S2, Chapter 10, fig:money-game. The game Shop: the price is 23, the buyer pays with a note of 50, and the shopkeeper gives back the change 20, 5 and 2, which make 27.

Method: tag() and money_row() of the chapter helper s2money in three groups, with words above each group. The code checks that 23 + 27 = 50.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row, tag

CHANGE = (20, 5, 2)


ALT = ("Three groups from left to right: price, a tag reading 23; paid, a 50 note; and change: 27, a 20 note and "
       "the coins 5 and 2.")


@figure("s2-money-game", size=(FULL, 1.2), alt=ALT)
def game(c):
    kid(c)
    check("change", 23 + sum(CHANGE), 50)
    tag(c, (0.5, 0), "23")
    c.text((0.5, 0.75), "price", size="large")
    money_row(c, (50,), 1.9, 0.0)
    c.text((2.65, 0.75), "paid", size="large")
    xs = money_row(c, CHANGE, 4.5, 0.0, gap=0.16)
    c.text(((xs[0] + xs[-1]) / 2, 0.75), "change: 27", size="large", color="accent")
