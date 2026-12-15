"""P1, Chapter 3, fig:rv-quantile. A distribution function with a jump and a flat part, and its quantile function.

F rises as 0.3 x on [0, 1), jumps from 0.3 to 0.6 at x = 1, rises to 0.8 at x = 2, stays at 0.8 on [2, 3], and rises
to 1 at x = 4. The quantile function Q(u) = inf {x : F(x) >= u} is flat at 1 for u in (0.3, 0.6] (the jump of F)
and jumps from 2 to 3 at u = 0.8 (the flat part of F). The program computes Q by bisection from its definition and
checks it against the formula, and checks Q(u) <= x exactly when u <= F(x) on a grid.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure


def F(x):
    x = Fr(x)
    if x < 0:
        return Fr(0)
    if x < 1:
        return Fr(3, 10) * x
    if x < 2:
        return Fr(6, 10) + Fr(2, 10) * (x - 1)
    if x < 3:
        return Fr(8, 10)
    if x < 4:
        return Fr(8, 10) + Fr(2, 10) * (x - 3)
    return Fr(1)


def Q(u):
    u = Fr(u)
    if u <= Fr(3, 10):
        return u / Fr(3, 10)
    if u <= Fr(6, 10):
        return Fr(1)
    if u <= Fr(8, 10):
        return 1 + (u - Fr(6, 10)) / Fr(2, 10)
    return 3 + (u - Fr(8, 10)) / Fr(2, 10)


def q_bisect(u, lo=Fr(-1), hi=Fr(5), steps=40):
    for _ in range(steps):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if F(mid) >= u else (mid, hi)
    return hi


for k in range(1, 100):
    u = Fr(k, 100)
    assert abs(q_bisect(u) - Q(u)) < Fr(1, 10 ** 9)
    for j in range(-10, 51):
        x = Fr(j, 10)
        assert (Q(u) <= x) == (u <= F(x))

ALT = ("Two panels. On the left a distribution function on [-0.5, 4.5]: a ramp from 0 to 0.3, a jump to 0.6 at x = 1, "
       "a ramp to 0.8 at x = 2, a flat part at 0.8 up to x = 3, and a ramp to 1 at x = 4. The jump and the flat part "
       "are in the accent. On the right its quantile function on (0, 1): a ramp to 1 at u = 0.3, a flat part at 1 up to "
       "u = 0.6, a ramp to 2 at u = 0.8, a jump to 3, and a ramp to 4 at u = 1. The flat part and the jump are in the "
       "accent.")

SX, SY = 1.0, 2.0     # the vertical scale of probabilities in (a)


@figure("p1-quantile", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def quant(a, b):
    a.axes(-0.5, 4.6, 0, SY, xlabel="x", ylabel="F(x)", xticks=[1, 2, 3, 4],
           yticks=[0.3 * SY, 0.6 * SY, 0.8 * SY, SY], yticklabels=["0.3", "0.6", "0.8", "1"], origin=(0, 0))
    a.curve([(-0.5, 0), (0, 0), (1, 0.3 * SY)], color="ink")
    a.curve([(1, 0.6 * SY), (2, 0.8 * SY)], color="ink")
    a.curve([(2, 0.8 * SY), (3, 0.8 * SY)], color="accent", width=2.4)
    a.curve([(3, 0.8 * SY), (4, SY), (4.6, SY)], color="ink")
    a.segment((1, 0.3 * SY), (1, 0.6 * SY), color="accent", width=0.8, dash="dashed")
    a.point((1, 0.3 * SY), hollow=True, color="accent")
    a.point((1, 0.6 * SY), color="accent")
    a.caption = "distribution function $F$"
    b.axes(0, 1.15, 0, 4.4, xlabel="u", ylabel="F^{-1}(u)", xticks=[0.3, 0.6, 0.8, 1],
           xticklabels=["0.3", "0.6", "0.8", "1"], yticks=[1, 2, 3, 4], origin=(0, 0))
    b.curve([(0, 0), (0.3, 1)], color="ink")
    b.curve([(0.3, 1), (0.6, 1)], color="accent", width=2.4)
    b.curve([(0.6, 1), (0.8, 2)], color="ink")
    b.curve([(0.8, 3), (1, 4)], color="ink")
    b.segment((0.8, 2), (0.8, 3), color="accent", width=0.8, dash="dashed")
    b.point((0.8, 2), color="accent")
    b.point((0.8, 3), hollow=True, color="accent")
    b.caption = "quantile function $F^{-1}$"
