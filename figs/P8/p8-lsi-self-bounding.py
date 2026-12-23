"""P8, Chapter 5, fig:lsi-self-bounding. Tails of the longest increasing chain and the bounds for a self-bounding function.

For n = 1000 the program draws 20000 random permutations with a fixed seed, finds the length L_n by patience sorting,
and counts the samples with L_n <= x and L_n >= x. The bounds are exp(-m h((x - m)/m)) with h(u) = (1 + u) log(1 + u)
- u and the mean m of the samples. The scale is the logarithm to the base 10. The program checks that the bounds are
above the shares, and it checks the readings of the alt text.
"""

import math
from bisect import bisect_left

import numpy as np

from mhb.figlib import WIDE, figure

N, RUNS = 1000, 20_000


def length(y):
    tops = []
    for v in y:
        j = bisect_left(tops, v)
        if j == len(tops):
            tops.append(v)
        else:
            tops[j] = v
    return len(tops)


rng = np.random.default_rng(5)
SAMPLE = np.array([length(rng.random(N).tolist()) for _ in range(RUNS)])
M = SAMPLE.mean()
assert math.isclose(M, 58.2, abs_tol=0.05), M


def bound(x):
    u = x / M - 1
    return -M * ((1 + u) * math.log1p(u) - u) / math.log(10)


LOW = [(x, math.log10((SAMPLE <= x).mean())) for x in range(SAMPLE.min(), math.floor(M) + 1)]
HIGH = [(x, math.log10((SAMPLE >= x).mean())) for x in range(math.ceil(M), SAMPLE.max() + 1)]
assert all(y <= bound(x) for x, y in LOW + HIGH)
TAIL = dict(LOW + HIGH)
assert all(math.isclose(TAIL[x], -4, abs_tol=0.5) for x in (49, 70))
assert all(math.isclose(bound(x), -3, abs_tol=0.1) for x in (32, 89))
X0, X1, BOT = 28, 92, -4.5

ALT = ("Over x from 28 to 92, on a logarithmic scale, a narrow solid peak at the mean 58 falls to about one in "
       "ten thousand near 49 and near 70. A wide dashed curve with its top 1 at the mean falls to about "
       "one thousandth near 32 and near 89.")


@figure("p8-lsi-self-bounding", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def tails(a):
    a.axes(X0, X1, BOT, 0.3, xlabel="x", ylabel="", xticks=[30, 40, 50, 60, 70, 80, 90], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], origin=(X0, BOT), over=0.02, zero="")
    a.curve([(x, bound(x)) for x in np.linspace(X0, X1, 193)], color="ink", width=1.0, dash="dashed")
    a.curve(LOW, color="accent", width=1.2)
    a.curve(HIGH, color="accent", width=1.2)
