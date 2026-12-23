"""S3, Chapter 7, fig:rem-smaller. 17 counters in groups of 5: (a) 2 plates of 5 and 7 counters left, which hold another group of 5; (b) 3 plates of 5 and 2 counters left.

Method: group() of the kit for the plates of 5; the counters that are left are loose counters of the same size in a row at the right, in rows of 4. The code checks 17 counters in each panel, and that the remainder of (b) is smaller than 5 and the one of (a) is not.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, THIN, check, group


def scene(c, plates, loose):
    for k in range(plates):
        group(c, (k * 1.15, 0.0), 5, r=0.5)
    x0 = plates * 1.15 - 0.2
    for k in range(loose):
        i, j = divmod(k, 4)
        c.circle((x0 + j * 0.3, 0.15 - i * 0.3), 0.11, color="ink", width=THIN, fill=FILL)
    return 5 * plates + loose


ALT = ("(a) not finished: 2 plates with 5 counters each, and 7 loose counters to the right, in a row of 4 over a "
       "row of 3. (b) 3 r 2: 3 plates with 5 counters each, and 2 loose counters to the right.")


@figure("s3-rem-smaller", size=(FULL, 1.2), panels=2, alt=ALT)
def smaller(a, b):
    kid(a)
    kid(b)
    check("(a)", scene(a, 2, 7), 17)
    check("(b)", scene(b, 3, 2), 17)
    check("7 is not smaller than 5", 7 < 5, False)
    check("2 is smaller than 5", 2 < 5, True)
    a.caption = "not finished"
    b.caption = "3 r 2"
