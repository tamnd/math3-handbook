"""P1, Chapter 3, fig:rv-cdf-continuous. Two continuous distribution functions.

(a) A point uniform in [0, 1]: F(x) = 0 for x < 0, x on [0, 1], 1 for x > 1. (b) The waiting time T = -ln(1 - omega)
for a point omega uniform in [0, 1): F(t) = 1 - e^{-t} for t >= 0. The program checks P(T <= t) = 1 - e^{-t} at a few
points by the preimage [0, 1 - e^{-t}] of [0, t].
"""

import math

from mhb.figlib import FULL, figure

for t in (0.5, 1.0, 2.0, 3.0):
    w = 1 - math.exp(-t)                   # T(omega) <= t exactly when omega <= w
    assert abs(-math.log(1 - w) - t) < 1e-12

ALT = ("Two panels. On the left the graph of the uniform distribution function: 0 left of 0, a straight ramp from "
       "(0, 0) to (1, 1), then 1. On the right the graph of 1 - e^(-t), which starts at 0 at t = 0 and rises toward "
       "the dashed line at height 1.")

H = 1.6


@figure("p1-cdf-continuous", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def cont(a, b):
    a.axes(-0.6, 1.7, 0, H, xlabel="x", ylabel="F(x)", xticks=[0, 1], yticks=[H], yticklabels=["1"],
           origin=(0, 0))
    a.curve([(-0.6, 0), (0, 0), (1, H), (1.7, H)])
    a.caption = "uniform in $[0, 1]$"
    b.axes(-0.6, 4.6, 0, H, xlabel="t", ylabel="F(t)", xticks=[1, 2, 3, 4], yticks=[H], yticklabels=["1"],
           origin=(0, 0))
    b.construction((0, H), (4.6, H), dash="dashed")
    b.curve([(-0.6, 0), (0, 0)])
    b.function(lambda t: H * (1 - math.exp(-t)), 0, 4.6, color="accent")
    b.caption = "waiting time, $1 - e^{-t}$"
