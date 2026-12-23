"""S3, Chapter 6, fig:shr-grouping. Sharing and grouping: (a) Kim shares 12 strawberries on 3 plates, 4 on each; (b) Ben puts 12 strawberries in bags of 4 and fills 3 bags.

Method: plate() and bag() of the kit. The code checks 12 strawberries in each panel, 4 on each plate and 4 in each bag.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import bag, check, plate


ALT = ("(a) 3 plates: 3 round plates in a row, each with 4 strawberries in 2 rows of 2. (b) bags of 4: 3 paper bags "
       "in a row, each with 4 strawberries in 2 rows of 2.")


@figure("s3-shr-grouping", size=(FULL, 1.4), panels=2, alt=ALT)
def grouping(a, b):
    kid(a)
    kid(b)
    na = sum(plate(a, (k * 1.3, 0.0), 4) for k in range(3))
    nb = sum(bag(b, k * 1.2, -0.55, 4) for k in range(3))
    check("on plates", na, 12)
    check("in bags", nb, 12)
    a.caption = "3 plates"
    b.caption = "bags of 4"
