"""S2, Chapter 6, fig:col-zero-written. 403 - 168 in columns: (a) right: the 4 is crossed out to 3, the 0 to 9 and the 3 to 13, and the answer is 235; (b) Kim's work: she wrote 10 over the 0 and forgot to make it 9 after the second break, so she got 245.

Method: columns() of the kit with crossed digits in both panels. The code checks that 3 hundreds, 9 tens and 13 ones make 403, the answer 235, and Kim's answer 245.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, columns


ALT = ("Two copies of 403 minus 168 in columns. (a) Right: the 4 is crossed out to 3, the 0 to 9 and the 3 to 13, "
       "and 235 is under the line. (b) Kim: the 4 is crossed out to 3, the 0 to 10 and the 3 to 13, and 245 is "
       "under the line.")


@figure("s2-col-zero-written", size=(FULL * 0.6, 2.4), panels=2, alt=ALT)
def zero_written(a, b):
    kid(a)
    kid(b)
    check("after the breaks", 100 * 3 + 10 * 9 + 13, 403)
    check("right", 403 - 168, 235)
    columns(a, ["403", "168"], "-", "235", crossed={(0, 2): "3", (0, 1): "9", (0, 0): "13"})
    a.caption = "right"
    check("Kim", 100 * (3 - 1) + 10 * (10 - 6) + (13 - 8), 245)
    columns(b, ["403", "168"], "-", "245", crossed={(0, 2): "3", (0, 1): "10", (0, 0): "13"})
    b.caption = "Kim"
