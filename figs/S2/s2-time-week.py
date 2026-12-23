"""S2, Chapter 11, fig:time-week. Two weeks in a strip. Today is Tuesday. Lan's birthday is in 10 days: a hop of 7 days to the next Tuesday, then 3 days to Friday.

Method: week() of the chapter helper s2time with fourteen boxes, today filled; hop() of the kit over the boxes. The code checks 7 + 3 = 10 and that day 1 + 10 is a Friday.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, hop
from s2time import DAYS, week


ALT = ("A strip of 14 boxes for two weeks, Mon to Sun twice. The first Tue is shaded and marked today; a hop of 7 "
       "days goes from it to the next Tue, and a hop of 3 days goes on to Fri, marked birthday.")


@figure("s2-time-week", size=(FULL, 1.6), alt=ALT)
def two_weeks(c):
    kid(c)
    check("days", 7 + 3, 10)
    check("Friday", DAYS[(1 + 10) % 7], "Fri")
    xs = week(c, 0.0, 0.0, mark=1, n=14, w=0.5, h=0.55, size="footnotesize")
    hop(c, xs[1], xs[8], y=0.6, label="$7$ days", height=0.6)
    hop(c, xs[8], xs[11], y=0.6, label="$3$ days", height=0.45)
    c.text((xs[1], -0.3), "today", size="footnotesize")
    c.text((xs[11], -0.3), "birthday", size="footnotesize", color="accent")
