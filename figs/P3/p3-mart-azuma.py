"""P3, Chapter 10, fig:mart-azuma. Tails of martingales with increments bounded by 1, against the Azuma bound.

Panel (a): the exact tail P(S_100 >= s) of a fair walk of 100 steps, from the binomial law, for s = 0, 2, ..., 40,
on a log scale, and the Azuma bound exp(-s^2/200). Panel (b): numpy seed 12 throws 100 balls into 100 bins 20000
times, and the dots are the fractions with Z - E[Z] >= s for the number Z of empty bins, with E[Z] = 100 (0.99)^100
= 36.6032; the curve is the same bound. The program checks that the dots and the exact tail lie below the bound.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 100


def walk_tail(s):
    return sum(math.comb(N, j) for j in range(N + 1) if N - 2 * j >= s) / 2 ** N


WALK = {s: walk_tail(s) for s in range(0, 41, 2)}
for s, t in WALK.items():
    assert t <= math.exp(-s * s / 200)
rng = np.random.default_rng(12)
EZ = 100 * 0.99 ** 100
Z = np.array([100 - len(np.unique(rng.integers(0, 100, size=100))) for _ in range(20000)])
BINS = {s: float((Z - EZ >= s).mean()) for s in range(1, 13)}
for s, t in BINS.items():
    assert t <= math.exp(-s * s / 200)
LO = -4.3

ALT = ("Two panels, each on a log scale. (a) Dots for the tail of a fair walk at 100 steps, falling along a curve "
       "and staying under a higher curve for the Azuma bound. (b) Dots for the tail of the number of empty bins, "
       "which fall much faster than the same bound.")


def logy(t):
    return max(LO, math.log10(t))


@figure("p3-mart-azuma", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def azuma(a, b):
    for c, xmax, step in ((a, 40, 10), (b, 40, 10)):
        c.axes(0, xmax, LO, 0, xlabel="s", ylabel="", xticks=list(range(step, xmax + 1, step)),
               yticks=[-4, -3, -2, -1, 0], yticklabels=["10^{-4}", "0.001", "0.01", "0.1", "1"], origin=(0, LO),
               over=1.0, zero="")
        c.curve([(x / 2, logy(math.exp(-(x / 2) ** 2 / 200))) for x in range(0, 2 * xmax + 1)], color="series2",
                width=0.9)
    for s, t in WALK.items():
        if math.log10(t) > LO:
            a.point((s, math.log10(t)), color="series1", r=1.5)
    a.label((30, -4.5 / math.log(10)), r"e^{-s^2/200}", pos="above right", size="footnotesize",
            color="series2")
    a.caption = r"the walk: $\mathbb{P}(S_{100} \ge s)$"
    for s, t in BINS.items():
        if t > 0 and math.log10(t) > LO:
            b.point((s, math.log10(t)), color="series1", r=1.5)
    b.caption = r"empty bins: $\mathbb{P}(Z - \mathbb{E}[Z] \ge s)$"
