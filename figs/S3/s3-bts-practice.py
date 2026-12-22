"""S3, Chapter 8, fig:bts-practice. Four pictures for the first exercise: (a) 2 groups of 3 rods and 4 ones; (b) 3 groups of 2 rods and 1 one; (c) a grid with 5 at its side and 10 and 4 over its parts, with the parts empty; (d) 4 groups of 3 rods.

Method: rod() and cube() of the kit for the blocks of a group, and a rounded frame round each group; two polygons for the grid of (c). Two rows of two panels. The code checks 68, 63, 70 and 120.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import LIGHT, LINE, check, cube, rod

U = 0.13
STEP = 0.24


def blocks_group(c, x, tens, ones):
    """One group in a frame: the rods, then the ones in a column. Gives back the right edge of the frame and the
    value of the group."""
    for k in range(tens):
        rod(c, x + k * STEP, 0.0, U)
    right = x + (tens - 1) * STEP + U
    if ones:
        for k in range(ones):
            cube(c, right + 0.2, k * (U + 0.05), U)
        right += 0.2 + U
    c.rounded_rect(x - 0.15, -0.15, right + 0.15, 10 * U + 0.15, 0.1, color="ink", width=LINE)
    return right + 0.15, 10 * tens + ones


def groups(c, n, tens, ones):
    x, total = 0.0, 0
    for _ in range(n):
        edge, value = blocks_group(c, x, tens, ones)
        x, total = edge + 0.4, total + value
    return total


def grid(c, side, tens, ones):
    for x0, x1, fill, top in ((0, 2.2, LIGHT, tens), (2.2, 3.1, "white", ones)):
        c.polygon([(x0, 0), (x1, 0), (x1, 1.3), (x0, 1.3)], color="ink", width=LINE, fill=fill)
        c.label(((x0 + x1) / 2, 1.6), str(top), pos="center")
    c.label((-0.3, 0.65), str(side), pos="center")
    return side * (tens + ones)


ALT = ("Four panels in two rows. (a) 2 frames, each with 3 rods and 4 small cubes. (b) 3 frames, each with 2 rods "
       "and 1 small cube. (c) A rectangle with 5 at its left side, split into a wide part with 10 over it and a "
       "narrow part with 4 over it; both parts are empty. (d) 4 frames, each with 3 rods.")


@figure("s3-bts-practice", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def practice(a, b, c, d):
    for p in (a, b, c, d):
        kid(p)
    check("(a)", groups(a, 2, 3, 4), 68)
    check("(b)", groups(b, 3, 2, 1), 63)
    check("(c)", grid(c, 5, 10, 4), 70)
    check("(d)", groups(d, 4, 3, 0), 120)
