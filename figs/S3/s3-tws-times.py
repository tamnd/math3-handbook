"""S3, Chapter 11, fig:tws-times. Ben's bar of 5 marbles, and under it Kim's bar of 3 parts, each as long as Ben's bar, with a brace under Kim's bar and a question mark; the names stand on the left.

Method: bar() of the school kit for both bars with the same unit, a brace under Kim's bar, and the names as text. The code checks 3 x 5 = 15.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s3kit import check

U = 0.3
H = 0.6


ALT = ("Two bars, with the names at the left. Ben: one part marked 5. Kim, under it: 3 parts marked 5, each as long "
       "as Ben's bar, with a brace and a question mark under the whole bar.")


@figure("s3-tws-times", size=(FULL, 1.6), alt=ALT)
def times(c):
    kid(c)
    check("Kim's marbles", 3 * 5, 15)
    bar(c, [5], ["5"], at=(0, 0), unit=U, h=H, math=False)
    n = bar(c, [5] * 3, ["5"] * 3, at=(0, -1.0), unit=U, h=H, math=False)
    c.brace((n, -1.1), (0, -1.1), "?", math=False)
    c.text((-0.2, H / 2), "Ben", pos="left")
    c.text((-0.2, -1.0 + H / 2), "Kim", pos="left")
