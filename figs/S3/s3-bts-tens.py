"""S3, Chapter 8, fig:bts-tens. 3 x 40: three groups of 4 rods, each group in a frame with the number 40 under it.

Method: rod() of the kit for each ten; a rounded rectangle frames each group, and the number of the group is a label under the frame. The code checks 12 rods.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import LINE, check, rod

U = 0.15


def tens_group(c, x, n):
    for k in range(n):
        rod(c, x + k * 0.32, 0.0, U)
    c.rounded_rect(x - 0.2, -0.2, x + (n - 1) * 0.32 + U + 0.2, 10 * U + 0.2, 0.12, color="ink", width=LINE)
    c.label((x + ((n - 1) * 0.32 + U) / 2, -0.55), str(10 * n), pos="center")
    return n


ALT = ("Three frames side by side, each with 4 upright rods of ten, and the number 40 under each frame.")


@figure("s3-bts-tens", size=(WIDE, 1.6), alt=ALT)
def tens(c):
    kid(c)
    rods = sum(tens_group(c, g * 1.9, 4) for g in range(3))
    check("rods", rods, 12)
