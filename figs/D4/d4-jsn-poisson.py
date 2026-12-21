"""D4, Chapter 9, fig:jsn-poisson. The law of the number of triangles in G(200, 3/200) against the Poisson law.

The method: the program draws 1000 graphs of G(200, p) with p = 3/200, from a generator with the seed 7, by
geometric skips over the pairs, and counts the triangles of each graph: each edge uv adds the number of common
neighbors w > max(u, v). The bars are the fractions of graphs with k triangles, and the dots are the Poisson
probabilities with the mean mu = C(200, 3) p^3 = 4.4327; the limit of mu is c^3/6 = 4.5. The program checks the
sample mean, the total variation distance and the numbers of the caption.
"""

import math
import random

from mhb.figlib import WIDE, figure

N, C, TRIALS, SEED, KMAX = 200, 3, 1000, 7, 14
P = C / N
MU = math.comb(N, 3) * P ** 3


def triangles(rng):
    adj = [0] * N
    edges = []
    lq = math.log1p(-P)
    v, w = 1, -1
    while v < N:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < N:
            w -= v
            v += 1
        if v < N:
            adj[v] |= 1 << w
            adj[w] |= 1 << v
            edges.append((w, v))
    return sum(bin(adj[u] & adj[v] & ~((1 << (v + 1)) - 1)).count("1") for u, v in edges)


RNG = random.Random(SEED)
COUNTS = [triangles(RNG) for _ in range(TRIALS)]
FREQ = [COUNTS.count(k) / TRIALS for k in range(KMAX + 1)]
POIS = [math.exp(-MU) * MU ** k / math.factorial(k) for k in range(KMAX + 1)]
MEAN = sum(COUNTS) / TRIALS
TV = 0.5 * (sum(abs(f - q) for f, q in zip(FREQ, POIS)) + (1 - sum(FREQ)) + (1 - sum(POIS)))
assert f"{MU:.4f}" == "4.4327" and abs(C ** 3 / 6 - 4.5) < 1e-12
assert f"{MEAN:.3f}" == "4.515" and f"{TV:.3f}" == "0.040" and max(COUNTS) <= KMAX
assert f"{FREQ[0]:.3f}" == "0.012" and f"{POIS[0]:.4f}" == "0.0119"
assert max(range(KMAX + 1), key=lambda k: FREQ[k]) == 4 == max(range(KMAX + 1), key=lambda k: POIS[k])

ALT = ("A bar chart of the number k of triangles, from 0 to 14, in 1000 samples of G(200, 3/200), with dots for the "
       f"Poisson probabilities with mean 4.4327. The bars and the dots both peak at k = 4, the sample mean is "
       f"{MEAN:.3f}, and the dots sit close to the tops of the bars.")


@figure("d4-jsn-poisson", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def poisson(c):
    # The y coordinate is 20 times the frequency, so that the arrows of the axes have their usual length.
    c.axes(-0.6, KMAX + 0.6, 0, 4.4, xlabel="k", ylabel="", xticks=list(range(0, KMAX + 1, 2)),
           yticks=[2, 4], yticklabels=["0.1", "0.2"], origin=(-0.6, 0))
    for k, f in enumerate(FREQ):
        if f > 0:
            c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, 20 * f), (k - 0.35, 20 * f)], color="series1", edge="series1")
    for k, q in enumerate(POIS):
        c.point((k, 20 * q), r=1.8, color="ink")
