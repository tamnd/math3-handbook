"""S2, Chapter 11, fig:time-elapsed. How long from 3:40 to 4:15? On a time line, a hop of 20 minutes to 4:00, then a hop of 15 minutes to 4:15: 35 minutes in all.

Method: line_with_ticks() of the kit in minutes after 3:00, from 30 to 80, with a tick at each five minutes; the times are written under the line by hand, and hop() draws the two hops. The code checks 20 + 15 = 35.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, hop, line_with_ticks

SCALE = 0.075
NAMES = {30: "3:30", 40: "3:40", 60: "4:00", 75: "4:15"}


ALT = ("A time line from 3:30 to past 4:15 with a tick at every 5 minutes, and the times 3:30, 3:40, 4:00 and 4:15 "
       "under it. Dots mark 3:40 and 4:15; a hop of 20 min goes from 3:40 to 4:00, then a hop of 15 min from 4:00 "
       "to 4:15.")


@figure("s2-time-elapsed", size=(WIDE, 1.5), alt=ALT)
def elapsed(c):
    kid(c)
    check("minutes", (60 - 40) + (75 - 60), 35)
    X = line_with_ticks(c, 30, 82, SCALE, 5, arrows="->", labels=False)
    for v, name in NAMES.items():
        c.label((X(v), -0.2), name, pos="below", math=False, color="ink" if v in (40, 75) else "muted", gap=1.5)
    hop(c, X(40), X(60), label="$20$ min", height=0.55)
    hop(c, X(60), X(75), label="$15$ min", height=0.45)
    for v in (40, 75):
        c.circle((X(v), 0), 0.08, color=None, fill="ink")
