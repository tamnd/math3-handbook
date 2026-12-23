"""S2, Chapter 10, fig:money-set. The money of this book: (a) the coins 1, 2, 5 and 10; (b) the notes 20, 50 and 100. Each piece shows its value.

Method: money_row() of the chapter helper s2money in two panels; a coin grows a little with its value, and a note is a card with a frame.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2money import money_row


ALT = ("(a) Coins: four round coins, 1, 2, 5 and 10, each a little bigger than the one before. (b) Notes: three "
       "notes, 20, 50 and 100.")


@figure("s2-money-set", size=(FULL, 1.3), panels=2, ratios=(1, 1.3), alt=ALT)
def money_set(a, b):
    for c in (a, b):
        kid(c)
        c.path([(-0.2, -0.75), (5.2, 0.75)], color=None)
    money_row(a, (1, 2, 5, 10), 0.0, 0.0, gap=0.3)
    a.caption = "coins"
    money_row(b, (20, 50, 100), 0.0, 0.0, gap=0.25)
    b.caption = "notes"
