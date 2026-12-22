"""S3, Chapter 4, fig:trn-practice. Four arrays for the first exercise: (a) 2 rows of 8; (b) 4 rows of 5; (c) 3 rows of 6; (d) 1 row of 7.

Method: array() of the school kit with one step and size in all four panels. The code checks the counts 16, 20, 18 and 7.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, kid

from s3kit import check

ARRAYS = ((2, 8, 16), (4, 5, 20), (3, 6, 18), (1, 7, 7))


ALT = ("Four arrays of counters in frames, in two rows of panels. (a) top left: 2 rows of 8. (b) top right: 4 rows "
       "of 5. (c) bottom left: 3 rows of 6. (d) bottom right: 1 row of 7.")


@figure("s3-trn-practice", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def practice(*panels):
    for p, (r, k, n) in zip(panels, ARRAYS):
        kid(p)
        pts = array(p, r, k, step=0.5, r=0.17)
        check(f"{r} rows of {k}", len(pts), n)
