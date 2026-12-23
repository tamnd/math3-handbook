"""S3, Chapter 7, fig:rem-bags. 14 strawberries in bags of 4: 3 full bags, and 2 strawberries left outside the bags.

Method: bag() of the kit three times, and berry() for the two that are left. The code checks 3 x 4 + 2 = 14.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import bag, berry, check


ALT = ("3 paper bags in a row, each holding 4 strawberries in 2 rows of 2. To the right, outside the bags, 2 more "
       "strawberries.")


@figure("s3-rem-bags", size=(WIDE, 1.2), alt=ALT)
def bags(c):
    kid(c)
    in_bags = sum(bag(c, k * 1.2, 0.0, 4) for k in range(3))
    for k in range(2):
        berry(c, 3 * 1.2 + 0.3 + k * 0.45, 0.2)
    check("strawberries", in_bags + 2, 14)
