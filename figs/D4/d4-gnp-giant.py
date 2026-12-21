"""D4, Chapter 4, fig:gnp-giant. The fraction of the vertices in the largest component of G(n, c/n) against c.

The method: for n = 1000 and n = 10000 and each c from 0.05 to 3 in steps of 0.05, the program draws one graph of
G(n, c/n) by the geometric skips of alg:gnp-sample, from one generator with the seed 2026, and finds the largest
component with a union-find structure. The ink curve is beta(c), the root of 1 - beta = exp(-c beta) found by the
iteration of alg:gnp-giant-fraction. The program checks that for n = 10000 the fraction is below 0.05 for c <= 0.7 and
within 0.03 of beta(c) for c >= 1.5, and that beta(2) = 0.7968 to four places.
"""

import math
import random

from mhb.figlib import FULL, figure, style

NS = (1000, 10000)
CS = [0.05 * i for i in range(1, 61)]


def beta(c):
    if c <= 1:
        return 0.0
    b = 1.0
    while True:
        nxt = 1 - math.exp(-c * b)
        if b - nxt < 1e-13:
            return nxt
        b = nxt


def largest(n, p, rng):
    parent, size = list(range(n)), [1] * n

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    lq = math.log(1 - p)
    v, w = 1, -1
    while v < n:
        w += 1 + int(math.log(1 - rng.random()) / lq)
        while w >= v and v < n:
            w -= v
            v += 1
        if v < n:
            a, b = find(v), find(w)
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]
    return max(size[find(u)] for u in range(n))


RNG = random.Random(2026)
FRAC = {n: [(c, largest(n, c / n, RNG) / n) for c in CS] for n in NS}
BETA = [(c, beta(c)) for c in [0.01 * i for i in range(301)]]
assert f"{beta(2):.4f}" == "0.7968"
for c, f in FRAC[10000]:
    if c <= 0.7 + 1e-9:
        assert f < 0.05, (c, f)
    if c >= 1.5 - 1e-9:
        assert abs(f - beta(c)) < 0.03, (c, f)

ALT = ("A plot of the fraction of the vertices in the largest component against c from 0 to 3. Two series of dots, "
       "for n = 1000 and n = 10 000, stay near 0 up to c = 1, then rise. A solid curve beta(c) is 0 up to c = 1 and "
       "rises steeply after it, to about 0.80 at c = 2 and 0.94 at c = 3. The dots follow the curve, the dots for "
       "n = 10 000 more closely.")


@figure("d4-gnp-giant", size=(FULL, 2.3), aspect="auto", alt=ALT)
def giant(cv):
    cv.axes(0, 3, 0, 1, xlabel="c", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1])
    cv.curve(BETA, color="ink", width=style.CURVE)
    for n, col in zip(NS, ("series1", "series2")):
        for pt in FRAC[n]:
            cv.point(pt, r=1.3, color=col)
    cv.label((0.35, 0.62), r"n = 1000", pos="right", size="scriptsize", color="series1")
    cv.label((0.35, 0.5), r"n = 10\,000", pos="right", size="scriptsize", color="series2")
    cv.label((2.2, beta(2.2)), r"\beta(c)", pos="below right", size="scriptsize")
