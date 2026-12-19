"""N6, Chapter 10, fig:ldiff-averages. The average of a continuous function over a shrinking window.

f(x) = 1 + sin(3x)/2 + x/4, x0 = 1. The average over (x0 - r, x0 + r) is exact from the primitive
F(x) = x - cos(3x)/6 + x^2/8. Left: f on [0, 2] and the rectangle over the window for r = 0.6 with the same area.
Right: A_r f(x0) against r in (0, 1], with the dashed band f(x0) +- omega(r), where omega(r) is the largest value of
|f(y) - f(x0)| on the window, found on a grid of 400 points.

The program checks A_0.6 f(1) = 1.288 and f(1) = 1.321 to three places, and that the averages stay in the band.
"""

import math

from mhb.figlib import FULL, figure

X0, R = 1.0, 0.6


def f(x):
    return 1 + 0.5 * math.sin(3 * x) + x / 4


def F(x):
    return x - math.cos(3 * x) / 6 + x * x / 8


def avg(r):
    return (F(X0 + r) - F(X0 - r)) / (2 * r)


def omega(r):
    return max(abs(f(X0 - r + 2 * r * k / 400) - f(X0)) for k in range(401))


A = avg(R)
assert round(A, 3) == 1.288 and round(f(X0), 3) == 1.321, (A, f(X0))
assert all(abs(avg(r) - f(X0)) <= omega(r) + 1e-12 for r in [0.01 * k for k in range(1, 101)])

ALT = ("Two graphs. Left: a wavy increasing curve on [0, 2], with a shaded rectangle over the window from 0.4 to 1.6 "
       "whose height 1.288 is the average of the curve there. Right: the average at 1 against the radius r from 0 to "
       "1; it starts at 1.321 and moves away slowly, inside two dashed curves that open from the same point.")


@figure("n6-ldiff-averages", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def averages(a, b):
    a.axes(0, 2.1, 0, 1.75, xlabel="x", ylabel="", xticks=[0.4, 1, 1.6], yticks=[1], over=0.12)
    a.region([(X0 - R, 0), (X0 + R, 0), (X0 + R, A), (X0 - R, A)], color="accent")
    a.segment((X0 - R, A), (X0 + R, A), color="accent", width=1.0)
    a.function(f, 0, 2.1, n=200, color="ink", width=1.0)
    a.helper((X0, 0), (X0, f(X0)))
    a.point((X0, f(X0)), color="ink")
    a.caption = r"$r = 0.6$"
    rs = [0.005 * k for k in range(1, 201)]
    b.axes(0, 1.05, 0.8, 1.8, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[1, 1.5], origin=(0, 0.8),
           zero="", over=0.06)
    b.path([(r, f(X0) + omega(r)) for r in rs], color="muted", width=0.7, dash="dashed")
    b.path([(r, f(X0) - omega(r)) for r in rs], color="muted", width=0.7, dash="dashed")
    b.path([(r, avg(r)) for r in rs], color="accent", width=1.1)
    b.point((0, f(X0)), color="ink")
    b.caption = r"$A_r f(1)$"
