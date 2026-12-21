"""N8, Chapter 4, fig:fwrk-digits. The first digits of the powers of 2.

2^n begins with the digit d exactly when the fractional part of n log10 2 lies in [log10 d, log10(d + 1)). The left
panel shows these fractional parts for n = 1, ..., 60, one row for each n, with the cuts at log10 d. The right panel
shows the proportion p(N) of n <= N for which 2^n begins with 1, computed from the exact integers 2^n, against the
limit log10 2 = 0.30103, for N from 10 to 1000 on a logarithmic scale. The program checks that the digit read from the
fractional part agrees with the integer for n <= 1000, that p(10) = 0.3, p(100) = 0.3 and p(1000) = 0.301, and that
p(N) stays in (0.2, 0.30103) for these N.
"""

import math

from mhb.figlib import FULL, figure

LOG2 = math.log10(2)
assert round(LOG2, 5) == 0.30103
FRAC = [n * LOG2 - math.floor(n * LOG2) for n in range(1, 1001)]
FIRST = [int(str(2 ** n)[0]) for n in range(1, 1001)]
for x, d in zip(FRAC, FIRST):
    assert math.log10(d) <= x < math.log10(d + 1)
P = []
ones = 0
for N, d in enumerate(FIRST, start=1):
    ones += d == 1
    P.append(ones / N)
assert (P[9], P[99], P[999]) == (0.3, 0.3, 0.301) and 0.2 < min(P[9:]) and max(P[9:]) < LOG2

ALT = ("Two panels. Left: sixty dots, one row for each n from 1 to 60, at the fractional parts of n log10 2 in the "
       "interval from 0 to 1, with vertical lines at log10 2, ..., log10 9 that cut the interval into the parts of "
       "the digits 1 to 9, widest for 1. Right: the proportion of n up to N for which 2^n begins with 1, for N from "
       "10 to 1000 on a logarithmic scale, a curve that oscillates for small N and settles just under the dashed "
       "line at 0.30103.")


@figure("n8-fwrk-digits", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def digits(left, right):
    left.axes(0, 1, 0, 64, xlabel="", ylabel="n", xticks=[0, 1], yticks=[20, 40, 60], over=0.05, zero="")
    for d in range(2, 10):
        left.segment((math.log10(d), 0), (math.log10(d), 62), color="muted", width=0.4)
    for d in range(1, 10):
        mid = (math.log10(d) + math.log10(d + 1)) / 2
        left.label((mid, 62), str(d), pos="above", size="scriptsize", gap=2)
    for n in range(1, 61):
        left.point((FRAC[n - 1], n), r=0.9, color="series1")
    left.caption = r"$n \log_{10} 2$ modulo $1$"
    right.axes(1, 3, 0.2, 0.34, xlabel="N", ylabel="", xticks=[1, 2, 3], xticklabels=["10", "100", "1000"],
               yticks=[0.25, 0.30103], yticklabels=["0.25", "0.30103"], over=0.02, zero="", origin=(1, 0.2))
    right.segment((1, LOG2), (3, LOG2), color="ink", width=0.5, dash="dashed")
    right.polyline([(math.log10(N), P[N - 1]) for N in range(10, 1001)], color="series2", width=0.7)
    for N in (10, 100, 1000):
        right.point((math.log10(N), P[N - 1]), r=1.2, color="series2")
    right.caption = r"the share of the $2^n$ that begin with $1$"
