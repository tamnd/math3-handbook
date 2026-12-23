"""S2, Chapter 4, fig:carry-new-place. Two sums in columns where one carry leads to the next: (a) 85 + 47 = 132, where the carried hundred is the first digit of the answer; (b) 365 + 35 = 400, with a carry over the tens and over the hundreds, and two zeros in the answer.

Method: columns() of the kit with three columns in both panels, so the frames are the same, and the carries. The code checks the places of both sums.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("Two sums in columns, side by side, each with a small carried 1 over the tens and over the hundreds. (a) 85 "
       "plus 47, with 132 under the line. (b) 365 plus 35, with 400 under the line.")


@figure("s2-carry-new-place", size=(FULL * 0.6, 2.3), panels=2, alt=ALT)
def new_place(a, b):
    kid(a)
    kid(b)
    check("(a) ones", 5 + 7, 12)
    check("(a) tens", 1 + 8 + 4, 13)
    check("(a)", 85 + 47, 132)
    columns(a, ["85", "47"], "+", "132", carries={1: "1", 2: "1"}, ncols=3)
    a.caption = "85 + 47"
    check("(b) ones", 5 + 5, 10)
    check("(b) tens", 1 + 6 + 3, 10)
    check("(b) hundreds", 1 + 3, 4)
    check("(b)", 365 + 35, 400)
    columns(b, ["365", "35"], "+", "400", carries={1: "1", 2: "1"}, ncols=3)
    b.caption = "365 + 35"
