"""S2, Chapter 2, fig:count-tens-line. Count on by tens from 365 to 425 on a number line: six hops of ten; the hop from 395 to 405 goes past 400.

Method: a line from 360 to 430 with a short tick at each ten and a long tick at 400 (the hundred), named over the line; the stops 365, 375, ..., 425 as points with their numbers under the line, and hop() from each stop to the next with the label +10. The code checks the stops.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, hop

A, B, S = 360, 430, 0.17
STOPS = list(range(365, 426, 10))


ALT = ("A number line with dots at 365, 375, 385, 395, 405, 415 and 425, and six hops of +10 from one dot to the "
       "next. A long tick marked 400 stands between 395 and 405, and the hop from 395 to 405 jumps over it.")


@figure("s2-count-tens-line", size=(FULL, 1.25), alt=ALT)
def tens(c):
    kid(c)
    check("stops", STOPS, [365, 375, 385, 395, 405, 415, 425])

    def X(v):
        return (v - A) * S

    c.path([(X(A), 0), (X(B) + 0.35, 0)], color="ink", width=0.6, arrow="->")
    for v in range(A, B + 1, 10):
        t = 0.3 if v == 400 else 0.12
        c.segment((X(v), -t), (X(v), t), color="ink", width=1.0 if v == 400 else 0.5)
    c.label((X(400), 0.3), "400", pos="above", size="normalsize", gap=1)
    for v in STOPS:
        c.point((X(v), 0), color="accent", r=2.0)
        c.label((X(v), -0.2), str(v), pos="below", size="normalsize", color="ink", gap=1.5)
    for u, v in zip(STOPS, STOPS[1:]):
        hop(c, X(u) + 0.05, X(v) - 0.05, 0.0, "+10", height=1.0 if u == 395 else 0.6, size="footnotesize")
