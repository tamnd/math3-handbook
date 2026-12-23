"""S3, Chapter 5, fig:mt-practice. Four pictures of plates for the first exercise: (a) 6 plates of 4; (b) 4 plates of 6; (c) 3 plates of 9; (d) 5 plates of 7.

Method: group() of the kit with one plate size in all four panels, in two rows of two panels; the answers are in the solutions, so the panels carry only their letters. The code checks the totals 24, 24, 27 and 35.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, group

PICTURES = ((6, 4), (4, 6), (3, 9), (5, 7))


ALT = ("Four sets of plates with counters, in two rows of panels. (a) top left: 6 plates with 4 each. (b) top "
       "right: 4 plates with 6 each. (c) bottom left: 3 plates with 9 each. (d) bottom right: 5 plates with 7 each.")


@figure("s3-mt-practice", size=(FULL, 2.2), panels=4, cols=2, alt=ALT)
def practice(*panels):
    for p, (plates, n) in zip(panels, PICTURES):
        kid(p)
        for k in range(plates):
            group(p, (k * 1.2, 0.0), n, r=0.55, step=0.26, dot=0.09)
    check("totals", tuple(a * b for a, b in PICTURES), (24, 24, 27, 35))
