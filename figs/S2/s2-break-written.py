"""S2, Chapter 5, fig:break-written. 52 - 17 written down: (a) a place value chart after the break, with 4 tens and 12 ones; (b) the subtraction in columns, with the 5 crossed out to 4 and the 2 crossed out to 12, and the answer 35.

Method: place_chart() of the kit with the counts (0, 4, 12) and the last 10 ones white, and only the tens and ones digits under it; columns() with crossed digits. The code checks 4 tens and 12 ones make 52, and 12 - 7 = 5, 4 - 1 = 3.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns, place_chart


ALT = ("(a) A place value chart with the columns hundreds, tens and ones: the hundreds are empty, the tens hold 4 "
       "rods and the ones hold 12 small cubes, 10 of them white; under it are the digits 4 and 12. (b) 52 minus 17 "
       "in columns, with the 5 crossed out to 4, the 2 crossed out to 12, and 35 under the line.")


@figure("s2-break-written", size=(FULL, 1.9), panels=2, ratios=(1.3, 0.6), alt=ALT)
def written(a, b):
    kid(a)
    kid(b)
    check("after the break", 10 * 4 + 12, 52)
    mids = place_chart(a, 0, 4, 12, colw=(1.2, 1.6, 1.7), h=1.9, u=0.14, digits=False, new=(0, 0, 10))
    a.label((mids[1], -0.15), "4", pos="below", size="large", gap=2)
    a.label((mids[2], -0.15), "12", pos="below", size="large", gap=2)
    a.caption = "after the break"
    check("ones", 12 - 7, 5)
    check("tens", 4 - 1, 3)
    columns(b, ["52", "17"], "-", "35", crossed={(0, 1): "4", (0, 0): "12"})
    b.caption = "in columns"
