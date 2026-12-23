"""S3, Chapter 2, fig:arr-build. Three arrays of the same 12 counters: (a) 2 rows of 6; (b) 3 rows of 4; (c) 1 row of 12.

Method: array() of the school kit with its light frame, one step size in all panels so the counters are the same size; the panels are as wide as their arrays. The code checks that each array has 12 counters.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, kid

from s3kit import check

SHAPES = ((2, 6), (3, 4), (1, 12))


ALT = ("Three arrays of round counters side by side, each in a light frame. (a) 2 rows of 6. (b) 3 rows of 4, "
       "taller and narrower. (c) 1 long row of 12, the widest. The counters are the same size in all three.")


@figure("s3-arr-build", size=(FULL, 1.4), panels=3, ratios=(6, 4, 12), alt=ALT)
def build(*panels):
    for p, (r, k) in zip(panels, SHAPES):
        kid(p)
        pts = array(p, r, k, step=0.5, r=0.17)
        check(f"{r} rows", len(pts), 12)
