"""S2, Chapter 6, fig:col-line-up. 307 + 46 written in two ways: (a) wrong, with 46 put under the left of 307, so that it counts as 460 and the sum is 767; (b) right, with the ones under the ones, and the sum 353.

Method: columns() of the kit with three columns in both panels; in (a) the second row has a blank in the ones place. The code checks 307 + 460 = 767 and 307 + 46 = 353.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("(a) Wrong: 307 with 46 written under its 3 and 0, and 767 under the line. (b) Right: 307 with 46 written "
       "under its 0 and 7, a small carried 1 over the tens, and 353 under the line.")


@figure("s2-col-line-up", size=(FULL * 0.6, 2.2), panels=2, alt=ALT)
def line_up(a, b):
    kid(a)
    kid(b)
    check("(a)", 307 + 460, 767)
    columns(a, ["307", "46 "], "+", "767", ncols=3)
    a.caption = "wrong"
    check("(b)", 307 + 46, 353)
    columns(b, ["307", "46"], "+", "353", ncols=3, carries={1: "1"})
    b.caption = "right"
