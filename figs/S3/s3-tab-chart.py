"""S3, Chapter 3, fig:tab-chart. The products on three hundred charts from 1 to 100: (a) the numbers you reach counting in twos; (b) in fives; (c) in tens.

Method: hundred_square() of the school kit with the multiples of 2, 5 and 10 marked; the panels are drawn at one scale. The code checks the number of marked squares: 50, 20 and 10.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import hundred_square, kid

from s3kit import check

STEPS = (2, 5, 10)


@figure("s3-tab-chart", size=(FULL, 2.2), panels=3)
def chart(*panels):
    for p, s in zip(panels, STEPS):
        kid(p, "normalsize")
        marked = range(s, 101, s)
        hundred_square(p, cell=0.5, marked=marked, size="tiny")
        check(f"step {s}", len(marked), 100 // s)
        p.caption = f"steps of {s}"
