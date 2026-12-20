"""N7, Chapter 4, fig:hahn-banach-limit. The sequence of the squares and its averages over windows.

x_k = 1 when k is a square and x_k = 0 otherwise. Its averages over windows of n terms,
(x_m + ... + x_(m+n-1))/n, are at most w(n) = (largest number of squares in n consecutive integers)/n, and
w(n) <= (1 + sqrt(n))/n. So each Banach limit gives L(x) = 0, while limsup x_k = 1. The program computes w(n) for
n <= 60 over all windows that start at m < 4000, and checks the bound, w(1) = 1 and w(50) = 7/50.
"""

import math

from mhb.figlib import FULL, figure

K = 40
NMAX = 60
SQUARES = {j * j for j in range(1, 200)}


def x(k):
    return 1 if k in SQUARES else 0


PREFIX = [0]
for k in range(1, 4100):
    PREFIX.append(PREFIX[-1] + x(k))


def w(n):
    return max(PREFIX[m + n - 1] - PREFIX[m - 1] for m in range(1, 4000)) / n


W = [w(n) for n in range(1, NMAX + 1)]
assert all(W[n - 1] <= (1 + math.sqrt(n)) / n + 1e-15 for n in range(1, NMAX + 1))
assert W[0] == 1 and abs(W[49] - 7 / 50) < 1e-15

ALT = ("Two panels. Left: dots at height 1 above k = 1, 4, 9, 16, 25 and 36, and dots at height 0 at the other k up to "
       "40. Right: for n from 1 to 60, dots for the largest average of the sequence over n consecutive terms. They "
       "fall from 1 toward 0, and stay under the curve (1 + sqrt(n))/n.")


@figure("n7-hahn-banach-limit", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def banach_limit(left, right):
    left.axes(0, K + 1, 0, 1.15, xlabel="k", ylabel="", xticks=[1, 10, 20, 30, 40], yticks=[1], over=1.2)
    for k in range(1, K + 1):
        if x(k):
            left.segment((k, 0), (k, 1), color="series1", width=0.6)
        left.point((k, x(k)), r=0.9 if not x(k) else 1.3, color="series1")
    left.caption = "$x_k = 1$ when $k$ is a square"
    right.axes(0, NMAX + 1, 0, 1.15, xlabel="n", ylabel="", xticks=[1, 20, 40, 60], yticks=[0.5, 1], over=1.8)
    right.function(lambda n: min(1.15, (1 + math.sqrt(n)) / n), 1.5, NMAX, n=200, color="series2", width=0.9)
    for n in range(1, NMAX + 1):
        right.point((n, W[n - 1]), r=0.9, color="series1")
    right.label((30, (1 + math.sqrt(30)) / 30), r"\tfrac{1 + \sqrt n}{n}", pos="above right", size="scriptsize",
                color="series2", gap=2)
    right.caption = "largest average over $n$ terms"
