"""S3, milestone check, fig:s3-mile-area. A shape on squared paper: 2 rows of 5 squares on top of 2 rows of 2 squares, flush at the left, so the shape is an L of 14 squares.

Method: cells() of the kit with the places of the squares. The code checks 10 + 4 = 14 squares.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import cells, check

TOP = [(i, j) for i in range(2) for j in range(5)]
FOOT = [(i, j) for i in range(2, 4) for j in range(2)]


ALT = ("A shape made of equal squares: 2 rows of 5 squares on top, and under them 2 rows of 2 squares, lined up at "
       "the left, so the shape looks like an L upside down.")


@figure("s3-mile-area", size=(FULL, 1.6), alt=ALT)
def area(c):
    kid(c)
    check("squares", cells(c, TOP + FOOT, u=0.4), 14)
