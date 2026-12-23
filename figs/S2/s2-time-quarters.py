"""S2, Chapter 11, fig:time-quarters. Four clocks one quarter of an hour apart: 3 o'clock, quarter past 3, half past 3 and quarter to 4.

Method: clock() of the kit in four panels, with the name of the time as the caption of each panel. The hour hand moves on a quarter of the way at each step.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import clock

TIMES = ((3, 0, "3 o'clock"), (3, 15, "quarter past 3"), (3, 30, "half past 3"), (3, 45, "quarter to 4"))


ALT = ("Four clock faces in a row. (a) 3 o'clock: the long hand at the 12, the short hand at the 3. (b) Quarter "
       "past 3: the long hand at the 3, the short hand a little past the 3. (c) Half past 3: the long hand at the "
       "6, the short hand half way from the 3 to the 4. (d) Quarter to 4: the long hand at the 9, the short hand "
       "near the 4.")


@figure("s2-time-quarters", size=(FULL, 1.6), panels=4, alt=ALT)
def quarters(*ps):
    for c, (h, m, name) in zip(ps, TIMES):
        kid(c)
        clock(c, h, m, r=1.3, size="footnotesize")
        c.caption = name
