"""S3, Chapter 6, fig:shr-ones. Dividing by 1 and by itself: (a) 5 apples on 1 plate, with the caption "1 plate", for 5 / 1 = 5; (b) 5 apples on 5 plates, one on each, with the caption "5 plates", for 5 / 5 = 1. The divisions are not in the picture.

Method: plate() of the kit with apple() as the thing; the plate of (a) is bigger so the 5 apples fit. The code checks 5 apples in each panel.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import apple, check, plate


def one_apple(c, x, y):
    apple(c, x, y, r=0.13)


ALT = ("(a) 1 plate: one big plate with 5 apples on it, 3 over 2. (b) 5 plates: 5 smaller plates in a row with 1 "
       "apple on each.")


@figure("s3-shr-ones", size=(FULL, 1.2), panels=2, ratios=(1, 3), alt=ALT)
def ones(a, b):
    kid(a)
    kid(b)
    na = plate(a, (0.0, 0.0), 5, draw=one_apple, r=0.6, step=0.34)
    nb = sum(plate(b, (k * 1.0, 0.0), 1, draw=one_apple, r=0.4) for k in range(5))
    check("apples in (a)", na, 5)
    check("apples in (b)", nb, 5)
    a.caption = "1 plate"
    b.caption = "5 plates"
