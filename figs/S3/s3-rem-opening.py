"""S3, Chapter 7, fig:rem-opening. The opening story: Kim's 13 strawberries in a box, in rows of 5, 5 and 3.

Method: berry() of the kit in a box (a rounded rectangle). The code counts the strawberries and checks 13.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s3kit import LINE, berry, check


ALT = ("A box of strawberries in 3 rows: 5 in the top row, 5 in the middle row and 3 in the bottom row, lined up at "
       "the left.")


@figure("s3-rem-opening", size=(2.6, 1.3), alt=ALT)
def opening(c):
    kid(c)
    n = 0
    for k in range(13):
        i, j = divmod(k, 5)
        berry(c, j * 0.42, -i * 0.42)
        n += 1
    check("strawberries", n, 13)
    c.rounded_rect(-0.32, -1.16, 2.0, 0.32, 0.1, color="ink", width=LINE)
