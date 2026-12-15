"""P1, Chapter 13, fig:metropolis-trace. The Metropolis chain for the density f(x) proportional to
e^{-(x-2)^2/2} + e^{-(x+2)^2/2}, the mixture of N(-2, 1) and N(2, 1) with equal weights, with uniform proposals on
[x - w, x + w] and the start x = 0.

Panels (a) and (b): the first 2000 states for the step sizes w = 0.5 and w = 2.5, from numpy's default
generator with the seed 13. With small steps the chain stays in one hump for hundreds of steps; with w = 2.5 it moves
between the humps often. Panel (c): the histogram of 10^5 states with w = 2.5, after 1000 steps of burn-in, against
the density with its constant 1/(2 sqrt(2 pi)). The program checks that the acceptance rates are near 0.91 and 0.65
(within 0.03), as the Go test of examples/P1/sampling finds, and that the long run has the mean within 0.15 of 0 and
the second moment within 0.3 of 5.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)


def f(x):
    return math.exp(-(x - 2) ** 2 / 2) + math.exp(-(x + 2) ** 2 / 2)


def run(w, n):
    xs, x, fx, acc = [], 0.0, f(0.0), 0
    steps = RNG.uniform(-w, w, n)
    us = RNG.random(n)
    for k in range(n):
        y = x + steps[k]
        fy = f(y)
        if us[k] * fx < fy:
            x, fx, acc = y, fy, acc + 1
        xs.append(x)
    return np.array(xs), acc / n


SMALL, AS = run(0.5, 2000)
BIG, AB = run(2.5, 2000)
LONG, AL = run(2.5, 101_000)
LONG = LONG[1000:]
assert abs(AS - 0.91) < 0.03 and abs(AB - 0.65) < 0.03, (AS, AB)
assert abs(LONG.mean()) < 0.15 and abs((LONG ** 2).mean() - 5) < 0.3, (LONG.mean(), (LONG ** 2).mean())
W = 0.25
EDGES = np.arange(-6, 6 + W / 2, W)
HIST = np.histogram(LONG, bins=EDGES)[0] / (len(LONG) * W)
C = 1 / (2 * math.sqrt(2 * math.pi))

ALT = ("Three panels. (a) A path over 2000 steps between the levels -5 and 5 that stays near 2 or near -2 for "
       "long stretches. (b) A path that jumps between the two levels often. (c) A histogram with two humps, "
       "at -2 and 2, and the curve of the two-hump density through the tops of its bars.")


@figure("p1-metropolis-trace", size=(FULL, 2.0), panels=3, share=False, aspect="auto", ratios=(1, 1, 0.9), alt=ALT)
def trace(a, b, c):
    for p, xs, cap in ((a, SMALL, r"$w = 0.5$"), (b, BIG, r"$w = 2.5$")):
        p.axes(0, 2050, -5.5, 5.5, xlabel="t", ylabel="", xticks=[1000, 2000], yticks=[-4, -2, 0, 2, 4],
               origin=(0, -5.5), zero="", over=0.0)
        p.path([(t, x) for t, x in enumerate(xs)], color="accent", width=0.35)
        p.caption = cap
    c.axes(-5.5, 5.5, 0, 0.25, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2],
           origin=(-5.5, 0), zero="", over=0.0)
    for lo, h in zip(EDGES, HIST):
        if -5.5 <= lo and lo + W <= 5.5:
            c.polygon([(lo, 0), (lo + W, 0), (lo + W, h), (lo, h)], fill="light", color="muted",
                      width=style.CONSTR)
    c.function(lambda x: C * f(x), -5.5, 5.5, color="accent", width=style.CURVE)
    c.caption = r"$10^5$ states, $w = 2.5$"
