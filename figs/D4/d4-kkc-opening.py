"""D4, Chapter 12, fig:kkc-opening. The probability that a random 3-uniform hypergraph on n vertices has a perfect
matching, against p, for n = 6, 9 and 12.

The method: for n = 6 the 10 perfect matchings use disjoint pairs of triples, so the probability is exactly
1 - (1 - p^2)^10, and the program checks this formula against the count over all 2^20 hypergraphs at p = 1/4. For
n = 9 and n = 12 the program gives each triple a uniform number U and finds, for each sample, the least p at which
the triples with U <= p hold a perfect matching: the least, over the perfect matchings, of the largest U of their
triples. The curve is the fraction of the 20000 samples (seed 2026) with this value at most p. The program checks
the median of each sample and the exact critical probability for n = 6.
"""

import itertools
import math
from fractions import Fraction

import numpy as np

from mhb.figlib import WIDE, figure

SEED, SAMPLES = 2026, 20000


def matchings(n):
    out = []

    def rec(rest, acc):
        if not rest:
            out.append(acc)
            return
        a = rest[0]
        for b, c in itertools.combinations(rest[1:], 2):
            rec(tuple(x for x in rest if x not in (a, b, c)), acc + [(a, b, c)])

    rec(tuple(range(n)), [])
    return out


def exact6(p):
    return 1 - (1 - p * p) ** 10


# n = 6: check the formula by a count over all hypergraphs at p = 1/4.
TRIPLES6 = list(itertools.combinations(range(6), 3))
PM6 = [[TRIPLES6.index(t) for t in m] for m in matchings(6)]
assert len(PM6) == 10 and len({i for m in PM6 for i in m}) == 20
COUNT = [0] * 21
for mask in range(1 << 20):
    if any(mask >> m[0] & 1 and mask >> m[1] & 1 for m in PM6):
        COUNT[bin(mask).count("1")] += 1
Q = Fraction(1, 4)
assert sum(c * Q ** k * (1 - Q) ** (20 - k) for k, c in enumerate(COUNT)) == 1 - (1 - Q * Q) ** 10
PC6 = math.sqrt(1 - 2 ** -0.1)
assert f"{PC6:.3f}" == "0.259"

RNG = np.random.default_rng(SEED)
LEAST = {}
for n in (9, 12):
    triples = list(itertools.combinations(range(n), 3))
    index = {t: i for i, t in enumerate(triples)}
    pm = np.array([[index[t] for t in m] for m in matchings(n)])
    assert len(pm) == math.factorial(n) // (6 ** (n // 3) * math.factorial(n // 3))
    parts = []
    for _ in range(SAMPLES // 500):
        u = RNG.random((500, len(triples)))
        parts.append(u[:, pm].max(axis=2).min(axis=1))
    LEAST[n] = np.sort(np.concatenate(parts))
MEDIAN = {n: float(np.median(v)) for n, v in LEAST.items()}
assert (f"{MEDIAN[9]:.3f}", f"{MEDIAN[12]:.3f}") == ("0.145", "0.090")

PS = [i / 400 for i in range(0, 181)]


def ecdf(n, p):
    return float(np.searchsorted(LEAST[n], p, side="right")) / SAMPLES


ALT = ("Three rising curves of the probability of a perfect matching against p from 0 to 0.45. The curve for n = 12 "
       "rises first and crosses 1/2 near p = 0.090, the curve for n = 9 crosses near 0.145, and the curve for n = 6 "
       "crosses at 0.259. A dashed line marks the height 1/2.")


@figure("d4-kkc-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 0.45, 0, 1, xlabel="p", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[0.5, 1], over=0.04)
    c.segment((0, 0.5), (0.45, 0.5), color="muted", dash="dashed")
    c.curve([(p, ecdf(12, p)) for p in PS], color="series1")
    c.curve([(p, ecdf(9, p)) for p in PS], color="series2")
    c.curve([(p, exact6(p)) for p in PS], color="series3")
    for x in (MEDIAN[12], MEDIAN[9], PC6):
        c.point((x, 0.5), r=1.8)
    c.label((0.095, 0.8), "n = 12", pos="left", size="footnotesize")
    c.label((0.19, 0.8), "n = 9", pos="left", size="footnotesize")
    c.label((0.34, 0.62), "n = 6", pos="right", size="footnotesize")
