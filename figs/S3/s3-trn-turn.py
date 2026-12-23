"""S3, Chapter 4, fig:trn-turn. The turn-around rule: (a) 21 counters in 3 rows of 7; (b) the same array after a quarter turn, which is 7 rows of 3.

Method: array() of the school kit, with the same step and size in both panels so the counters match. The code checks that both arrays have 21 counters.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, kid

from s3kit import check

STEP, R = 0.5, 0.17


ALT = ("(a) 3 rows of 7: a wide array of counters in a frame. (b) 7 rows of 3: the same counters in a tall, narrow "
       "frame.")


@figure("s3-trn-turn", size=(FULL, 2.0), panels=2, ratios=(1.5, 1), alt=ALT)
def turn(a, b):
    kid(a)
    kid(b)
    pa = array(a, 3, 7, step=STEP, r=R)
    pb = array(b, 7, 3, step=STEP, r=R)
    check("counters in (a)", len(pa), 21)
    check("counters in (b)", len(pb), 21)
    a.caption = "3 rows of 7"
    b.caption = "7 rows of 3"
