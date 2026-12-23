"""S3, Chapter 8, fig:bts-split. 3 x 32 with base ten blocks: three rows, each of 3 rods and 2 ones. A light band behind the rods has 90 under it, a light band behind the ones has 6 under it, and the number 32 is at the end of each row.

Method: rod() and cube() of the kit, one row for each bus; the bands are light polygons drawn first, and the totals of the bands are labels under them, and 32 is a label at the end of each row. The code checks 9 rods and 6 ones, so 96.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import LIGHT, check, cube, rod

U = 0.1
ROWS, TENS, ONES = 3, 3, 2
DY = 1.35


def band(c, x0, x1, y0, y1, total):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=LIGHT)
    c.label(((x0 + x1) / 2, y0 - 0.35), str(total), pos="center")


ALT = ("Three rows of base ten blocks, one under the other; each row has 3 upright rods and 2 small cubes, with 32 "
       "at its right end. A light band behind all the rods has 90 under it, and a light band behind all the small "
       "cubes has 6 under it.")


@figure("s3-bts-split", size=(WIDE, 2.2), alt=ALT)
def split(c):
    kid(c)
    low = -(ROWS - 1) * DY - 0.15
    band(c, -0.15, (TENS - 1) * 0.3 + U + 0.15, low, 10 * U + 0.15, ROWS * TENS * 10)
    band(c, 1.3, 1.55 + U + 0.15, low, 10 * U + 0.15, ROWS * ONES)
    rods = ones = 0
    for r in range(ROWS):
        y = -r * DY
        for k in range(TENS):
            rod(c, k * 0.3, y, U)
            rods += 1
        for k in range(ONES):
            cube(c, 1.55, y + k * (U + 0.05), U)
            ones += 1
        c.label((2.6, y + 5 * U), str(10 * TENS + ONES), pos="center", color="muted")
    check("rods", rods, 9)
    check("ones", ones, 6)
    check("3 x 32", 10 * rods + ones, 96)
