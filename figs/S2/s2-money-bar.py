"""S2, Chapter 10, fig:money-bar. Kim buys the ball (46) and the book (38): a bar of two parts with the whole ? over a brace.

Method: bar() of the school kit with the parts in proportion. The code checks the whole 84.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import bar, kid

from s2kit import check

PARTS = (46, 38)
U = 0.04


ALT = ("One bar cut into two parts: a shaded part ball 46 on the left and a shorter part book 38 on the right. A "
       "brace over the whole bar has a question mark.")


@figure("s2-money-bar", size=(WIDE, 1.2), alt=ALT)
def money_bar(c):
    kid(c)
    check("whole", sum(PARTS), 84)
    bar(c, list(PARTS), ["ball 46", "book 38"], unit=U, total="?", math=False)
