"""S2, Chapter 7, fig:est-round-hundred. The number line from 300 to 400: 324 is nearer to 300, so it rounds to 300; 368 is nearer to 400, so it rounds to 400. A dashed line marks 350, the middle.

Method: line_with_ticks() of the kit with a tick at each ten and a number at 300, 350 and 400; dots at 324 and 368 with their numbers below, and hop() arrows over the line to the nearest hundred. The code checks the distances.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, hop, line_with_ticks

SCALE = 0.04


ALT = ("A number line from 300 to 400 with a tick at each ten and the numbers 300, 350 and 400; a dashed line goes "
       "up from 350. A dot at 324 has an arrow back to 300, and a dot at 368 has an arrow on to 400.")


@figure("s2-est-round-hundred", size=(FULL * 0.85, 1.5), alt=ALT)
def round_hundred(c):
    kid(c)
    X = line_with_ticks(c, 300, 400, SCALE, 10, every=5, arrows="")
    c.segment((X(350), 0.2), (X(350), 0.85), color="muted", width=0.6, dash="dashed")
    for n, near in ((324, 300), (368, 400)):
        check(f"{n} is nearer to {near}", abs(n - near) < abs(n - (700 - near)), True)
        c.circle((X(n), 0), 0.08, color=None, fill="accent")
        c.label((X(n), -0.2), str(n), pos="below", size="normalsize", color="accent", gap=1.5)
        hop(c, X(n), X(near), height=0.55)
    c.path([(X(300) - 0.2, -0.6), (X(400) + 0.2, 0.9)], color=None)
