"""N8, Chapter 7, fig:psum-aliasing. The waves sin(2 pi x) and sin(10 pi x), sampled 4 times per unit.

The frequencies 1 and 5 = 1 + 4 have the same values at the points n/4. The program checks this for |n| <= 40, and
checks that the waves differ at x = 1/8.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def low(x):
    return math.sin(2 * PI * x)


def high(x):
    return math.sin(10 * PI * x)


assert all(abs(low(n / 4) - high(n / 4)) < 1e-12 for n in range(-40, 41))
assert abs(low(1 / 8) + high(1 / 8)) < 1e-12 and low(1 / 8) > 0.7

ALT = ("Two waves over the interval from 0 to 2. The solid one makes two full waves, and the dashed one makes ten. "
       "They agree at the nine marked sample points 0, 1/4, 1/2 and so on up to 2, where both have the values 0, 1, 0, "
       "-1 in turn.")


@figure("n8-psum-aliasing", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def aliasing(c):
    c.axes(0, 2, -1.15, 1.15, xlabel="x", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2],
           xticklabels=["0", r"\frac14", r"\frac12", r"\frac34", "1", r"\frac54", r"\frac32", r"\frac74", "2"],
           yticks=[-1, 0, 1], over=0.05, zero="", origin=(0.0, -1.15))
    c.segment((0, 0), (2, 0), color="muted", width=0.4)
    c.function(high, 0, 2, n=800, color="series2", width=0.7, dash="dashed")
    c.function(low, 0, 2, n=300, color="series1", width=1.1)
    for n in range(9):
        c.point((n / 4, low(n / 4)), r=1.8)
