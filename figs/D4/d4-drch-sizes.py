"""D4, Chapter 6, fig:drch-sizes. The size of the rich set found by dependent random choice, against the bound.

The graphs are random bipartite graphs with parts X and Y of n = 200 vertices each, where each of the 40000 pairs
(x, y) is an edge with probability p, for p = 0.30, 0.35, ..., 0.80. The rule is r = 2, m = 10: every pair of U must
have at least 10 common neighbors in Y. For each p the program takes the t in 1..8 that maximizes the bound
n (e/n^2)^t - C(n, 2) (m/n)^t with e = p n^2; this is t = 3 for every p. The method: for each p and each seed 1..20
it builds the graph with random.Random(seed), picks t vertices of Y with repetition, takes their common neighborhood
A in X, and deletes the second vertex of each bad pair inside A in lexicographic order, as Choose in
examples/D4/dependent does. It checks that the best t is 3 for every p, and that for every p the mean of |U| over the
20 seeds is at least the mean of the bound computed with the true edge count of each graph.
"""

import random
from math import comb

from mhb.figlib import FULL, figure

N, R, M, RUNS, TMAX = 200, 2, 10, 20, 8
PS = [0.30 + 0.05 * k for k in range(11)]


def bound(e, t):
    return N * (e / N ** 2) ** t - comb(N, R) * (M / N) ** t


def run(p, t, seed):
    rng = random.Random(seed)
    ny, nx, e = [0] * N, [0] * N, 0
    for x in range(N):
        for y in range(N):
            if rng.random() < p:
                ny[y] |= 1 << x
                nx[x] |= 1 << y
                e += 1
    a = (1 << N) - 1
    for _ in range(t):
        a &= ny[rng.randrange(N)]
    alist = [x for x in range(N) if a >> x & 1]
    present = set(alist)
    for i, u in enumerate(alist):
        for v in alist[i + 1:]:
            if u in present and v in present and bin(nx[u] & nx[v]).count("1") < M:
                present.discard(v)
    return len(present), e


BEST = [max(range(1, TMAX + 1), key=lambda t: bound(p * N * N, t)) for p in PS]
assert BEST == [3] * len(PS)
MEAN_U, MEAN_B = [], []
for p in PS:
    res = [run(p, 3, s) for s in range(1, RUNS + 1)]
    MEAN_U.append(sum(u for u, _ in res) / RUNS)
    MEAN_B.append(sum(bound(e, 3) for _, e in res) / RUNS)
assert all(u >= b for u, b in zip(MEAN_U, MEAN_B))
assert 2.5 < MEAN_B[0] < 3.5 and 99 < MEAN_B[-1] < 101

XS = [0.3 + i / 200 for i in range(101)]
ALT = ("A plot against the edge probability p from 0.3 to 0.8, with the vertical axis from 0 to 120. A rising curve "
       "shows the bound of the lemma with t = 3, from about 3 at p = 0.3 to about 100 at p = 0.8. Eleven dots show "
       "the mean size of the set U found by the method over 20 seeded runs, from about 7 to 104; every dot lies on "
       "or above the curve.")


@figure("d4-drch-sizes", size=(FULL, 2.3), aspect="auto", alt=ALT)
def sizes(c):
    c.axes(0.3, 0.82, 0, 120, xlabel="p", ylabel="", xticks=[0.3, 0.4, 0.5, 0.6, 0.7, 0.8],
           xticklabels=["0.3", "0.4", "0.5", "0.6", "0.7", "0.8"], yticks=[0, 20, 40, 60, 80, 100, 120],
           origin=(0.3, 0))
    c.curve([(x, bound(x * N * N, 3)) for x in XS], color="series1")
    for p, u in zip(PS, MEAN_U):
        c.point((p, u), color="series2", r=2.0)
    c.label((0.62, bound(0.62 * N * N, 3)), r"n p^3 - \binom{n}{2} (m/n)^3", pos="below right",
            size="footnotesize", color="series1")
    c.text((0.45, MEAN_U[3]), "mean size of U", pos="above left", size="footnotesize", color="series2")
