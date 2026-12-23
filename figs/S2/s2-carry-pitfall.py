"""S2, Chapter 4, fig:carry-pitfall. Two wrong answers to 47 + 26: (a) 613, with the whole 13 written under the ones and the tens; (b) 63, with the carried ten left out. The right answer is 73.

Method: columns() of the kit with three columns in both panels, so that the two panels have the same frame. The code checks the two errors: 6 and 13 side by side make 613, 4 + 2 = 6 without the carry, and 47 + 26 = 73.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("Two copies of 47 plus 26 in columns, side by side. (a) Ben: 613 under the line. (b) Kim: 63 under the line.")


@figure("s2-carry-pitfall", size=(FULL * 0.6, 2.2), panels=2, alt=ALT)
def pitfall(a, b):
    kid(a)
    kid(b)
    check("right", 47 + 26, 73)
    check("(a)", int(str(4 + 2) + str(7 + 6)), 613)
    columns(a, ["47", "26"], "+", "613", ncols=3)
    a.caption = "Ben: 613"
    check("(b)", 10 * (4 + 2) + (7 + 6 - 10), 63)
    columns(b, ["47", "26"], "+", "63", ncols=3)
    b.caption = "Kim: 63"
