"""S3, Chapter 1, fig:eqg-equal. Equal and not equal groups: (a) three plates with 3 cakes each; (b) three plates with 2, 4 and 3 cakes.

Method: group() of the kit for each plate, all with one plate size, so only the counters differ; the word under each panel names the case.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, group

EQUAL = (3, 3, 3)
UNEQUAL = (2, 4, 3)


ALT = ("Two sets of 3 plates of the same size with round cakes on them. (a) equal groups, on the left: 3 cakes on "
       "each plate. (b) not equal, on the right: 2 cakes, then 4, then 3.")


@figure("s3-eqg-equal", size=(WIDE, 1.3), panels=2, alt=ALT)
def equal(a, b):
    for p, counts in ((a, EQUAL), (b, UNEQUAL)):
        kid(p)
        for k, n in enumerate(counts):
            group(p, (k * 1.2, 0.0), n, r=0.5)
    check("equal", sum(EQUAL), 9)
    check("unequal", sum(UNEQUAL), 9)
    a.caption = "equal groups"
    b.caption = "not equal"
