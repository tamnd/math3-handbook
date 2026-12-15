"""S2, milestone check, fig:s2-mile-clocks. Two clocks to read: (a) 3:45, quarter to 4, (b) 8:10.

Method: clock() of the kit in two panels with the letters as captions.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import clock

TIMES = ((3, 45), (8, 10))


@figure("s2-mile-clocks", size=(WIDE, 1.9), panels=2)
def clocks(*ps):
    for c, (h, m) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, r=1.5, size="footnotesize")
