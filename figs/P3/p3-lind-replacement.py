"""P3, Chapter 7, fig:lind-replacement. Lindeberg's replacement of twenty signs by normal variables.

H_j is the sum of j independent N(0, 1/20) variables and 20 - j fair signs times 1/sqrt(20). For f(x) = cos(tx),
E f(H_j) = exp(-t^2 j / 40) cos(t / sqrt 20)^(20 - j). The three panels draw these values against j = 0, ..., 20 for
t = 1, 2, 3 (dots), with the normal values exp(-t^2/2) (dashed). The program checks the values 0.12613 and 0.13534
for t = 2 and the largest step 0.00048 of ex:lind-replacement-steps.
"""

import math

from mhb.figlib import FULL, figure


def mean_cos(t, j):
    return math.exp(-t * t * j / 40) * math.cos(t / math.sqrt(20)) ** (20 - j)


TS = (1, 2, 3)
V = {t: [mean_cos(t, j) for j in range(21)] for t in TS}
assert round(V[2][0], 5) == 0.12613 and round(V[2][20], 5) == 0.13534
assert round(max(abs(V[2][j + 1] - V[2][j]) for j in range(20)), 5) == 0.00048
assert all(abs(V[t][20] - math.exp(-t * t / 2)) < 1e-12 for t in TS)

RANGES = {1: (0.6035, 0.607, [0.604, 0.605, 0.606]), 2: (0.125, 0.136, [0.126, 0.13, 0.134]),
          3: (0.007, 0.0115, [0.008, 0.01])}
assert all(lo < min(V[t]) and max(V[t]) < hi for t, (lo, hi, _) in RANGES.items())

ALT = ("Three panels over j from 0 to 20, each with 21 dots that rise to a dashed line. (a) For t = 1 the dots rise "
       "from 0.6040 to 0.6065. (b) For t = 2 they rise from 0.1261 to 0.1353. (c) For t = 3 they rise from 0.0076 "
       "to 0.0111. Each step is small.")


@figure("p3-lind-replacement", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def replacement(*cs):
    for c, t, col in zip(cs, TS, ("series1", "series2", "series3")):
        lo, hi, ticks = RANGES[t]
        c.axes(0, 21, lo, hi, xlabel="j", ylabel="", xticks=[10, 20], yticks=ticks, origin=(0, lo),
               over=(hi - lo) / 20)
        c.segment((0, math.exp(-t * t / 2)), (21, math.exp(-t * t / 2)), color="ink", dash="dashed")
        for j, v in enumerate(V[t]):
            c.point((j, v), color=col, r=1.1)
        c.caption = rf"$t = {t}$"
