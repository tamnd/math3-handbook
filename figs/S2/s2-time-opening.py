"""S2, Chapter 11, fig:time-opening. Lan's kitchen clock shows twenty past 8, and the timetable of the school bus says 7:50, 8:20 and 8:50.

Method: clock() of the kit at 8:20 on the left; on the right a timetable as a framed card with a title and three times, the second one in the accent.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import LINE, clock

TIMES = ("7:50", "8:20", "8:50")


ALT = ("On the left, a clock with the long hand at the 4 and the short hand just past the 8. On the right, a card "
       "titled School bus lists 7:50, 8:20 and 8:50, with 8:20 in colour.")


@figure("s2-time-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    kid(c)
    clock(c, 8, 20, at=(0.0, 0.0), r=1.3)
    x0, x1, y0, y1 = 3.0, 5.6, -1.25, 1.25
    c.rounded_rect(x0, y0, x1, y1, 0.1, color="ink", width=LINE, fill="white")
    c.text(((x0 + x1) / 2, 0.85), "School bus", size="large")
    c.segment((x0 + 0.15, 0.55), (x1 - 0.15, 0.55), color="ink", width=0.4)
    for i, t in enumerate(TIMES):
        c.text(((x0 + x1) / 2, 0.15 - 0.55 * i), t, size="large", color="accent" if i == 1 else "ink")
