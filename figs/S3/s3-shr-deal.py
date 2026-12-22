"""S3, Chapter 6, fig:shr-deal. Sharing 12 strawberries one by one on 3 plates: (a) after 2 rounds, each plate has 2 and 6 are left in the box; (b) at the end, each plate has 4 and the box is empty.

Method: the box is a rounded rectangle with the strawberries that are left in rows of 3; plate() of the kit for the three plates, with the strawberries in the places of group_points(). The code checks that each panel holds 12 strawberries in all.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import LINE, berry, check, plate


def scene(c, rounds):
    left = 12 - 3 * rounds
    c.rounded_rect(-0.32, -0.9, 1.16, 0.32, 0.1, color="ink", width=LINE)
    for k in range(left):
        i, j = divmod(k, 3)
        berry(c, j * 0.42, -i * 0.42)
    on_plates = sum(plate(c, (2.0 + k * 1.25, -0.29), rounds) for k in range(3))
    check(f"strawberries after {rounds} rounds", left + on_plates, 12)


ALT = ("(a) after 2 rounds: a box with 6 strawberries in 2 rows of 3, and 3 plates with 2 strawberries each. (b) at "
       "the end: the box is empty, and the 3 plates have 4 strawberries each.")


@figure("s3-shr-deal", size=(FULL, 1.2), panels=2, alt=ALT)
def deal(a, b):
    kid(a)
    kid(b)
    scene(a, 2)
    scene(b, 4)
    a.caption = "after 2 rounds"
    b.caption = "at the end"
