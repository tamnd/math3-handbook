"""S2, Chapter 7, fig:est-round-ten. The number line from 40 to 50: 43 is nearer to 40, so it rounds to 40; 47 is nearer to 50, so it rounds to 50. A dashed line marks 45, the middle.

Method: line_with_ticks() of the kit with a tick at each one and a number at 40, 45 and 50; dots at 43 and 47 with their numbers below, and hop() arrows over the line to the nearest ten. The code checks the distances 3 < 7 and 3 < 7.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, hop, line_with_ticks

SCALE = 0.4


ALT = ("A number line from 40 to 50 with a tick at each one and the numbers 40, 45 and 50; a dashed line goes up "
       "from 45. A dot at 43 has an arrow back to 40, and a dot at 47 has an arrow on to 50.")


@figure("s2-est-round-ten", size=(FULL * 0.85, 1.5), alt=ALT)
def round_ten(c):
    kid(c)
    X = line_with_ticks(c, 40, 50, SCALE, 1, every=5, arrows="")
    c.segment((X(45), 0.2), (X(45), 0.85), color="muted", width=0.6, dash="dashed")
    for n, near in ((43, 40), (47, 50)):
        check(f"{n} is nearer to {near}", abs(n - near) < abs(n - (90 - near)), True)
        c.circle((X(n), 0), 0.08, color=None, fill="accent")
        c.label((X(n), -0.2), str(n), pos="below", size="normalsize", color="accent", gap=1.5)
        hop(c, X(n), X(near), height=0.55)
    c.path([(X(40) - 0.2, -0.6), (X(50) + 0.2, 0.9)], color=None)
