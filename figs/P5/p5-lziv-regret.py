"""P5, Chapter 6, fig:lziv-regret. The regret of two rules for the texts with n = 50 bits and k ones.

The estimator starts each count with 1/2 and the other rule with 1. The regret is log 1/q(x) - n h(k/n). The program
checks the numbers of the caption and the bounds (log n)/2 + 1 and log(n + 1).
"""

import math

from mhb.figlib import FULL, figure

N = 50


def lg(x):
    return math.lgamma(x) / math.log(2)


def regret(k, start):
    """The product of the chances is B(k + s, n - k + s) / B(s, s) for the start value s."""
    cost = lg(N + 2 * start) + 2 * lg(start) - lg(2 * start) - lg(k + start) - lg(N - k + start)
    return cost + sum(j * math.log2(j / N) for j in (k, N - k) if j)


HALF = [regret(k, 0.5) for k in range(N + 1)]
ONE = [regret(k, 1.0) for k in range(N + 1)]
BOUND = 0.5 * math.log2(N) + 1
assert all(abs(got - want) < 6e-3 for got, want in (
    (min(HALF), 3.16), (max(HALF), 3.65), (BOUND, 3.82), (ONE[25], 2.52), (ONE[0], 5.67)))
assert max(HALF) < BOUND and abs(ONE[0] - math.log2(N + 1)) < 1e-9
assert min(ONE) == ONE[25] and HALF[25] == min(HALF)

ALT = ("Two rows of 51 marks over the axis from k = 0 to k = 50. The points stay between 3.16 and 3.65 and are nearly "
       "level, with the largest values at the two ends. The circles form a valley: 5.67 at both ends, below the points "
       "from k = 6 to k = 44, and 2.52 in the middle. A dashed horizontal line at 3.82 lies above all points.")
assert ONE[5] > HALF[5] and ONE[6] < HALF[6]


@figure("p5-lziv-regret", size=(FULL, 2.2), aspect="auto", alt=ALT)
def regrets(c):
    c.axes(0, 52, 0, 6, xlabel="k", ylabel="", xticks=[10, 20, 30, 40, 50], yticks=[1, 2, 3, 4, 5, 6], over=0.4)
    c.segment((0, BOUND), (51, BOUND), color="ink", width=0.8, dash="dashed")
    for k in range(N + 1):
        c.point((k, ONE[k]), color="ink", hollow=True, r=1.5)
        c.point((k, HALF[k]), color="accent", r=1.5)
