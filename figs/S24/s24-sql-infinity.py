"""S24, Chapter 8, fig:sql-infinity (04-sql-growth.md).

The definition of "tends to infinity" for a_n = sqrt(n). For the level M = 5, every term from N = 26 on is above the
level, since sqrt(n) > 5 exactly when n > 25. For a higher level, N must be larger: M = 10 needs N = 101.
"""
import math

from mhb.figlib import WIDE, figure

assert math.sqrt(25) == 5 and all(math.sqrt(n) > 5 for n in range(26, 61))

ALT = ("Axes with n from 0 to 60 and the height from 0 to 8. Dots of the square roots of n rise along a flattening "
       "curve. A dashed horizontal line at the height 5 is labelled M, and a dashed vertical line at n = 26 is "
       "labelled N. All dots right of the vertical line lie above the horizontal one.")


@figure("s24-sql-infinity", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def infinity(c):
    c.axes(0, 61, 0, 8.2, xlabel="n", ylabel="a_n", xticks=[20, 40, 60], yticks=[5], over=0.6)
    c.region([(26, 5), (61, 5), (61, 8.2), (26, 8.2)], color="accent")
    c.segment((0, 5), (61, 5), color="muted", dash="dashed")
    c.segment((26, 0), (26, 8.2), color="muted", dash="dashed")
    c.label((0, 5), "M", pos="above right", size="footnotesize")
    c.label((26, 0), "N = 26", pos="below right", size="footnotesize")
    for n in range(1, 61):
        c.point((n, math.sqrt(n)), color="accent" if n >= 26 else "ink", r=1.2)
