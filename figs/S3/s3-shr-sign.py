"""S3, Chapter 6, fig:shr-sign. The division 12 / 3 = 4: three plates with 4 strawberries on each, the words "3 plates" and "4 on each", and the division under them.

Method: plate() of the kit three times; the words are text and the division is a label. The code checks 12 strawberries.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, plate


ALT = ("3 plates in a row, each with 4 strawberries in 2 rows of 2. Under them is written 3 plates, 4 on each, and "
       "below that, 12 divided by 3 equals 4.")


@figure("s3-shr-sign", size=(WIDE, 1.5), alt=ALT)
def sign(c):
    kid(c)
    n = sum(plate(c, (k * 1.3, 0.0), 4) for k in range(3))
    check("strawberries", n, 12)
    c.text((1.3, -0.9), "3 plates, 4 on each")
    c.label((1.3, -1.5), r"12 \div 3 = 4", pos="center")
