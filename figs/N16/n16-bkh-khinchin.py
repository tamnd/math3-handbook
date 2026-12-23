"""N16, Chapter 3, fig:bkh-khinchin. The measure of the return for the golden rotation and A = [0, 0.3).

The bar at n has the height max(0, 0.3 - ||n alpha||). The program checks this formula by the overlap of the arcs. It
asserts that the bars above 0.08 are at n = 3, 5, 8, 10, 11, 13, 16, 18, 21, 23, 24, ..., with gaps of at most 3, and
that the mean over 10^5 values of n is close to 0.09.
"""

import math

from mhb.figlib import FULL, figure

GOLD, L, N = (math.sqrt(5) - 1) / 2, 0.3, 60


def dist(t):
    t %= 1
    return min(t, 1 - t)


def overlap(n):
    a = (-n * GOLD) % 1
    return sum(max(0.0, min(L, a + L + k) - max(0.0, a + k)) for k in (-1, 0))


V = [max(0.0, L - dist(n * GOLD)) for n in range(1, N + 1)]
assert all(abs(v - overlap(n)) < 1e-12 for n, v in enumerate(V, 1))
GOOD = [n for n, v in enumerate(V, 1) if v > L * L - 0.01]
assert GOOD[:11] == [3, 5, 8, 10, 11, 13, 16, 18, 21, 23, 24]
assert max(b - a for a, b in zip(GOOD, GOOD[1:])) == 3
assert abs(sum(max(0.0, L - dist(n * GOLD)) for n in range(1, 10 ** 5 + 1)) / 10 ** 5 - L * L) < 1e-4

ALT = ("Sixty bars with heights between 0 and 0.3. The highest are at 8, 13, 21, 34 and 55. Many bars have the height "
       "0. A dashed line at 0.09 crosses the bars, and at most two bars in a row end below the line at 0.08.")


@figure("n16-bkh-khinchin", size=(FULL, 2.2), aspect="auto", alt=ALT)
def khinchin(c):
    c.axes(0, N + 1.5, 0, 0.3, xlabel="n", ylabel=r"m(A \cap R_\alpha^{-n}A)",
           xticks=[3, 5, 8, 13, 21, 34, 55], yticks=[0.09, 0.3], yticklabels=["0.09", "0.3"], over=0.0)
    for n, v in enumerate(V, 1):
        if v > 0:
            c.segment((n, 0), (n, v), color="accent" if n in GOOD else "muted", width=2.6)
    c.segment((0, L * L), (N + 1.5, L * L), color="ink", width=0.8, dash="dashed")
