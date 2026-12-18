"""P3, Chapter 5, fig:wconv-escape. Two ways for mass to escape: point masses at n, and normal laws of variance n.

Panel (a) draws the distribution functions of delta_n for n = 1, 2, 4: steps from 0 to 1 at n, which tend to 0 at
each x. Panel (b) draws the distribution functions Phi(x / sqrt(n)) of N(0, n) for n = 1, 10, 100, which tend to
1/2 at each x. Neither limit is a distribution function. The program checks the value of Phi(1 / 10) at n = 100.
"""

import math

from mhb.figlib import FULL, figure


def Fn(n):
    return lambda x: 0.5 * math.erfc(-x / math.sqrt(2 * n))


assert abs(Fn(100)(1) - 0.5398) < 1e-4

ALT = ("Two panels of distribution functions over -6 to 6. (a) Three steps from 0 to 1 at 1, 2 and 4 that move to "
       "the right. (b) Three S-shaped curves that flatten toward the dashed line at height one half.")


@figure("p3-wconv-escape", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def escape(a, b):
    for cv in (a, b):
        cv.axes(-6, 6, 0, 1, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], origin=(-6, 0),
                over=0.6)
    for n, w in zip((1, 2, 4), (0.5, 0.65, 0.8)):
        a.path([(-6, 0), (n, 0)], color="series1", width=w)
        a.path([(n, 1), (6, 1)], color="series1", width=w)
        a.point((n, 1), color="series1", r=1.5)
        a.point((n, 0), color="series1", r=1.5, hollow=True)
    a.caption = r"$\delta_n$, $n = 1, 2, 4$"
    for n, w in zip((1, 10, 100), (0.5, 0.65, 0.8)):
        b.function(Fn(n), -6, 6, n=200, color="series1", width=w)
    b.segment((-6, 0.5), (6, 0.5), color="series2", dash="dashed")
    b.caption = r"$N(0, n)$, $n = 1, 10, 100$"
