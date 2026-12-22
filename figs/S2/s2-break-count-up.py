"""S2, Chapter 5, fig:break-count-up. 62 - 38 by counting up on an empty number line: from 38 hop 2 to 40, then 20 to 60, then 2 to 62. The hops add up to 24.

Method: open_line() of the kit with the marks 38, 40, 60 and 62 at x = (n - 36) * 0.2, so the distances follow the numbers; hop() for each step with its size over it. The code checks 2 + 20 + 2 = 62 - 38.
"""
from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid

from s2kit import check, hop, mark, open_line

STOPS = (38, 40, 60, 62)


def X(n):
    return (n - 36) * 0.2


ALT = ("An empty number line with marks at 38, 40, 60 and 62. Three hops go to the right: a small hop +2 from 38 to "
       "40, a big hop +20 from 40 to 60, and a small hop +2 from 60 to 62.")


@figure("s2-break-count-up", size=(WIDE, 1.3), alt=ALT)
def count_up(c):
    kid(c)
    open_line(c, X(35), X(65))
    for n in STOPS:
        mark(c, X(n), 0, str(n), size="large")
    steps = [b - a for a, b in zip(STOPS, STOPS[1:])]
    check("hops", sum(steps), 62 - 38)
    for (a, b), s in zip(zip(STOPS, STOPS[1:]), steps):
        hop(c, X(a), X(b), label=f"+{s}", size="large", height=0.55 if s < 10 else 1.0)
