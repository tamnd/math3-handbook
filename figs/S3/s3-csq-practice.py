"""S3, Chapter 9, fig:csq-practice. Four shapes on squared paper for the first exercise: (a) a rectangle of 2 rows of 6; (b) a square of 3 rows of 3; (c) an L of 3 rows of 2 and a row of 3 under it; (d) a row of 2 on top of 2 rows of 4.

Method: cells() of the kit with the places of the squares. Four panels in one row. The code checks 12, 9, 9 and 10 squares.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import cells, check

SHAPES = (
    ([(i, j) for i in range(2) for j in range(6)], 12),
    ([(i, j) for i in range(3) for j in range(3)], 9),
    ([(i, j) for i in range(3) for j in range(2)] + [(3, j) for j in range(3)], 9),
    ([(0, 0), (0, 1)] + [(i, j) for i in (1, 2) for j in range(4)], 10),
)


ALT = ("Four shapes of equal squares in a row. (a) A rectangle of 2 rows of 6. (b) A square of 3 rows of 3. (c) An "
       "L: 3 rows of 2 above a row of 3, lined up at the left. (d) A row of 2 on top of 2 rows of 4, lined up at "
       "the left.")


@figure("s3-csq-practice", size=(FULL, 1.3), panels=4, cols=4, ratios=(6, 3.5, 3.5, 4.5), alt=ALT)
def practice(a, b, c, d):
    for p, (shape, n) in zip((a, b, c, d), SHAPES):
        kid(p)
        check("squares", cells(p, shape, u=0.35), n)
