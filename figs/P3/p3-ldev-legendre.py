"""P3, Chapter 8, fig:ldev-legendre. The Legendre transform for the Poisson law with the mean 1.

Panel (a) draws Lambda(theta) = e^theta - 1 and the line theta -> 2 theta. The largest gap 2 theta - Lambda(theta)
is at theta = log 2, and its size is I(2) = 2 log 2 - 1 = 0.386; the program finds it by a grid search and checks
both values. Panel (b) draws I(x) = x log x - x + 1 on [0, 4] with the point (2, I(2)) and checks that I(1) = 0.
"""

import math

from mhb.figlib import FULL, figure


def lam(t):
    return math.exp(t) - 1


def rate(x):
    return 1.0 if x == 0 else x * math.log(x) - x + 1


GRID = [-1 + 2.5 * i / 100000 for i in range(100001)]
TSTAR = max(GRID, key=lambda t: 2 * t - lam(t))
assert abs(TSTAR - math.log(2)) < 1e-4
assert abs(2 * TSTAR - lam(TSTAR) - 0.386) < 5e-4 and abs(rate(2) - (2 * math.log(2) - 1)) < 1e-12
assert rate(1) == 0 and all(rate(x / 10) > 0 for x in range(0, 41) if x != 10)

ALT = ("Two panels. (a) A convex curve rises from about -0.6 to about 3.5, and a straight line through the origin "
       "with the slope 2 crosses it twice. A vertical segment at theta = log 2 marks the largest gap between the "
       "line and the curve. (b) A convex curve that starts at 1 for x = 0, touches 0 at x = 1 and rises to about "
       "2.5 at x = 4, with a dot at (2, 0.386).")


@figure("p3-ldev-legendre", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def legendre(a, b):
    a.axes(-1, 1.6, -2, 3.6, xlabel=r"\theta", ylabel="", xticks=[-1, 1], yticks=[-2, 2], origin=(0, 0), zero="",
           over=0.2)
    a.function(lam, -1, 1.5, n=120, color="series1", width=1.0)
    a.function(lambda t: 2 * t, -1, 1.6, n=2, color="series2", width=0.8)
    t = math.log(2)
    a.segment((t, lam(t)), (t, 2 * t), color="series3", width=1.0)
    a.point((t, lam(t)), color="series3", r=1.3)
    a.point((t, 2 * t), color="series3", r=1.3)
    a.label((t, lam(t)), "I(2)", pos="below right", size="footnotesize", color="series3")
    a.label((1.5, lam(1.5)), r"\Lambda(\theta)", pos="left", size="footnotesize", color="series1")
    a.label((1.45, 2.9), r"2\theta", pos="below right", size="footnotesize", color="series2")
    a.segment((t, 0), (t, lam(t)), color="muted", width=0.5, dash="dashed")
    a.label((t, 0), r"\log 2", pos="below", size="footnotesize")
    a.caption = r"$\Lambda$ and the line $2\theta$"
    b.axes(0, 4.2, 0, 2.7, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2], origin=(0, 0), over=0.2)
    b.function(rate, 0, 4, n=160, color="series1", width=1.0)
    b.point((2, rate(2)), color="series3", r=1.3)
    b.label((2, rate(2)), r"(2, I(2))", pos="below right", size="footnotesize", color="series3")
    b.point((1, 0), color="series1", r=1.3)
    b.label((3.3, rate(3.3)), "I(x)", pos="left", size="footnotesize", color="series1")
    b.caption = r"the rate function $I$"
