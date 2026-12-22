"""S3, Chapter 1, fig:eqg-one-zero. Groups of one and of zero: (a) 1 plate of 5 cakes; (b) 5 plates of 1 cake; (c) 3 empty plates, which is 3 groups of 0.

Method: group() of the kit with one plate size in all panels; group() with n = 0 draws an empty plate. The caption under each panel is the multiplication, and the code checks the products 5, 5 and 0.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, group

R = 0.5


ALT = ("Three panels with a multiplication under each. (a) 1 times 5: one small plate with 5 cakes. (b) 5 times 1: "
       "5 plates in a row with 1 cake on each. (c) 3 times 0: 3 empty plates.")


@figure("s3-eqg-one-zero", size=(FULL, 1.3), panels=3, ratios=(0.55, 1.6, 1.0), alt=ALT)
def one_zero(a, b, c):
    for p in (a, b, c):
        kid(p)
    group(a, (0.0, 0.0), 5, r=R)
    a.caption = r"$1 \times 5$"
    for k in range(5):
        group(b, (k * 1.15, 0.0), 1, r=R)
    b.caption = r"$5 \times 1$"
    for k in range(3):
        group(c, (k * 1.15, 0.0), 0, r=R)
    c.caption = r"$3 \times 0$"
    check("products", (1 * 5, 5 * 1, 3 * 0), (5, 5, 0))
