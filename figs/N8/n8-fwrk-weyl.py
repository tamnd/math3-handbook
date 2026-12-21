"""N8, Chapter 4, fig:fwrk-weyl. The fractional parts of n sqrt 2 in ten bins.

For n = 1, ..., N the fractional part of n sqrt 2 falls in the bin j = floor(10 {n sqrt 2}). The program finds the bin
in integers: floor(10 n sqrt 2) = isqrt(200 n^2) and floor(n sqrt 2) = isqrt(2 n^2), so j = isqrt(200 n^2) -
10 isqrt(2 n^2). It checks the ranges of the counts given in the caption: 9 to 11 for N = 100, 99 to 101 for N = 1000
and 998 to 1002 for N = 10000, and that the floating point bins agree.
"""

import math

from mhb.figlib import FULL, figure

NS = (100, 1000, 10000)


def counts(N):
    c = [0] * 10
    for n in range(1, N + 1):
        j = math.isqrt(200 * n * n) - 10 * math.isqrt(2 * n * n)
        x = n * math.sqrt(2)
        assert j == math.floor(10 * (x - math.floor(x)))
        c[j] += 1
    return c


COUNTS = {N: counts(N) for N in NS}
for N, (lo, hi) in zip(NS, ((9, 11), (99, 101), (998, 1002))):
    assert sum(COUNTS[N]) == N and min(COUNTS[N]) == lo and max(COUNTS[N]) == hi

ALT = ("Three bar charts of ten bars each, over the interval from 0 to 1, for N = 100, 1000 and 10000. Each bar is "
       "the count of the fractional parts of n sqrt 2 in a bin of width 0.1, divided by N/10, against a dashed line "
       "at height 1. For N = 100 the bars range from 0.9 to 1.1; for the larger N they are level with the line.")


@figure("n8-fwrk-weyl", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def weyl(*panels):
    for c, N in zip(panels, NS):
        c.axes(0, 1, 0, 1.25, xlabel="", ylabel="", xticks=[0, 0.5, 1], yticks=[0.5, 1], over=0.08, zero="")
        for j, k in enumerate(COUNTS[N]):
            h = k / (N / 10)
            c.region([(j / 10 + 0.01, 0), (j / 10 + 0.09, 0), (j / 10 + 0.09, h), (j / 10 + 0.01, h)],
                     color="accent", k=0.6, edge="accent")
        c.segment((0, 1), (1, 1), color="ink", width=0.5, dash="dashed")
        c.caption = f"$N = {N}$"
