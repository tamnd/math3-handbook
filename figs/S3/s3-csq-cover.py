"""S3, Chapter 9, fig:csq-cover. Two shapes made of square tiles of one size: (a) a long shape of 9 tiles, a row of 5 over a row of 4; (b) a shape of 10 tiles with a corner, 3 rows of 2 over a row of 4.

Method: cells() of the kit with the places of the tiles. The code checks 9 and 10 tiles.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import cells, check

LONG = [(0, j) for j in range(5)] + [(1, j) for j in range(1, 5)]
CORNER = [(i, j) for i in range(3) for j in range(2)] + [(3, j) for j in range(4)]


ALT = ("Two shapes of equal square tiles. (a) A row of 5 tiles over a row of 4, lined up at the right, so one tile "
       "sticks out at the top left. (b) An L: 3 rows of 2 tiles standing on a row of 4, lined up at the left.")


@figure("s3-csq-cover", size=(FULL, 1.6), panels=2, alt=ALT)
def cover(a, b):
    kid(a)
    kid(b)
    check("(a)", cells(a, LONG, at=(0.0, 0.5)), 9)
    check("(b)", cells(b, CORNER, at=(0.0, 1.0)), 10)
