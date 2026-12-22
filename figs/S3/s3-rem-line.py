"""S3, Chapter 7, fig:rem-line. 29 / 6 on a number line from 0 to 30: four hops of 6 reach 24, and a short hop of 5 reaches 29.

Method: line_with_ticks() of the kit with a number at each multiple of 6 and short ticks at each whole number, and hop() of the kit for the hops; the short hop is below the line. The code checks 4 x 6 + 5 = 29.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s3kit import check, hop, line_with_ticks, mark

STEP = 6


ALT = ("A number line from 0 to 30 with a small tick at each number; 0, 6, 12, 18, 24 and 30 are written under it, "
       "and 29 above it. Four hops above the line, each labelled 6, go from 0 to 24. A short hop below the line, "
       "labelled 5, goes from 24 to 29.")


@figure("s3-rem-line", size=(FULL, 1.4), alt=ALT)
def line(c):
    kid(c, "normalsize")
    X = line_with_ticks(c, 0, 30, 0.42, STEP, small=1)
    for k in range(4):
        hop(c, X(k * STEP), X((k + 1) * STEP), label="6")
    hop(c, X(24), X(29), label="5", below=True, height=0.45)
    mark(c, X(29), 0.0, "29", below=False)
    check("4 hops and 5 more", 4 * STEP + 5, 29)
