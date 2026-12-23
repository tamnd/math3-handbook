"""S3, Chapter 1, fig:eqg-practice. Four pictures for the first exercise: (a) 5 groups of 2; (b) 3 groups of 4; (c) groups of 4, 3 and 4, which are not equal; (d) 4 groups of 5.

Method: group() of the kit with one plate size in all four panels, in two rows of two panels; the answers are in the solutions, so the panels carry only their letters.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, group

PICTURES = ((2, 2, 2, 2, 2), (4, 4, 4), (4, 3, 4), (5, 5, 5, 5))


ALT = ("Four sets of plates with counters, in two rows of panels. (a) top left: 5 plates with 2 each. (b) top "
       "right: 3 plates with 4 each. (c) bottom left: 3 plates with 4, 3 and 4. (d) bottom right: 4 plates with 5 "
       "each.")


@figure("s3-eqg-practice", size=(FULL, 2.4), panels=4, cols=2, alt=ALT)
def practice(*panels):
    for p, counts in zip(panels, PICTURES):
        kid(p)
        for k, n in enumerate(counts):
            group(p, (k * 1.15, 0.0), n, r=0.5)
    check("totals", tuple(sum(g) for g in PICTURES), (10, 12, 11, 20))
