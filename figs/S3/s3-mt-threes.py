"""S3, Chapter 5, fig:mt-threes. (a) 5 rows of 3 counters: the first 2 columns are full counters (5 x 2 = 10) and the last column is ring counters (5 more). (b) 5 rows of 6 counters: the left 3 columns full and the right 3 columns rings, two halves of 5 rows of 3.

Method: counter() of the school kit on a grid with one step in both panels; the kind of each counter follows its column. The code checks 15 and 30 counters.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import counter, kid

from s3kit import check

STEP, R = 0.45, 0.16


def grid(c, rows, cols, full_cols, gap_after=None):
    n = 0
    for i in range(rows):
        for j in range(cols):
            x = j * STEP + (0.3 if gap_after is not None and j >= gap_after else 0.0)
            counter(c, (x, -i * STEP), R, "full" if j < full_cols else "ring")
            n += 1
    return n


ALT = ("(a) 5 rows of 3 counters: the first 2 columns are solid coloured and the third column is white rings with a "
       "dot. (b) 5 rows of 6 counters with a gap in the middle: 3 columns of solid counters on the left and 3 "
       "columns of rings on the right.")


@figure("s3-mt-threes", size=(FULL, 1.9), panels=2, ratios=(1, 1.7), alt=ALT)
def threes(a, b):
    kid(a)
    kid(b)
    check("5 rows of 3", grid(a, 5, 3, 2), 15)
    check("5 rows of 6", grid(b, 5, 6, 3, gap_after=3), 30)
