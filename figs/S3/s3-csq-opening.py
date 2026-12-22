"""S3, Chapter 9, fig:csq-opening. Two bars of chocolate: Lan's bar of 2 rows of 7 square pieces, long and thin, and Ben's bar of 4 rows of 4 pieces, short and wide, with the names under them.

Method: squares() of the kit for each bar, with the same size of square; the names are text under the bars. The code checks 14 and 16 pieces.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, squares

U = 0.5


ALT = ("Two bars of chocolate made of squares of the same size, with the names under them. On the left, Lan's bar: "
       "long and thin, 2 rows of 7. On the right, Ben's bar: a square, 4 rows of 4.")


@figure("s3-csq-opening", size=(FULL, 1.5), alt=ALT)
def opening(c):
    kid(c)
    w, h = squares(c, 2, 7, at=(0.0, 1.0), u=U)
    check("Lan's pieces", round(w / U) * round(h / U), 14)
    c.text((w / 2, -0.6), "Lan")
    w2, h2 = squares(c, 4, 4, at=(5.0, 1.0), u=U)
    check("Ben's pieces", round(w2 / U) * round(h2 / U), 16)
    c.text((5.0 + w2 / 2, -1.6), "Ben")
