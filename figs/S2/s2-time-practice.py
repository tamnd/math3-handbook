"""S2, Chapter 11, fig:time-practice. Four clocks to read: (a) 7:15, (b) 10:45, (c) 1:35, (d) 6:50.

Method: clock() of the kit in four panels with the letters as captions.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import clock

TIMES = ((7, 15), (10, 45), (1, 35), (6, 50))


@figure("s2-time-practice", size=(FULL, 1.6), panels=4)
def practice(*ps):
    for c, (h, m) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, r=1.3, size="footnotesize")
