"""S3, Chapter 8, fig:bts-grid. The grid for 4 x 23: a rectangle with 4 at its left side, split into a wide part with 20 over it and a narrow part with 3 over it; the products 80 and 12 are written in the parts, and 80 + 12 = 92 is at the right.

Method: two polygons, the wide part in a light fill and the narrow part white; the numbers are labels. The widths are not to scale, so that the narrow part has room for its number. The code checks 4 x 20 + 4 x 3 = 92.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import LIGHT, LINE, check

A, TENS, ONES = 4, 20, 3
W1, W2, H = 2.6, 1.0, 1.5


def part(c, x0, x1, fill, top, inside):
    c.polygon([(x0, 0), (x1, 0), (x1, H), (x0, H)], color="ink", width=LINE, fill=fill)
    c.label(((x0 + x1) / 2, H + 0.3), str(top), pos="center")
    c.label(((x0 + x1) / 2, H / 2), str(inside), pos="center", size="Large")


ALT = ("A rectangle with 4 at its left side, split into a wide coloured part with 20 over it and a narrow white "
       "part with 3 over it. 80 is written in the wide part and 12 in the narrow part. At the right: 80 plus 12 "
       "equals 92.")


@figure("s3-bts-grid", size=(WIDE, 1.5), alt=ALT)
def grid(c):
    kid(c)
    part(c, 0, W1, LIGHT, TENS, A * TENS)
    part(c, W1, W1 + W2, "white", ONES, A * ONES)
    c.label((-0.3, H / 2), str(A), pos="center")
    c.label((W1 + W2 + 1.6, H / 2), f"{A * TENS} + {A * ONES} = {A * (TENS + ONES)}", pos="center")
    check("4 x 23", A * TENS + A * ONES, 92)
