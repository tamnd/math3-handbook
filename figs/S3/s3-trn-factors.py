"""S3, Chapter 4, fig:trn-factors. The names in a multiplication: an array of 3 rows of 7 with the factor 3 down the left side, the factor 7 along the top, and the product 21 under it.

Method: array() of the school kit; a thin line with end ticks along the top and the left side marks the length that each factor counts, with the factor next to it. The code checks 21 counters.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import array, kid

from s3kit import THIN, check

ROWS, COLS = 3, 7
STEP, R = 0.55, 0.18


def bracket(c, p, q, tick):
    """A thin line from p to q with a short tick at each end, pointing by tick."""
    c.segment(p, q, color="ink", width=THIN)
    for e in (p, q):
        c.segment(e, (e[0] + tick[0], e[1] + tick[1]), color="ink", width=THIN)


ALT = ("An array of 3 rows of 7 counters in a frame. A bracket along the top has 7 over it, and a bracket down the "
       "left side has 3 beside it. Under the array: 3 times 7 equals 21.")


@figure("s3-trn-factors", size=(WIDE, 2.0), alt=ALT)
def factors(c):
    kid(c)
    pts = array(c, ROWS, COLS, step=STEP, r=R)
    check("counters", len(pts), ROWS * COLS)
    right, bottom = (COLS - 1) * STEP, -(ROWS - 1) * STEP
    top, left = 0.45, -0.45
    bracket(c, (-R, top), (right + R, top), (0, -0.12))
    c.label((right / 2, top + 0.32), "7")
    bracket(c, (left, R), (left, bottom - R), (0.12, 0))
    c.label((left - 0.35, bottom / 2), "3")
    c.label((right / 2, bottom - 0.75), r"3 \times 7 = 21")
