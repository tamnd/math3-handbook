"""S3, Chapter 9, fig:csq-cm. A rectangle 4 cm long and 3 cm wide, cut by lines at each centimetre into 3 rows of 4 squares of 1 cm, with "4 cm" under it and "3 cm" at its left side.

Method: squares() of the kit with a side of one unit for one centimetre, in the light fill; the lengths are text. The code checks 12 squares.
"""
from mhb.figlib import figure
from mhb.figlib.school import kid

from s3kit import LIGHT, check, squares

LONG, WIDE_CM = 4, 3


ALT = ("A rectangle cut by lines into 3 rows of 4 equal squares. 4 cm is written under its long side and 3 cm at "
       "its left side.")


@figure("s3-csq-cm", size=(2.6, 1.9), alt=ALT)
def cm(c):
    kid(c)
    w, h = squares(c, WIDE_CM, LONG, at=(0.0, 0.0), u=1.0, fill=LIGHT)
    c.text((w / 2, -h - 0.4), f"{LONG} cm")
    c.text((-0.7, -h / 2), f"{WIDE_CM} cm")
    check("squares of 1 cm", round(w) * round(h), 12)
