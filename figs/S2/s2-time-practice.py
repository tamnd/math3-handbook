"""S2, Chapter 11, fig:time-practice. Four clocks to read: (a) 7:15, (b) 10:45, (c) 1:35, (d) 6:50.

Method: clock() of the kit in four panels with the letters as captions.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import clock

TIMES = ((7, 15), (10, 45), (1, 35), (6, 50))


ALT = ("Four clock faces in a row. (a) The long hand points to the 3 and the short hand is just past the 7. (b) The "
       "long hand points to the 9 and the short hand is near the 11. (c) The long hand points to the 7 and the "
       "short hand is between the 1 and the 2. (d) The long hand points to the 10 and the short hand is near the 7.")


@figure("s2-time-practice", size=(FULL, 1.6), panels=4, alt=ALT)
def practice(*ps):
    for c, (h, m) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, r=1.3, size="footnotesize")
