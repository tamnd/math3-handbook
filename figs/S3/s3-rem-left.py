"""S3, Chapter 7, fig:rem-left. 13 strawberries shared on 3 plates: 4 on each plate, and 1 left in the box.

Method: plate() of the kit three times, and the box (a rounded rectangle) with berry() for the one that is left. The code checks 13 strawberries in all and a remainder smaller than 3.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import LINE, berry, check, plate


ALT = ("3 plates in a row, each with 4 strawberries in 2 rows of 2. To the right, a box with 1 strawberry in it.")


@figure("s3-rem-left", size=(WIDE, 1.2), alt=ALT)
def left(c):
    kid(c)
    on_plates = sum(plate(c, (k * 1.3, 0.0), 4) for k in range(3))
    x = 3 * 1.3 + 0.2
    c.rounded_rect(x, -0.45, x + 0.9, 0.45, 0.1, color="ink", width=LINE)
    berry(c, x + 0.45, 0.0)
    rest = 1
    check("strawberries", on_plates + rest, 13)
    check("remainder smaller than 3", rest < 3, True)
