"""D4, Chapter 3, fig:smm-clique. The law of the clique number of G(200, 1/2).

The method: the program draws 100 graphs G(200, 1/2) from Python's random.Random(6) and finds the clique number of
each by the branch and bound of alg:smm-clique-number, with a greedy coloring as the bound. It plots the fraction of
graphs with each clique number. For n = 200 the largest k with f(k) = C(200, k) 2^(-C(k, 2)) >= 1 is k_0 = 11, with
f(11) = 10.76 and f(12) = 0.083. The program checks these values, that every clique number is 10, 11 or 12, that the
fraction with 12 is at most 0.15, and that the clique number 11 is the most frequent.
"""

import math
import random
from collections import Counter

from mhb.figlib import HALF, figure

N, SAMPLES = 200, 100
rng = random.Random(6)


def f(k):
    return math.comb(N, k) / 2 ** math.comb(k, 2)


assert max(k for k in range(1, 40) if f(k) >= 1) == 11
assert round(f(11), 2) == 10.76 and round(f(12), 3) == 0.083


def gnp():
    adj = [0] * N
    for u in range(N):
        for v in range(u + 1, N):
            if rng.random() < 0.5:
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


LAW = Counter(clique_number(gnp()) for _ in range(SAMPLES))
assert set(LAW) <= {10, 11, 12} and LAW[12] <= 15 and LAW.most_common(1)[0][0] == 11

ALT = ("A bar chart of the clique number of 100 random graphs G(200, 1/2): %d graphs have clique number 10, %d have "
       "11 and %d have 12." % (LAW[10], LAW[11], LAW[12]))


@figure("d4-smm-clique", size=(HALF, 2.2), aspect="auto", alt=ALT)
def clique(c):
    c.axes(9, 13, 0, 1, xlabel=r"\omega", ylabel="", xticks=[10, 11, 12], yticks=[0.5, 1], origin=(9, 0), zero="")
    for k in (10, 11, 12):
        h = LAW[k] / SAMPLES
        if h > 0:
            c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, h), (k - 0.3, h)], color="series1", edge="series1",
                     width=0.5)
            c.label((k, h), "%.2f" % h, pos="above", size="footnotesize")
