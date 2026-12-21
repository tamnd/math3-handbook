"""D4, Chapter 5, fig:lll-resample-count. The mean number of resamplings against the bound of Moser and Tardos.

The method: for m = 100, 200, 400, 800 and 1600 the program draws one random 8-uniform hypergraph with m edges on
n = 2m vertices in which each vertex lies in at most 6 edges, with the generator random.Random(m): each edge is a
uniform set of 8 vertices among those that lie in fewer than 6 edges so far. An edge meets at most 8 * 5 = 40
others, so with d the largest number of edges that one edge meets, d <= 40 and e * 2^(-7) * (d + 1) <= 1. The program
runs alg:lll-hypergraph-coloring on the hypergraph with the generators random.Random(1), ..., random.Random(100),
and counts the resamplings. The dots are the means. The solid line is the bound m/d of thm:lll-moser-tardos with
x = 1/(d + 1), and the dashed line is m * 2^(-7), the mean number of monochromatic edges at the start. The program
checks that d <= 40, that each run ends with a proper coloring, that each mean is below m/d, and the values of d
(34, 36, 38, 39, 40) and of the means (0.90, 1.55, 3.21, 6.48, 13.35).
"""

import math
import random

from mhb.figlib import FULL, figure, style

K, MAXDEG = 8, 6
MS = (100, 200, 400, 800, 1600)


def hypergraph(n, m, rng):
    deg = [0] * n
    edges = []
    for _ in range(m):
        free = [v for v in range(n) if deg[v] < MAXDEG]
        assert len(free) >= K
        e = rng.sample(free, K)
        for v in e:
            deg[v] += 1
        edges.append(e)
    return edges


def dep_degree(n, edges):
    at = [[] for _ in range(n)]
    for i, e in enumerate(edges):
        for v in e:
            at[v].append(i)
    return max(len({j for v in e for j in at[v]} - {i}) for i, e in enumerate(edges))


def mono(e, x):
    c = x[e[0]]
    return all(x[v] == c for v in e)


def color(n, edges, rng):
    x = [rng.randrange(2) for _ in range(n)]
    steps = 0
    while True:
        bad = next((e for e in edges if mono(e, x)), None)
        if bad is None:
            return x, steps
        for v in bad:
            x[v] = rng.randrange(2)
        steps += 1


DATA = []
for m in MS:
    n = 2 * m
    edges = hypergraph(n, m, random.Random(m))
    d = dep_degree(n, edges)
    assert d <= K * (MAXDEG - 1) and math.e * 2 ** (1 - K) * (d + 1) <= 1
    total = 0
    for seed in range(1, 101):
        x, steps = color(n, edges, random.Random(seed))
        assert not any(mono(e, x) for e in edges)
        total += steps
    mean = total / 100
    assert mean < m / d
    DATA.append((m, d, mean))
assert [d for _, d, _ in DATA] == [34, 36, 38, 39, 40]
assert [round(x, 2) for _, _, x in DATA] == [0.90, 1.55, 3.21, 6.48, 13.35]

ALT = ("A plot against m from 0 to 1600 of the mean number of resamplings over 100 runs, for m = 100, 200, 400, "
       "800 and 1600. The dots lie close to a dashed line m/128 and far below a solid line m/d, which ends near 40 "
       "at m = 1600.")


@figure("d4-lll-resample-count", size=(FULL, 2.3), aspect="auto", alt=ALT)
def resample_count(c):
    top = max(m / d for m, d, _ in DATA)
    c.axes(0, 1650, 0, 45, xlabel="m", ylabel="", xticks=[400, 800, 1200, 1600], yticks=[10, 20, 30, 40])
    c.curve([(0, 0)] + [(m, m / d) for m, d, _ in DATA], color="ink", width=style.VECTOR)
    c.segment((0, 0), (1600, 1600 / 128), color="muted", width=style.VECTOR, dash="dashed")
    for m, d, mean in DATA:
        c.point((m, mean), color="accent", r=2.0)
    c.label((1600, top), r"m/d", pos="right", size="footnotesize")
    c.label((1600, 12.5), r"m/128", pos="right", size="footnotesize")
