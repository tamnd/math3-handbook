"""D4, Chapter 4, fig:gnp-connectivity. The probability that G(n, p) is connected at p = (ln n + c)/n, for n = 100,
1000 and 10 000, against the limit exp(-e^(-c)).

The method: the program runs the random graph process 400 times for n = 100 and n = 1000, and 200 times for n = 10000,
from one generator with the seed 2026. It adds pairs of vertices in a uniform random order and records the number M of
edges at which the graph becomes connected. The graph G(n, p) is the graph of the process after X steps, where X is
binomial with N = C(n, 2) trials, so it is connected exactly when X >= M. The curve at p is the mean over the runs of
P(X >= M), computed by the normal approximation of the binomial law with a continuity correction. The program checks
that the curves grow with c and lie within 0.08 of the limit at c = -1, 0, 1, 2, and the values at c = 0 in the ALT
text.
"""

import math
import random

from mhb.figlib import FULL, figure, style

NS, RUNS = (100, 1000, 10000), (400, 400, 200)
CS = [-2 + 0.05 * i for i in range(121)]


def hitting(n, rng):
    """The number of edges at which the random graph process on n vertices becomes connected."""
    parent = list(range(n))
    seen = set()
    comps = n

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    while comps > 1:
        u, v = rng.randrange(n), rng.randrange(n)
        if u == v:
            continue
        e = (min(u, v), max(u, v))
        if e in seen:
            continue
        seen.add(e)
        a, b = find(u), find(v)
        if a != b:
            parent[a] = b
            comps -= 1
    return len(seen)


def tail(big, p, m):
    """P(X >= m) for X binomial with big trials and success probability p, by the normal approximation."""
    mu, sd = big * p, math.sqrt(big * p * (1 - p))
    return 0.5 * math.erfc((m - 0.5 - mu) / (sd * math.sqrt(2)))


RNG = random.Random(2026)
CURVES = {}
for n, runs in zip(NS, RUNS):
    ms = [hitting(n, RNG) for _ in range(runs)]
    big = n * (n - 1) // 2
    CURVES[n] = [(c, sum(tail(big, (math.log(n) + c) / n, m) for m in ms) / runs) for c in CS]
LIMIT = [(c, math.exp(-math.exp(-c))) for c in CS]
for n in NS:
    ys = dict(CURVES[n])
    assert all(a[1] <= b[1] for a, b in zip(CURVES[n], CURVES[n][1:]))
    for c in (-1, 0, 1, 2):
        x = min(ys, key=lambda t: abs(t - c))
        assert abs(ys[x] - math.exp(-math.exp(-c))) < 0.08
AT0 = [round(dict(CURVES[n])[min(dict(CURVES[n]), key=abs)], 2) for n in NS]
assert AT0 == [0.39, 0.40, 0.35], AT0

ALT = ("A plot of four rising S-shaped curves against c from -2 to 4: the probability that G(n, p) is connected for "
       "n = 100, 1000 and 10 000, estimated from 400, 400 and 200 runs, and the limit exp(-e^(-c)), dashed. At c = 0 "
       "the estimates are 0.39, 0.40 and 0.35, and the limit is 0.37. The four curves lie close together.")


@figure("d4-gnp-connectivity", size=(FULL, 2.3), aspect="auto", alt=ALT)
def connectivity(cv):
    cv.axes(-2, 4, 0, 1, xlabel="c", ylabel="", xticks=[-2, -1, 1, 2, 3, 4], yticks=[0.5, 1], origin=(0, 0))
    for n, col in zip(NS, ("series1", "series2", "series3")):
        cv.curve(CURVES[n], color=col)
    cv.curve(LIMIT, color="ink", dash="dashed", width=style.VECTOR)
    for n, col, y in zip(NS, ("series1", "series2", "series3"), (0.9, 0.78, 0.66)):
        cv.label((-1.8, y), rf"n = {n}" if n < 10000 else r"n = 10\,000", pos="right", size="scriptsize", color=col)
    cv.label((-1.8, 0.54), r"e^{-e^{-c}}", pos="right", size="scriptsize", color="ink")
