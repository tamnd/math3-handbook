"""S3, Chapter 11, fig:tws-choose. Four bars for one step: (a) parts 9 and 6 with a question mark over the whole; (b) the whole 15 over a part of 9 and a part with a question mark; (c) 3 equal parts of 5 with a question mark over the whole; (d) the whole 15 over 3 equal parts with a question mark in each.

Method: bar() of the school kit in four panels with one unit. The code checks 9 + 6 = 15 and 3 x 5 = 15.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import bar, kid

from s3kit import check

U = 0.4
BARS = (
    ([9, 6], ["9", "6"], "?"),
    ([9, 6], ["9", "?"], "15"),
    ([5, 5, 5], ["5", "5", "5"], "?"),
    ([5, 5, 5], ["?", "?", "?"], "15"),
)


ALT = ("Four bars, each with a brace over it. (a) Parts 9 and 6, with a question mark over the whole. (b) 15 over "
       "the whole; the parts are 9 and a question mark. (c) 3 equal parts, each 5, with a question mark over the "
       "whole. (d) 15 over the whole; 3 equal parts, each with a question mark.")


@figure("s3-tws-choose", size=(FULL, 2.2), panels=4, cols=2, alt=ALT)
def choose(a, b, c, d):
    check("parts", 9 + 6, 15)
    check("equal parts", 3 * 5, 15)
    for p, (parts, labels, total) in zip((a, b, c, d), BARS):
        kid(p)
        bar(p, parts, labels, unit=U, h=0.6, total=total, math=False)
