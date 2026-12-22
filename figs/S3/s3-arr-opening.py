"""S3, Chapter 2, fig:arr-opening. The opening story: chairs for the show, put out in 3 rows of 5.

Method: a chair is a seat (a rectangle) with a back (a thin rectangle above it) and two legs, drawn from the front; the chairs stand on a grid of 3 rows and 5 columns. The code counts the chairs it draws and checks 15.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

ROWS, COLS = 3, 5


def chair(c, x, y):
    """A chair seen from the front, with the middle of its seat at (x, y)."""
    c.polygon([(x - 0.3, y + 0.05), (x + 0.3, y + 0.05), (x + 0.3, y + 0.45), (x - 0.3, y + 0.45)], color="ink",
              width=THIN, fill="white")
    c.polygon([(x - 0.35, y - 0.08), (x + 0.35, y - 0.08), (x + 0.35, y + 0.05), (x - 0.35, y + 0.05)], color="ink",
              width=LINE, fill=FILL)
    for s in (-1, 1):
        c.segment((x + s * 0.28, y - 0.08), (x + s * 0.28, y - 0.4), color="ink", width=LINE)


ALT = ("15 chairs seen from the front, set out in 3 rows of 5 with equal gaps, like a grid. Each chair has a "
       "coloured seat, a square back and two legs.")


@figure("s3-arr-opening", size=(WIDE, 1.6), alt=ALT)
def opening(c):
    kid(c)
    n = 0
    for i in range(ROWS):
        for j in range(COLS):
            chair(c, j * 1.0, -i * 1.0)
            n += 1
    check("chairs", n, ROWS * COLS)
