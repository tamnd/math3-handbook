"""S2, Chapter 10, fig:money-bar. Kim buys the ball (46) and the book (38): a bar of two parts with the whole ? over a brace.

Method: bar() of the school kit with the parts in proportion. The code checks the whole 84.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid

from s2kit import check

PARTS = (46, 38)
U = 0.04


@figure("s2-money-bar", size=(WIDE, 1.2))
def money_bar(c):
    kid(c)
    check("whole", sum(PARTS), 84)
    bar(c, list(PARTS), ["ball 46", "book 38"], unit=U, total="?", math=False)
