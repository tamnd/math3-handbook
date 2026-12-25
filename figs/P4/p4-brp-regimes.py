"""P4, Chapter 8, fig:brp-regimes. The extinction probability for Poisson offspring as a function of the mean m."""

import math

import numpy as np

from mhb.figlib import FULL, figure


def q(m):
    """The least root of e^{-m(1-s)} = s, by bisection for m > 1, where f(s) - s < 0 between the roots."""
    if m <= 1:
        return 1.0
    lo, hi = 0.0, 1 / m   # f'(q) = mq < 1, so q < 1/m, and f(1/m) < 1/m
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.exp(-m * (1 - mid)) > mid else (lo, mid)
    return hi


assert abs(q(1.5) - 0.417) < 5e-4 and abs(q(2) - 0.203) < 5e-4 and abs(q(1.1) - 0.824) < 5e-4
MS = np.linspace(1.001, 3.5, 160)
assert all(q(x) > q(y) for x, y in zip(MS, MS[1:]))

ALT = ("The graph of the extinction probability q against the mean m from 0 to 3.5. It is the constant 1 up to m = 1. "
       "There it has a corner, and then it falls, steeply at first and more slowly later. Two dots mark 0.417 at "
       "m = 1.5 and 0.203 at m = 2.")


@figure("p4-brp-regimes", size=(0.8 * FULL, 2.2), aspect="auto", alt=ALT)
def regimes(c):
    c.axes(0, 3.5, 0, 1.0, xlabel="m", ylabel="q", xticks=[1, 1.5, 2, 3], yticks=[0.5, 1], over=0.15)
    c.helper((1, 0), (1, 1))
    c.curve([(0, 1), (1, 1)] + [(float(m), q(m)) for m in MS], color="series1")
    for m, name in ((1.5, "0.417"), (2, "0.203")):
        c.point((m, q(m)), name, pos="above right", size="footnotesize")
    c.text((0.5, 0.12), "extinction for certain", size="footnotesize", color="muted")
    c.text((2.75, 0.55), "survival with probability $1 - q$", size="footnotesize", color="muted")
