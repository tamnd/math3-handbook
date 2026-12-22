"""S3, Chapter 1, fig:eqg-opening. The opening story: Ben's birthday, 4 plates with 3 cakes on each, and Kim's count in threes (3, 6, 9, 12) under the plates.

Method: group() of the kit for each plate, in a row; under each plate the running total, which the code computes and checks against 12.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, group

PLATES, EACH = 4, 3


ALT = ("4 plates in a row, each with 3 cakes in a line. Under the plates, from left to right, the numbers 3, 6, 9 "
       "and 12.")


@figure("s3-eqg-opening", size=(WIDE, 1.3), alt=ALT)
def opening(c):
    kid(c)
    gap = 1.25
    total = 0
    for k in range(PLATES):
        group(c, (k * gap, 0.0), EACH, r=0.5)
        total += EACH
        c.text((k * gap, -0.85), str(total))
    check("cakes", total, 12)
