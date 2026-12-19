"""S24, Chapter 8, fig:sql-squeeze (03-sql-rules.md).

The squeeze: the dots a_n = sin(n)/n (n in radians) lie between the dots -1/n and 1/n (hollow), which both tend to
0. So a_n tends to 0 too.
"""
import math

from mhb.figlib import WIDE, figure

N = range(1, 31)
assert all(-1 / n <= math.sin(n) / n <= 1 / n for n in N)

ALT = ("Axes with n from 0 to 30 and the height from -1 to 1. Two rows of hollow dots on the curves 1/n above and "
       "-1/n below, both closing in on the n-axis. Between them, filled dots of sin(n)/n jump up and down and are "
       "squeezed towards 0.")


@figure("s24-sql-squeeze", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def squeeze(c):
    c.axes(0, 33, -1.05, 1.05, xlabel="n", ylabel="", xticks=[10, 20, 30], yticks=[-1, 1], over=0.3,
           xticklabels=["", "", ""])
    for x in (10, 20, 30):   # set below the dashed curve -1/n and the points near the axis
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=10)
    c.function(lambda x: 1 / x, 0.95, 31, color="muted", dash="dashed", width=0.8)
    c.function(lambda x: -1 / x, 0.95, 31, color="muted", dash="dashed", width=0.8)
    for n in N:
        c.point((n, 1 / n), color="muted", hollow=True, r=1.4)
        c.point((n, -1 / n), color="muted", hollow=True, r=1.4)
        c.point((n, math.sin(n) / n), color="accent", r=1.6)
    c.label((3, 1 / 3), "\\frac{1}{n}", pos="above right", size="footnotesize", color="muted")
    c.label((3, -1 / 3), "-\\frac{1}{n}", pos="below right", size="footnotesize", color="muted")
