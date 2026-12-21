"""D4, Chapter 7, fig:expo-independence. The law of the independence number of G(100, 1/2) and the window of
prop:expo-independence.

The method: the program draws 400 graphs G(100, 1/2) from Python's random.Random(9) and finds the independence
number of each as the clique number of the complement, by branch and bound with a greedy coloring as the bound, as in
alg:smm-clique-number. The proposition gives P(|alpha - E alpha| >= lambda sqrt(99)) <= 2 exp(-2 lambda^2); for the
level 0.1 this is lambda = sqrt(ln(20)/2) = 1.2239 and a window of half width 12.18 around the mean. The program
checks these numbers, that the 400 values are 8, 9, 10 and 11 with the counts 2, 306, 89 and 3, that the sample
mean is 9.2325, and that all values lie in the window around the sample mean.
"""

import math
import random
from collections import Counter

from mhb.figlib import FULL, figure

N, SAMPLES = 100, 400
rng = random.Random(9)


def complement_of_gnp():
    adj = [0] * N
    for v in range(1, N):
        for u in range(v):
            if rng.random() >= 0.5:  # uv is a non-edge of the graph, so an edge of the complement
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return adj


def clique_number(adj):
    best = 0

    def color_sort(p):
        order, colors, c = [], [], 0
        while p:
            c += 1
            free = p
            while free:
                v = (free & -free).bit_length() - 1
                order.append(v)
                colors.append(c)
                p &= ~(1 << v)
                free &= ~(1 << v) & ~adj[v]
        return order, colors

    def grow(size, p):
        nonlocal best
        order, colors = color_sort(p)
        for i in range(len(order) - 1, -1, -1):
            if size + colors[i] <= best:
                return
            v = order[i]
            q = p & adj[v]
            if q:
                grow(size + 1, q)
            else:
                best = max(best, size + 1)
            p &= ~(1 << v)

    grow(0, (1 << N) - 1)
    return best


LAW = Counter(clique_number(complement_of_gnp()) for _ in range(SAMPLES))
MEAN = sum(k * c for k, c in LAW.items()) / SAMPLES
LAMBDA = math.sqrt(math.log(20) / 2)
HALF_WIDTH = LAMBDA * math.sqrt(N - 1)
assert round(LAMBDA, 4) == 1.2239 and round(HALF_WIDTH, 2) == 12.18
assert all(abs(k - MEAN) < HALF_WIDTH for k in LAW)
assert LAW == {8: 2, 9: 306, 10: 89, 11: 3} and MEAN == 9.2325

ALT = ("A bar chart of the independence number of 400 random graphs G(100, 1/2): " +
       ", ".join("%d graphs have %d" % (LAW[k], k) for k in sorted(LAW)) +
       ". The sample mean is %.4f. A bracket marks the window from %.2f to %.2f around it, outside which "
       "the bound of the proposition allows probability at most 0.1." % (MEAN, MEAN - HALF_WIDTH, MEAN + HALF_WIDTH))


@figure("d4-expo-independence", size=(FULL, 2.2), aspect="auto", alt=ALT)
def independence(c):
    c.axes(-4, 23, 0, 1, xlabel=r"\alpha", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[0.5, 1], origin=(-4, 0),
           zero="")
    for k in sorted(LAW):
        h = LAW[k] / SAMPLES
        c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, h), (k - 0.35, h)], color="series1", edge="series1",
                 width=0.5)
        c.label((k, h), "%.2f" % h, pos="above", size="footnotesize")
    c.brace((MEAN - HALF_WIDTH, 0.95), (MEAN + HALF_WIDTH, 0.95), label=r"\mathbb{E}\,\alpha \pm 12.18",
            size="footnotesize")
