"""S2, Chapter 11, fig:time-digital. Three times on a clock face and on a digital clock: 9:05, 4:40 and 11:55.

Method: clock() of the kit over digital() of the chapter helper s2time, in three panels.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import clock
from s2time import digital

TIMES = ((9, 5), (4, 40), (11, 55))


@figure("s2-time-digital", size=(FULL, 2.4), panels=3)
def digital_clocks(*ps):
    for c, (h, m) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, at=(0.0, 0.0), r=1.2, size="footnotesize")
        digital(c, (0.0, -1.85), f"{h}:{m:02d}")
