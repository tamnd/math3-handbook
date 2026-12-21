"""D4, Chapter 9, fig:jsn-progressions. The probability that a random subset of [100] has no 3-term arithmetic
progression, against the density p, with the bounds of Harris and Janson.

The method: the program lists the N_3 = 2450 progressions {a, a + d, a + 2d} in [100] and counts the ordered pairs of
distinct progressions that share one element (c_1) and two elements (c_2). Then mu = N_3 p^3 and
Delta = c_1 p^5 + c_2 p^4. The upper curve is the least of 1, e^(-mu + Delta/2) and, for Delta >= mu,
e^(-mu^2/(2 Delta)); the lower curve is the larger of Harris's bound (1 - p^3)^N_3 and (1 - p)^100, the
probability of the empty set. For p = 0.02, 0.04, ..., 0.24 the program
draws 20000 random subsets, each number in the set with probability p, from a generator with the seed 5, and the dots
are the fractions with no progression. It checks the counts, the bounds of prop:jsn-progressions, that each estimate
lies within three standard errors of the band between the curves, and the numbers of the caption.
"""

import math
import random
from itertools import combinations

from mhb.figlib import WIDE, figure, style

N, TRIALS, SEED = 100, 20000, 5
APS = [(a, a + d, a + 2 * d) for d in range(1, N) for a in range(1, N - 2 * d + 1)]
N3 = len(APS)
CONTAINS = {x: [] for x in range(1, N + 1)}
for i, t in enumerate(APS):
    for x in t:
        CONTAINS[x].append(i)
SHARE = {1: 0, 2: 0}
for i, t in enumerate(APS):
    near = {j for x in t for j in CONTAINS[x] if j != i}
    for j in near:
        SHARE[len(set(t) & set(APS[j]))] += 1
C1, C2 = SHARE[1], SHARE[2]
assert N3 == N * (N - 2) // 4 == 2450 and (C1, C2) == (537632, 8034)
assert max(len(v) for v in CONTAINS.values()) == 98 <= N - 1
assert C1 <= 3 * (N - 2) * N3 and C2 <= 6 * N3


def mu_delta(p):
    return N3 * p ** 3, C1 * p ** 5 + C2 * p ** 4


def upper(p):
    mu, delta = mu_delta(p)
    best = min(1.0, math.exp(-mu + delta / 2))
    if delta >= mu > 0:
        best = min(best, math.exp(-mu * mu / (2 * delta)))
    return best


def harris(p):
    return math.exp(N3 * math.log1p(-p ** 3))


def lower(p):
    return max(harris(p), (1 - p) ** N)


def free(p, rng):
    s = [x for x in range(1, N + 1) if rng.random() < p]
    have = set(s)
    return not any(2 * b - a in have for a, b in combinations(s, 2))


RNG = random.Random(SEED)
PS = [0.02 * i for i in range(1, 13)]
EST = [sum(free(p, RNG) for _ in range(TRIALS)) / TRIALS for p in PS]
for p, q in zip(PS, EST):
    se = math.sqrt(q * (1 - q) / TRIALS)
    assert lower(p) - 3 * se <= q <= upper(p) + 3 * se, (p, q)
lo, hi = 0.01, 0.2
for _ in range(60):
    mid = (lo + hi) / 2
    m, d = mu_delta(mid)
    lo, hi = (mid, hi) if d < m else (lo, mid)
PSTAR = lo
assert f"{PSTAR:.4f}" == "0.0604" and 1 / (3 * math.sqrt(N)) < PSTAR
for p in (0.02, 0.03):
    assert math.exp(-p ** 3 * N * N / 2) <= harris(p) <= upper(p) <= math.exp(-p ** 3 * N * N / 16)
for p in PS[1:]:
    assert (1 - p) ** N <= upper(p) <= math.exp(-N * p / 144)
assert (f"{EST[1]:.3f}", f"{EST[5]:.3f}", f"{EST[-1]:.5f}") == ("0.874", "0.133", "0.00015")
assert (f"{upper(0.04):.4f}", f"{harris(0.04):.4f}", f"{upper(0.12):.4f}", f"{upper(0.24):.4f}") == (
    "0.8878", "0.8549", "0.5512", "0.2833")

ALT = ("A falling row of twelve dots, the estimated probability of no 3-term progression in a random subset of [100], "
       f"against p from 0.02 to 0.24: {EST[1]:.3f} at p = 0.04, {EST[5]:.3f} at p = 0.12 and {EST[-1]:.5f} at "
       "p = 0.24. The upper curve, Janson's bound and then its extended form, falls slowly to 0.2833. The lower curve "
       "falls to almost 0 by p = 0.14. A dashed line at p = 0.0604 marks Delta = mu.")


@figure("d4-jsn-progressions", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def progressions(c):
    # The coordinates are (100 p, 20 q), so that the arrows of the axes have their usual length.
    c.axes(0, 25.5, 0, 21, xlabel="p", ylabel="", xticks=[5, 10, 15, 20, 25],
           xticklabels=["0.05", "0.1", "0.15", "0.2", "0.25"], yticks=[10, 20], yticklabels=["0.5", "1"])
    c.segment((100 * PSTAR, 0), (100 * PSTAR, 21), color="light", width=style.CTRL, dash="dashed")
    xs = [0.0025 * i for i in range(1, 101)]
    c.curve([(100 * x, 20 * upper(x)) for x in xs], color="series1")
    c.curve([(100 * x, 20 * lower(x)) for x in xs], color="muted")
    for p, q in zip(PS, EST):
        c.point((100 * p, 20 * q), r=1.8, color="ink")
    c.text((20, 20 * upper(0.2) + 0.6), "Janson", pos="above", size="footnotesize")
    c.text((5.7, 6), "Harris", pos="left", size="footnotesize")
