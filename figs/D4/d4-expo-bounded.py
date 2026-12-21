"""D4, Chapter 7, fig:expo-bounded. The bound of thm:expo-bounded-differences against the observed tails of the
triangle count of G(30, 1/2).

The method: the triangle count T of G(30, 1/2) is a function of the m = C(30, 2) = 435 edge indicators, and a change
of one edge changes T by at most n - 2 = 28. So the theorem gives P(|T - E T| >= 28 s) <= 2 exp(-2 s^2/435). The
program draws 2000 graphs from Python's random.Random(8), counts the triangles with bit sets, and plots the fraction
of graphs with |T - E T| >= 28 s, with E T = C(30, 3)/8 = 507.5. It checks E T, that the bound is 1 up to
s = 12.2 and falls below 0.05 between s = 28.3 and 28.4, that the largest observed s is 12.2, and that the observed
fractions at s = 2 and s = 4 are 917/2000 = 0.4585 and 257/2000 = 0.1285. The variance of T is
4060 (7/64) + 435 (28)(27)/64 = 5582.5, so its standard deviation is about 74.7, or 2.67 in units of 28.
"""

import math
import random
from fractions import Fraction

from mhb.figlib import FULL, figure

N, SAMPLES = 30, 2000
M = math.comb(N, 2)
MEAN = Fraction(math.comb(N, 3), 8)
rng = random.Random(8)


def triangles():
    adj = [0] * N
    for v in range(1, N):
        for u in range(v):
            if rng.random() < 0.5:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    t = 0
    for v in range(N):
        for u in range(v):
            if adj[v] >> u & 1:
                t += bin(adj[u] & adj[v] & ((1 << u) - 1)).count("1")
    return t


S = sorted(abs(triangles() - MEAN) / (N - 2) for _ in range(SAMPLES))


def tail(s):
    return sum(1 for x in S if x >= s) / SAMPLES


def bound(s):
    return min(1.0, 2 * math.exp(-2 * s * s / M))


VAR = Fraction(math.comb(N, 3)) * Fraction(7, 64) + M * (N - 2) * (N - 3) * Fraction(1, 64)
assert MEAN == Fraction(1015, 2) and M == 435 and VAR == Fraction(11165, 2)
assert bound(12.2) == 1 > bound(12.3) and bound(28.3) > 0.05 > bound(28.4)
T2, T4 = tail(2), tail(4)
assert round(float(S[-1]), 1) == 12.2 and (T2 * SAMPLES, T4 * SAMPLES) == (917, 257)

ALT = ("Two curves over s from 0 to 32: the bound min(1, 2 exp(-2 s^2/435)), which stays at 1 up to s = 12.2 and "
       "falls below 0.05 near s = 28.3, and the observed fraction of 2000 graphs G(30, 1/2) whose triangle count is at "
       "least 28 s from its mean 507.5. The observed fraction is %.4f at s = 2 and %.4f at s = 4, and the "
       "largest observed s is %.1f." % (T2, T4, float(S[-1])))


@figure("d4-expo-bounded", size=(FULL, 2.2), aspect="auto", alt=ALT)
def bounded(c):
    c.axes(0, 32, 0, 1, xlabel="s", ylabel="", xticks=[0, 4, 8, 12, 16, 20, 24, 28, 32], yticks=[0.5, 1])
    c.function(bound, 0, 32, color="accent", width=1.2)
    pts = [(0.0, 1.0)]
    for i, x in enumerate(S):
        pts += [(float(x), 1 - i / SAMPLES), (float(x), 1 - (i + 1) / SAMPLES)]
    pts.append((32.0, 0.0))
    c.path(pts, color="ink", width=0.8)
    c.label((20, bound(20)), r"2e^{-2s^2/435}", pos="above right", size="footnotesize")
    c.label((3, tail(3)), "observed", pos="above right", size="footnotesize", math=False)
