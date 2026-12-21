"""D4, Chapter 4, fig:gnp-isolated. The number of isolated vertices of G(1000, p) at p = (ln n + c)/n against the
Poisson law with mean e^(-c).

The method: for c = -1 and c = 1 the program draws 1000 graphs of G(1000, p), from a generator with the seed 2026, by
the geometric skips of alg:gnp-sample, and counts the vertices of degree 0. The bars are the fractions of graphs with
k isolated vertices, and the dots are the Poisson probabilities e^(-mu) mu^k / k! with mu = e^(-c). The program checks
that the mean count is within 0.15 of n (1 - p)^(n - 1), and that the total variation distance between the sample
and the Poisson law is less than 0.05.
"""

import math
import random

from mhb.figlib import FULL, figure, style

N, TRIALS, CS, KMAX = 1000, 1000, (-1, 1), 8


def isolated(p, rng):
    deg = [0] * N
    lq = math.log(1 - p)
    v, w = 1, -1
    while v < N:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < N:
            w -= v
            v += 1
        if v < N:
            deg[v] += 1
            deg[w] += 1
    return deg.count(0)


RNG = random.Random(2026)
DATA = {}
for c in CS:
    p = (math.log(N) + c) / N
    counts = [isolated(p, RNG) for _ in range(TRIALS)]
    mu = math.exp(-c)
    freq = [counts.count(k) / TRIALS for k in range(KMAX + 1)]
    pois = [math.exp(-mu) * mu ** k / math.factorial(k) for k in range(KMAX + 1)]
    mean = sum(counts) / TRIALS
    tv = 0.5 * (sum(abs(f - q) for f, q in zip(freq, pois)) + (1 - sum(freq)) + (1 - sum(pois)))
    exact = N * (1 - p) ** (N - 1)
    assert abs(mean - exact) < 0.15 and tv < 0.05, (c, mean, exact, tv)
    DATA[c] = (freq, pois, mean)

assert f"{DATA[-1][2]:.2f}" == "2.70" and f"{DATA[1][2]:.2f}" == "0.36"
assert max(range(KMAX + 1), key=lambda k: DATA[-1][0][k]) == 2 and DATA[1][0][0] > 0.65

ALT = ("Two bar charts of the number k of isolated vertices, from 0 to 8, in 1000 samples of G(1000, p). Dots on the "
       "bars give the Poisson probabilities. (a) For c = -1 the highest bar is at k = 2, and the mean is 2.70. "
       "(b) For c = 1 more than 65 percent of the graphs have no isolated vertex, and the mean is 0.36. "
       "In both panels the dots sit close to the tops of the bars.")


def panel(cv, c):
    freq, pois, mean = DATA[c]
    top = 0.8 if c > 0 else 0.3
    cv.axes(-0.6, KMAX + 0.6, 0, top, xlabel="k", ylabel="", xticks=list(range(0, KMAX + 1, 2)),
            yticks=[0.1, 0.2, 0.3] if c < 0 else [0.2, 0.4, 0.6, 0.8], origin=(-0.6, 0))
    for k, f in enumerate(freq):
        if f > 0:
            cv.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, f), (k - 0.35, f)], color="series1", edge="series1")
    for k, q in enumerate(pois):
        cv.point((k, q), r=1.8, color="ink")
    cv.caption = rf"$c = {c}$, mean ${mean:.2f}$"


@figure("d4-gnp-isolated", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def isolated_fig(a, b):
    panel(a, -1)
    panel(b, 1)
