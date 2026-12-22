"""S2, Chapter 2, fig:count-line-1000. Top: a number line from 0 to 1000 with a tick at each hundred. Bottom: the part from 400 to 500 with a tick at each ten. The point 430 is on both.

Method: line_with_ticks() twice at one width: 0 to 1000 at 0.0118 a unit, 400 to 500 at ten times that scale; two dashed lines join 400 and 500 of the top line to the ends of the bottom line; a point at 430 on both lines. The code checks that both lines have the same width.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, line_with_ticks

S = 0.0118
N = 430


ALT = ("Top: a number line from 0 to 1000 with a tick at each hundred and a dot at 430. Bottom: dashed lines open "
       "out the part from 400 to 500 into a long line with a tick at each ten, 400, 410, up to 500, and a dot at "
       "430.")


@figure("s2-count-line-1000", size=(FULL, 1.85), alt=ALT)
def zoom(c):
    kid(c)
    top = line_with_ticks(c, 0, 1000, S, 100, y=2.2, size="footnotesize")
    bot = line_with_ticks(c, 400, 500, 10 * S, 10, y=0.0, size="footnotesize")
    check("width", round(top(1000) - top(0), 6), round(bot(500) - bot(400), 6))
    for v, w in ((400, 400), (500, 500)):
        c.segment((top(v), 1.62), (bot(w), 0.25), color="muted", width=0.5, dash="dashed")
    for X, y in ((top, 2.2), (bot, 0.0)):
        c.point((X(N), y), color="accent", r=2.4)
        c.label((X(N), y + 0.2), str(N), pos="above", size="normalsize", color="accent", gap=1)
