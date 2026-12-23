"""S3, Chapter 2, fig:arr-practice. Four pictures for the first exercise: (a) 2 rows of 6; (b) rows of 5, 3 and 5, not an array; (c) 4 rows of 4; (d) 3 rows of 2.

Method: array() of the school kit for (a), (c) and (d); for (b), counter() of the school kit row by row, so the short row ends early. One step size in all panels, in two rows of two panels. The code checks 12, 13, 16 and 6.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, counter, kid

from s3kit import check

STEP, R = 0.5, 0.17


ALT = ("Four groups of round counters, in two rows of panels. (a) top left: 2 rows of 6. (b) top right: 3 rows, "
       "with 5 counters in the top row, 3 in the middle row and 5 in the bottom row, lined up at the left. (c) "
       "bottom left: 4 rows of 4. (d) bottom right: 3 rows of 2.")


@figure("s3-arr-practice", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    check("a", len(array(a, 2, 6, step=STEP, r=R, frame=False)), 12)
    n = 0
    for i, k in enumerate((5, 3, 5)):
        for j in range(k):
            counter(b, (j * STEP, -i * STEP), R)
            n += 1
    check("b", n, 13)
    check("c", len(array(c, 4, 4, step=STEP, r=R, frame=False)), 16)
    check("d", len(array(d, 3, 2, step=STEP, r=R, frame=False)), 6)
