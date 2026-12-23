"""S2, milestone check, fig:s2-mile-clocks. Two clocks to read: (a) 3:45, quarter to 4, (b) 8:10.

Method: clock() of the kit in two panels with the letters as captions.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import clock

TIMES = ((3, 45), (8, 10))


ALT = ("Two clock faces with the numbers 1 to 12. (a) The long hand points to the 9, and the short hand is three "
       "quarters of the way from the 3 to the 4. (b) The long hand points to the 2, and the short hand is just past "
       "the 8.")


@figure("s2-mile-clocks", size=(WIDE, 1.9), panels=2, alt=ALT)
def clocks(*ps):
    for c, (h, m) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, r=1.5, size="footnotesize")
