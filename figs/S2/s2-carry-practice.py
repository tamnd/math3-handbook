"""S2, Chapter 4, fig:carry-practice. Ben's work for three sums: (a) 56 + 37 = 813 (wrong: 13 written whole); (b) 148 + 235 = 373 (wrong: the carried ten left out); (c) 264 + 158 = 422 with two carries (right).

Method: columns() of the kit with three columns in each panel, so the frames are the same. The code checks the right answers 93, 383 and 422, and the two errors.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("Three sums in columns, side by side. (a) 56 plus 37, with 813 under the line. (b) 148 plus 235, with 373 "
       "under the line. (c) 264 plus 158, with a small carried 1 over the hundreds and over the tens, and 422 under "
       "the line.")


@figure("s2-carry-practice", size=(FULL * 0.8, 2.3), panels=3, alt=ALT)
def practice(a, b, c):
    for p in (a, b, c):
        kid(p)
    check("(a) right", 56 + 37, 93)
    check("(a) Ben", int(str(5 + 3) + str(6 + 7)), 813)
    columns(a, ["56", "37"], "+", "813", ncols=3, carries={})
    check("(b) right", 148 + 235, 383)
    check("(b) Ben", 100 * (1 + 2) + 10 * (4 + 3) + (8 + 5 - 10), 373)
    columns(b, ["148", "235"], "+", "373", ncols=3)
    check("(c) right", 264 + 158, 422)
    columns(c, ["264", "158"], "+", "422", carries={1: "1", 2: "1"}, ncols=3)
