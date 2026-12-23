"""S2, Chapter 11, fig:time-fives. A clock at twenty past 3, with the minutes 5, 10, ..., 55 outside the face: the minute hand points to the 4, which is 20 minutes.

Method: clock() of the kit at 3:20, and fives() of the chapter helper s2time for the counts in fives.
"""
from mhb.figlib import HALF, figure
from mhb.figlib.school import kid

from s2kit import clock
from s2time import fives


ALT = ("A big clock face with the numbers 1 to 12, and outside it the minutes 0 at the 12, then 5, 10, 15 and so on "
       "up to 55 at the 11. The long hand points to the 4, next to 20 outside, and the short hand is just past the "
       "3.")


@figure("s2-time-fives", size=(HALF, 2.4), alt=ALT)
def five_minutes(c):
    kid(c)
    clock(c, 3, 20, r=1.3)
    fives(c, r=1.3)
    c.label((0, 1.56), "0", pos="center", size="footnotesize", color="accent", math=False)
