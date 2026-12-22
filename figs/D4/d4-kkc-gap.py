"""D4, Chapter 12, fig:kkc-gap. The expectation threshold and the critical probability of the perfect matchings of
K_n, both times n, against even n.

The method: the band holds n q(PM_n). Its lower edge is n (2 (n-1)!!)^(-2/n), from the cover by all the perfect
matchings, and its upper edge is n ((n-1)!!)^(-2/n), from the spread measure of Section 12.3. The program checks
that n q equals the lower edge for n = 4 and n = 6, from q = 6^(-1/2) and q = 30^(-1/3) found by the search over
covers of the Go package. The dots are n p_c: exact for n = 4 and n = 6 (from the counts of the graphs on 6 and 15
edges that hold a perfect matching, and bisection), and for n = 8, ..., 20 the median of 4000 samples (seed 2026)
of the least p at which G_p holds a perfect matching, where each edge gets a uniform number U and G_p holds the
edges with U <= p. The dashed curve is ln n - ln ln 2, the limit form of n p_c from Section 4.7. The program checks
the numbers of the caption.
"""

import itertools
import math
import random
from functools import lru_cache

from mhb.figlib import WIDE, figure

SEED, SAMPLES = 2026, 4000


def dfact(m):
    r = 1
    while m > 1:
        r, m = r * m, m - 2
    return r


def low(n):
    return n * (2 * dfact(n - 1)) ** (-2 / n)


def high(n):
    return n * dfact(n - 1) ** (-2 / n)


def has_pm(n, adj):
    @lru_cache(None)
    def rec(mask):
        if mask == 0:
            return True
        v = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << v)
        nb = adj[v] & rest
        while nb:
            w = (nb & -nb).bit_length() - 1
            nb &= nb - 1
            if rec(rest & ~(1 << w)):
                return True
        return False

    return rec((1 << n) - 1)


def exact_pc(n):
    edges = list(itertools.combinations(range(n), 2))
    counts = [0] * (len(edges) + 1)
    for mask in range(1 << len(edges)):
        adj = [0] * n
        for i, (a, b) in enumerate(edges):
            if mask >> i & 1:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
        if has_pm(n, tuple(adj)):
            counts[bin(mask).count("1")] += 1
    m = len(edges)

    def mu(p):
        return sum(c * p ** k * (1 - p) ** (m - k) for k, c in enumerate(counts))

    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mu(mid) <= 0.5 else (lo, mid)
    return lo


def least_p(n, rng):
    edges = list(itertools.combinations(range(n), 2))
    u = [rng.random() for _ in edges]
    order = sorted(range(len(edges)), key=lambda i: u[i])

    def holds(k):
        adj = [0] * n
        for i in order[:k]:
            a, b = edges[i]
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        return has_pm(n, tuple(adj))

    lo, hi = n // 2 - 1, len(edges)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if holds(mid) else (mid, hi)
    return u[order[hi - 1]]


assert abs(low(4) - 4 * 6 ** -0.5) < 1e-12 and abs(low(6) - 6 * 30 ** (-1 / 3)) < 1e-12
PC = {4: exact_pc(4), 6: exact_pc(6)}
assert abs(PC[4] - math.sqrt(1 - 2 ** (-1 / 3))) < 1e-12
RNG = random.Random(SEED)
for n in range(8, 21, 2):
    PC[n] = sorted(least_p(n, RNG) for _ in range(SAMPLES))[SAMPLES // 2]
NPC = {n: n * p for n, p in PC.items()}
assert [f"{NPC[n]:.2f}" for n in (4, 6, 20)] == ["1.82", "2.31", "3.56"]
assert f"{high(20):.2f}" == "2.63" and all(NPC[n] > high(n) for n in range(8, 21, 2))
assert all(low(n) < high(n) < math.e for n in range(4, 25, 2))


def asym(n):
    return math.log(n) - math.log(math.log(2))


ALT = ("A narrow band for n q between two increasing curves, from about 1.6 and 2.3 at n = 4 to about 2.5 and 2.6 at "
       "n = 24, both below e. Dots for n p_c rise from 1.82 at n = 4 to 3.56 at n = 20, above the band from n = 8 "
       "on, close to a dashed curve ln n - ln ln 2.")


@figure("d4-kkc-gap", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def gap(c):
    c.axes(4, 24, 0, 4, xlabel="n", ylabel="", xticks=[4, 8, 12, 16, 20, 24], yticks=[1, 2, 3, 4], origin=(4, 0))
    ns = list(range(4, 25, 2))
    c.region([(n, low(n)) for n in ns] + [(n, high(n)) for n in reversed(ns)], color="series1")
    c.curve([(n, low(n)) for n in ns], color="series1")
    c.curve([(n, high(n)) for n in ns], color="series1")
    c.segment((4, math.e), (24, math.e), color="muted", dash="dotted")
    c.curve([(4 + i / 10, asym(4 + i / 10)) for i in range(201)], color="series2", dash="dashed")
    for n, v in NPC.items():
        c.point((n, v), r=1.8, color="series2")
    c.label((24, math.e), "e", pos="right", size="footnotesize")
    c.label((14, 2.0), "n \\, q", pos="center", size="footnotesize")
    c.label((14, 3.75), "n \\, p_c", pos="center", size="footnotesize")
