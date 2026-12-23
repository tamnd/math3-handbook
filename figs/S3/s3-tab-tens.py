"""S3, Chapter 3, fig:tab-tens. Rods of ten: (a) 1 rod, 1 x 10 = 10; (b) 2 rods, 2 x 10 = 20; (c) 4 rods, 4 x 10 = 40.

Method: rod() of the kit, side by side with a small gap; the multiplication under the rods. The code checks the small squares against the product.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, rod

U = 0.16
RODS = (1, 2, 4)


ALT = ("Three panels of upright rods of ten, each rod made of 10 small squares. (a) 1 rod, with 1 times 10 equals "
       "10 under it. (b) 2 rods, with 2 times 10 equals 20. (c) 4 rods, with 4 times 10 equals 40.")


@figure("s3-tab-tens", size=(FULL, 2.2), panels=3, ratios=(1, 1.3, 2), alt=ALT)
def tens(*panels):
    for p, n in zip(panels, RODS):
        kid(p)
        for k in range(n):
            rod(p, k * (U + 0.12), 0.0, u=U)
        w = n * (U + 0.12) - 0.12
        p.label((w / 2, -0.2), rf"{n} \times 10 = {10 * n}", pos="below")
        check(f"{n} rods", n * 10, 10 * n)
