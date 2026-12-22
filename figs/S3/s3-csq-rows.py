"""S3, Chapter 9, fig:csq-rows. A rectangle of 3 rows of 5 squares, with the number 5 at the end of each row.

Method: squares() of the kit, and a label to the right of each row. The code checks 3 x 5 = 15 squares.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import check, squares

ROWS, COLS, U = 3, 5, 0.6


ALT = ("A rectangle of 3 rows of 5 equal squares, with the number 5 at the right end of each row.")


@figure("s3-csq-rows", size=(WIDE, 1.4), alt=ALT)
def rows(c):
    kid(c)
    w, h = squares(c, ROWS, COLS, u=U)
    for i in range(ROWS):
        c.label((w + 0.4, -(i + 0.5) * U), str(COLS), pos="center", color="muted")
    check("squares", round(w / U) * round(h / U), 15)
