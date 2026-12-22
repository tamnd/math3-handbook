"""S3, Chapter 5, fig:mt-fours. Fours are doubled twos: 6 rows of 4 counters, split in the middle into two halves of 6 rows of 2. The left half is full counters and the right half is ring counters, with a gap between them.

Method: array() of the school kit twice, the second half with ring_rows set to all its rows; the label 6 x 2 stands under each half. The code checks 12 counters in each half and 24 in all.
"""
from mhb.figlib import figure
from mhb.figlib.school import array, kid

from s3kit import check

STEP, R = 0.45, 0.16
GAP = 2 * STEP + 0.4


ALT = ("6 rows of 4 counters, with a wide gap down the middle. The left half, 6 rows of 2, is solid coloured "
       "counters; the right half, 6 rows of 2, is white rings with a dot. Under each half is written 6 times 2.")


@figure("s3-mt-fours", size=(3.0, 2.5), alt=ALT)
def fours(c):
    kid(c)
    left = array(c, 6, 2, step=STEP, r=R, frame=False)
    right = array(c, 6, 2, at=(GAP, 0.0), step=STEP, r=R, ring_rows=6, frame=False)
    check("left half", len(left), 12)
    check("all", len(left) + len(right), 24)
    y = -5 * STEP - 0.6
    c.label((STEP / 2, y), r"6 \times 2", pos="center")
    c.label((GAP + STEP / 2, y), r"6 \times 2", pos="center")
