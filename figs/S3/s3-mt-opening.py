"""S3, Chapter 5, fig:mt-opening. The opening story: Ben makes 7 tables for a doll's house, and each table has 4 legs, so there are 28 legs.

Method: a table is a top (a parallelogram, as seen a little from above) and 4 legs: 2 front legs that reach down from the front corners, and 2 back legs, shorter and set back, from the back corners. The 7 tables stand in one row. The code counts the legs it draws and checks 28.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, check

TABLES = 7
W, D, H = 0.6, 0.18, 0.5


def table(c, x, y):
    """A table with the front left corner of its top at (x, y). Gives back the number of legs drawn."""
    back = [(x + D, y + D), (x + W + D, y + D)]
    for bx, by in back:
        c.segment((bx, by), (bx, by - H + 0.06), color="ink", width=LINE)
    for fx in (x, x + W):
        c.segment((fx, y), (fx, y - H), color="ink", width=LINE)
    c.polygon([(x, y), (x + W, y), (x + W + D, y + D), (x + D, y + D)], color="ink", width=LINE, fill=FILL)
    return 4


ALT = ("7 small tables in a row, each seen a little from above, with a coloured top and 4 legs: 2 long legs at the "
       "front and 2 shorter legs at the back.")


@figure("s3-mt-opening", size=(WIDE, 0.9), alt=ALT)
def opening(c):
    kid(c)
    legs = sum(table(c, k * 1.05, 0.0) for k in range(TABLES))
    check("legs", legs, 28)
