"""S2, Chapter 6, fig:col-practice. Kim's work for three sums: (a) 503 - 247 = 266 (wrong: the 0 was made 10 but not 9); (b) 635 + 287 = 922 (right, two carries); (c) 700 - 352 = 452 (wrong: the smaller digit taken from the bigger one in each place).

Method: columns() of the kit with three columns in each panel; (a) shows Kim's crossed digits. The code checks the right answers 256, 922 and 348, and Kim's two errors.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("Three sums in columns, side by side. (a) 503 minus 247, with the 5 crossed out to 4, the 0 to 10 and the 3 "
       "to 13, and 266 under the line. (b) 635 plus 287, with small carried 1s over the hundreds and the tens, and "
       "922 under the line. (c) 700 minus 352, with 452 under the line.")


@figure("s2-col-practice", size=(FULL * 0.85, 2.4), panels=3, alt=ALT)
def practice(a, b, c):
    for p in (a, b, c):
        kid(p)
    check("(a) right", 503 - 247, 256)
    check("(a) Kim", 100 * (4 - 2) + 10 * (10 - 4) + (13 - 7), 266)
    columns(a, ["503", "247"], "-", "266", crossed={(0, 2): "4", (0, 1): "10", (0, 0): "13"})
    check("(b) right", 635 + 287, 922)
    columns(b, ["635", "287"], "+", "922", carries={1: "1", 2: "1"})
    check("(c) right", 700 - 352, 348)
    check("(c) Kim", 100 * (7 - 3) + 10 * (5 - 0) + (2 - 0), 452)
    columns(c, ["700", "352"], "-", "452")
