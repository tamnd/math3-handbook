"""S2, Chapter 11, fig:time-game. The game Later on: the clock shows quarter to 3, the card says 30 minutes later, and the answer is quarter past 3.

Method: two clock() faces of the kit with an arrow between them and the card as a framed label over the arrow. The code checks 2:45 + 30 minutes = 3:15.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import LINE, check, clock


ALT = ("On the left, a clock showing 2:45, with the long hand at the 9 and the short hand near the 3. An arrow "
       "under a card reading 30 minutes later points to a second clock on the right, with the long hand at the 3 "
       "and the short hand just past the 3, and a question mark under it.")


@figure("s2-time-game", size=(FULL, 1.8), alt=ALT)
def later(c):
    kid(c)
    t = 2 * 60 + 45 + 30
    check("later", (t // 60, t % 60), (3, 15))
    clock(c, 2, 45, at=(0.0, 0.0), r=1.2, size="footnotesize")
    clock(c, 3, 15, at=(5.6, 0.0), r=1.2, size="footnotesize")
    c.arrow((1.6, 0.0), (4.0, 0.0), color="accent", width=1.2)
    c.rounded_rect(1.75, 0.25, 3.85, 0.95, 0.08, color="ink", width=LINE, fill="white")
    c.text((2.8, 0.6), "30 minutes later", size="footnotesize")
    c.text((0.0, -1.55), "2:45", size="large")
    c.text((5.6, -1.55), "?", size="large", color="accent")
