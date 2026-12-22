"""S2, Chapter 10, fig:money-ways. Three ways to make 25: (a) 10, 10 and 5; (b) 20 and 5; (c) five coins of 5. Way (b) uses the fewest pieces.

Method: money_row() of the chapter helper s2money, one row for each way, with the letter on the left and the number of pieces on the right. The code checks that each row makes 25.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check
from s2money import money_row

WAYS = (("(a)", (10, 10, 5)), ("(b)", (20, 5)), ("(c)", (5, 5, 5, 5, 5)))


ALT = ("Three rows of money, each with the count on the right. (a) The coins 10, 10 and 5: 3 pieces. (b) A 20 note "
       "and a 5 coin: 2 pieces, in colour. (c) Five coins of 5: 5 pieces.")


@figure("s2-money-ways", size=(FULL, 2.4), alt=ALT)
def ways(c):
    kid(c)
    for i, (name, row) in enumerate(WAYS):
        check(name, sum(row), 25)
        y = -1.25 * i
        c.text((-0.5, y), name, size="large")
        money_row(c, row, 0.0, y, gap=0.2)
        n = len(row)
        c.text((6.4, y), f"{n} pieces", size="large", color="accent" if n == 2 else "ink")
