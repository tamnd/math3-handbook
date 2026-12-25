"""S3, Chapter 9, fig:csq-split. An L shape of 2 rows of 3 squares over 2 rows of 6: (a) the L in one fill; (b) the same L cut by a line into a top part of 6 squares and a bottom part of 12 squares, each part with its area in a white tag on it.

Method: cells() of the kit; in (b) the two parts have two fills, the cut is a thick line, and the areas are labels on white tags. The code checks 6 + 12 = 18 squares.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import FILL, LIGHT, THIN, cells, check

U = 0.45
TOP = [(i, j) for i in range(2) for j in range(3)]
BOTTOM = [(i, j) for i in range(2, 4) for j in range(6)]


ALT = ("(a) An L of squares: 2 rows of 3 standing on 2 rows of 6, lined up at the left. (b) The same L, with a "
       "thick line between the top part and the bottom part; the top part is lighter and has a tag 6, and the "
       "bottom part has a tag 12.")


@figure("s3-csq-split", size=(FULL, 1.6), panels=2, alt=ALT)
def split(a, b):
    kid(a)
    kid(b)
    check("the L", cells(a, TOP + BOTTOM, u=U), 18)
    top = cells(b, TOP, u=U, fill=LIGHT)
    bottom = cells(b, BOTTOM, u=U, fill=FILL)
    check("the parts", top + bottom, 18)
    b.segment((0, -2 * U), (3 * U, -2 * U), color="ink", width=2.0)
    for (x, y), n in (((1.5 * U, -U), top), ((3 * U, -3 * U), bottom)):
        b.rounded_rect(x - 0.22, y - 0.17, x + 0.22, y + 0.17, 0.06, color="ink", width=THIN, fill="white")
        b.label((x, y), str(n), pos="center", size="Large")
