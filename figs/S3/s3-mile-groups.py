"""S3, milestone check, fig:s3-mile-groups. 4 plates in a row, each with 5 strawberries.

Method: plate() of the kit, which places the strawberries with group_points(). The code checks 4 x 5 = 20 strawberries.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, plate

PLATES, EACH = 4, 5


ALT = ("4 large plates in a row, each with 5 strawberries: 3 on top and 2 under them.")


@figure("s3-mile-groups", size=(FULL, 1.2), alt=ALT)
def groups(c):
    kid(c)
    n = sum(plate(c, (k * 1.5, 0.0), EACH, r=0.65, step=0.4) for k in range(PLATES))
    check("strawberries", n, 20)
