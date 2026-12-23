"""T3, Chapter 10, fig:anls-brun-titchmarsh. Primes in intervals of length y <= 2000, against 2y/log y.

The program checks that (10^6, 10^6 + 1000] has 75 primes, that the largest number for this length and
10^6 <= x <= 1.1 * 10^6 is 92, and that both counts stay below 2y/log y."""

import numpy as np

from _anpt import primes
from mhb.figlib import FULL, figure

LOW, SPAN, TOP = 10 ** 6, 10 ** 5, 2000
is_prime = np.zeros(LOW + SPAN + TOP + 1, dtype=np.int64)
is_prime[primes(LOW + SPAN + TOP)] = 1
PI = np.cumsum(is_prime)
START = PI[LOW: LOW + SPAN + 1]
assert PI[LOW + 1000] - PI[LOW] == 75
YS = list(range(2, 40, 2)) + list(range(40, TOP + 1, 20))
MOST = [int((PI[LOW + y: LOW + SPAN + y + 1] - START).max()) for y in YS]
FIRST = [int(PI[y]) for y in YS]
BOUND = [2 * y / np.log(y) for y in YS]
assert MOST[YS.index(1000)] == 92
assert all(m < b and f < b for m, f, b in zip(MOST, FIRST, BOUND))
print(BOUND[-1], FIRST[-1], MOST[-1])
ALT = ("Three curves that rise from near 0, for lengths up to 2000. The solid curve 2y/log y is the highest and ends at %d. The "
       "dotted curve, the number of primes up to y, ends at %d. The dashed curve, the largest number of primes in an "
       "interval near one million, is the lowest and ends at %d." % (BOUND[-1], FIRST[-1], MOST[-1]))


@figure("t3-anls-brun-titchmarsh", size=(FULL * 0.85, 2.7), aspect="auto", alt=ALT)
def intervals(c):
    c.axes(0, 2, 0, 550, xlabel="y", ylabel="", xticks=[0.5, 1, 1.5, 2], xticklabels=["500", "1000", "1500", "2000"],
           yticks=[100, 200, 300, 400, 500], origin=(0, 0), over=0.08, zero="0")
    for ys, color, dash, name, pos in ((BOUND, "series1", "solid", r"2y/\log y", "above left"),
                                       (FIRST, "series3", "dotted", r"\pi(y)", "above left"),
                                       (MOST, "series2", "dashed", r"\text{near } 10^6", "below right")):
        c.curve([(y / 1000, v) for y, v in zip(YS, ys)], color=color, dash=dash, width=1.2)
        k = YS.index(1500)
        c.label((1.5, ys[k]), name, pos=pos, size="small", color=color)
