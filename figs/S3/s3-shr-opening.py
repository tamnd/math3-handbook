"""S3, Chapter 6, fig:shr-opening. The opening story: Kim's box of 12 strawberries in 3 rows of 4, and three empty plates for Lan, Ben and Kim.

Method: berry() of the kit in a box (a rounded rectangle); plate() of the kit with no things for the empty plates. The code counts the strawberries and checks 12.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import LINE, berry, check, plate


ALT = ("On the left, a box of 12 strawberries in 3 rows of 4. On the right, 3 empty plates in a row.")


@figure("s3-shr-opening", size=(WIDE, 1.3), alt=ALT)
def opening(c):
    kid(c)
    n = 0
    for i in range(3):
        for j in range(4):
            berry(c, j * 0.42, -i * 0.42)
            n += 1
    check("strawberries", n, 12)
    c.rounded_rect(-0.32, -1.16, 1.58, 0.32, 0.1, color="ink", width=LINE)
    for k in range(3):
        plate(c, (2.9 + k * 1.3, -0.42), 0)
