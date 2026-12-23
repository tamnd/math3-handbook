"""S2, Chapter 6, fig:col-sub-steps. 724 - 358 in columns, one place at a time: (a) the ones: 4 is less than 8, so break a ten: the 2 tens become 1 and the 4 ones become 14, and 14 - 8 = 6; (b) the tens: 1 is less than 5, so break a hundred: the 7 becomes 6 and the tens become 11, and 11 - 5 = 6; (c) the hundreds, 6 - 3 = 3. The place that is worked on is tinted.

Method: columns() of the kit with crossed digits, mark and hide. In (b) and (c) the tens show only their last value, 11. The code checks each step and the answer 366.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("724 minus 358 in columns, three times side by side, with one column tinted each time. (a) Ones tinted: the "
       "2 is crossed out to 1 and the 4 to 14, and the answer shows 6. (b) Tens tinted: the 7 is crossed out to 6 "
       "and the tens now show 11, and the answer shows 66. (c) Hundreds tinted: the full answer 366.")


@figure("s2-col-sub-steps", size=(FULL * 0.85, 2.4), panels=3, alt=ALT)
def steps(a, b, c):
    for p in (a, b, c):
        kid(p)
    check("ones", 14 - 8, 6)
    check("tens", 11 - 5, 6)
    check("hundreds", 6 - 3, 3)
    check("after the breaks", 100 * 6 + 10 * 11 + 14, 724)
    check("answer", 724 - 358, 366)
    columns(a, ["724", "358"], "-", "366", mark=0, hide={1, 2}, crossed={(0, 1): "1", (0, 0): "14"})
    a.caption = "ones"
    both = {(0, 2): "6", (0, 1): "11", (0, 0): "14"}
    columns(b, ["724", "358"], "-", "366", mark=1, hide={2}, crossed=both)
    b.caption = "tens"
    columns(c, ["724", "358"], "-", "366", mark=2, crossed=both)
    c.caption = "hundreds"
