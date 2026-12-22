"""S3, Chapter 2, fig:arr-count. One array of 3 rows of 5, counted two ways: (a) a ring round each row, with the running totals 5, 10, 15 at the right; (b) a ring round each column, with the running totals 3, 6, 9, 12, 15 under it.

Method: array() of the school kit without its frame; the rings are rounded rectangles in the accent colour. The code checks that both counts end at 15.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import array, kid

from s3kit import check

ROWS, COLS, STEP = 3, 5, 0.6


ALT = ("The same array of 3 rows of 5 counters, drawn twice. (a) by rows: a ring round each row, with 5, 10 and 15 "
       "at the right of the rows. (b) by columns: a ring round each of the 5 columns, with 3, 6, 9, 12 and 15 under "
       "them.")


@figure("s3-arr-count", size=(FULL, 1.9), panels=2, alt=ALT)
def count(a, b):
    kid(a)
    kid(b)
    m = 0.27
    array(a, ROWS, COLS, step=STEP, frame=False)
    t = 0
    for i in range(ROWS):
        y = -i * STEP
        a.rounded_rect(-m, y - m, (COLS - 1) * STEP + m, y + m, 0.2, color="accent", width=1.0)
        t += COLS
        a.text(((COLS - 1) * STEP + 0.6, y), str(t))
    check("rows", t, 15)
    a.caption = "by rows"
    array(b, ROWS, COLS, step=STEP, frame=False)
    t = 0
    for j in range(COLS):
        x = j * STEP
        b.rounded_rect(x - m, -(ROWS - 1) * STEP - m, x + m, m, 0.2, color="accent", width=1.0)
        t += ROWS
        b.text((x, -(ROWS - 1) * STEP - 0.6), str(t))
    check("columns", t, 15)
    b.caption = "by columns"
