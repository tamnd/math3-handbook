"""N6, Chapter 6, fig:mct-sophomore. Both sides of the dream of a sophomore.

Left: x^(-x) on (0, 1], with the area under it shaded. It starts at 1, has its maximum e^(1/e) at x = 1/e, and
returns to 1. Right: the partial sums S_N of sum n^(-n) for N = 1, ..., 8 as dots, with the value 1.29129 of the
integral as a dashed line.

The program checks the maximum, the integral with a midpoint sum, and that S_6 is within 2e-6 of the sum.
"""

import math

from mhb.figlib import FULL, figure

SUM = 1.2912859970626636


def f(x):
    return x ** -x if x > 0 else 1.0


m = 400000
quad = sum(f((i + 0.5) / m) for i in range(m)) / m
assert abs(quad - SUM) < 1e-6
assert abs(f(1 / math.e) - math.exp(1 / math.e)) < 1e-12
assert all(f(1 / math.e) >= f(i / 1000) for i in range(1, 1001))
partial = [sum(n ** -n for n in range(1, N + 1)) for N in range(1, 9)]
assert 0 < SUM - partial[5] < 2e-6

ALT = ("Two panels. Left: a hump-shaped curve over the interval from 0 to 1 that starts at height 1, rises to about "
       "1.44 at x = 1 over e, and comes back to 1 at x = 1, with the area under it shaded. Right: eight dots for the "
       "partial sums at N = 1 to 8, rising from 1 through 1.25 and then lying on a dashed line at height 1.29129.")


@figure("n6-mct-sophomore", size=(FULL * 0.95, 2.0), panels=2, aspect="auto", alt=ALT)
def sophomore(left, right):
    left.axes(0, 1.08, 0, 1.6, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.44], over=0.12)
    pts = [(0, 0)] + [(i / 200, f(i / 200)) for i in range(0, 201)] + [(1, 0)]
    left.region(pts, color="series1", k=0.8)
    left.function(f, 0, 1, n=200, color="series1", width=1.2)
    left.point((1 / math.e, math.exp(1 / math.e)))
    left.caption = r"$x^{-x}$, area $1.29129$"
    right.axes(0, 8.6, 0.9, 1.35, xlabel="N", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[1, 1.1, 1.2, 1.3],
               origin=(0, 0.9), zero="", over=0.3)
    right.path([(0, SUM), (8.4, SUM)], color="muted", dash="dashed", width=0.8)
    for N, s in enumerate(partial, start=1):
        right.point((N, s), color="series2")
    right.caption = r"partial sums $S_N$"
