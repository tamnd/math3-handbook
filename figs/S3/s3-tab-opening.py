"""S3, Chapter 3, fig:tab-opening. The opening story: 6 pairs of shoes by the classroom door.

Method: a shoe is seen from above: a rounded sole (a polygon from an oval and a narrower heel) with two lace lines; a left shoe is the mirror of a right shoe, and the two shoes of a pair stand close together. The code counts the shoes it draws and checks 12.
"""
import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s3kit import FILL, LINE, THIN, check

PAIRS = 6


def shoe(c, x, y, left):
    """A shoe seen from above, toe up, with the middle of its sole at (x, y)."""
    t = np.linspace(0, 2 * np.pi, 61)
    w = 0.17 + 0.05 * np.sin(t)          # wider at the toe, which is at the top
    s = -1 if left else 1
    xs = x + w * np.cos(t) + s * 0.03 * np.sin(t)
    ys = y + 0.42 * np.sin(t)
    c.polygon(list(zip(xs, ys)), color="ink", width=LINE, fill=FILL)
    c.segment((x - 0.07, y + 0.05), (x + 0.07, y + 0.05), color="ink", width=THIN)
    c.segment((x - 0.07, y - 0.08), (x + 0.07, y - 0.08), color="ink", width=THIN)


ALT = ("6 pairs of shoes in a row, seen from above. In each pair the two shoes stand close together, and each shoe "
       "has two lace lines.")


@figure("s3-tab-opening", size=(WIDE, 1.1), alt=ALT)
def opening(c):
    kid(c)
    n = 0
    for k in range(PAIRS):
        x = k * 1.05
        shoe(c, x - 0.2, 0.0, True)
        shoe(c, x + 0.2, 0.0, False)
        n += 2
    check("shoes", n, 2 * PAIRS)
