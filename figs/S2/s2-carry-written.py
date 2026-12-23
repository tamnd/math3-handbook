"""S2, Chapter 4, fig:carry-written. 47 + 26 written down: (a) a place value chart after the carry, with 7 tens (the carried ten white) and 3 ones; (b) the sum in columns, with the carried 1 over the tens and the answer 73.

Method: place_chart() of the kit with the counts (0, 7, 3), and only the tens and ones digits under it; columns() with carries. The code checks 7 + 6 = 13, so 3 ones and 1 carried ten, and 1 + 4 + 2 = 7 tens.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns, place_chart


ALT = ("(a) A place value chart with the columns hundreds, tens and ones: the hundreds are empty, the tens hold 7 "
       "rods, the last one white, and the ones hold 3 small cubes; under it are the digits 7 and 3. (b) 47 plus 26 "
       "in columns, with a small carried 1 over the tens and 73 under the line.")


@figure("s2-carry-written", size=(FULL, 1.9), panels=2, ratios=(1.3, 0.6), alt=ALT)
def written(a, b):
    kid(a)
    kid(b)
    check("ones", 7 + 6, 13)
    check("tens", 1 + 4 + 2, 7)
    mids = place_chart(a, 0, 7, 3, colw=(1.2, 1.9, 1.4), h=1.9, u=0.14, digits=False, new=(0, 1, 0))
    a.label((mids[1], -0.15), "7", pos="below", size="large", gap=2)
    a.label((mids[2], -0.15), "3", pos="below", size="large", gap=2)
    a.caption = "after the carry"
    check("sum", 47 + 26, 73)
    columns(b, ["47", "26"], "+", "73", carries={1: "1"})
    b.caption = "in columns"
