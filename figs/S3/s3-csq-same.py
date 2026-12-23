"""S3, Chapter 9, fig:csq-same. Four shapes, each of 6 squares: (a) a row of 6; (b) 2 rows of 3; (c) an L of a column of 4 and 2 more squares at its foot; (d) a step of three pairs.

Method: cells() of the kit with the places of the squares. The code checks 6 squares in each shape.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import cells, check

SHAPES = (
    [(0, j) for j in range(6)],
    [(i, j) for i in range(2) for j in range(3)],
    [(i, 0) for i in range(4)] + [(3, 1), (3, 2)],
    [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)],
)


ALT = ("Four shapes of equal squares in a row. (a) One row of 6. (b) 2 rows of 3. (c) An L: a column of 4 with 2 "
       "more squares to the right of its bottom square. (d) A step: three pairs of squares, each pair one square "
       "lower and one square to the right of the pair above.")


@figure("s3-csq-same", size=(FULL, 1.3), panels=4, cols=4, ratios=(6, 3.5, 3.5, 4.5), alt=ALT)
def same(a, b, c, d):
    for p, shape in zip((a, b, c, d), SHAPES):
        kid(p)
        check("squares", cells(p, shape, u=0.4), 6)
