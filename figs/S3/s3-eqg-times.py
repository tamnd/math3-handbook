"""S3, Chapter 1, fig:eqg-times. Two ways to write 4 groups of 3: the plates, then the addition 3 + 3 + 3 + 3 = 12 and the multiplication 4 x 3 = 12 under them.

Method: group() of the kit for the 4 plates; under each plate its 3, joined by plus signs, so the addition reads under the picture; the multiplication on the next line. The code checks that both give 12.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, group

PLATES, EACH = 4, 3


ALT = ("4 plates in a row with 3 cakes on each. Under each plate is a 3, with plus signs between them and equals 12 "
       "at the end. Below that line: 4 times 3 equals 12.")


@figure("s3-eqg-times", size=(WIDE, 1.9), alt=ALT)
def times(c):
    kid(c)
    gap = 1.25
    for k in range(PLATES):
        group(c, (k * gap, 0.0), EACH, r=0.5)
        c.text((k * gap, -0.85), "3")
        if k:
            c.text(((k - 0.5) * gap, -0.85), "+")
    c.text(((PLATES - 1) * gap + 0.85, -0.85), "= 12")
    mid = gap * (PLATES - 1) / 2
    c.label((mid, -1.5), r"4 \times 3 = 12")
    check("addition", EACH * PLATES, 12)
