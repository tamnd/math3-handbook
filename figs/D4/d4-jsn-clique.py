"""D4, Chapter 9, fig:jsn-clique. The law of the clique number of G(n, 1/2) for n = 50, 100 and 200.

The method: the program draws 1000 graphs of G(50, 1/2), 400 of G(100, 1/2) and 100 of G(200, 1/2), from one
generator with the seed 11, each pair an edge by a fair random bit. It finds the clique number of each graph by the
branch and bound search of alg:smm-clique-number, with sets of vertices as the bits of integers. The bars are the
fractions of graphs with each clique number, and the bar at k_0 has its own color. The program computes k_0, the
largest k with f(k) = C(n, k) 2^(-C(k, 2)) >= 1, and checks the numbers of the caption.
"""

import math
import random

from mhb.figlib import FULL, figure

SEED = 11
SIZES = ((50, 1000), (100, 400), (200, 100))


def gnp_half(n, rng):
    adj = [0] * n
    for v in range(1, n):
        bits = rng.getrandbits(v)
        adj[v] = bits
        while bits:
            w = (bits & -bits).bit_length() - 1
            adj[w] |= 1 << v
            bits &= bits - 1
    return adj


def clique_number(adj, n):
    best = 0

    def grow(size, p):
        nonlocal best
        order, colors = [], []
        left, color = p, 0
        while left:
            color += 1
            q = left
            while q:
                v = (q & -q).bit_length() - 1
                q &= ~adj[v] & ~(1 << v)
                left &= ~(1 << v)
                order.append(v)
                colors.append(color)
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

    grow(0, (1 << n) - 1)
    return best


def f(n, k):
    return math.comb(n, k) / 2 ** math.comb(k, 2)


def k0(n):
    return max(k for k in range(1, n + 1) if f(n, k) >= 1)


assert clique_number([0b110, 0b101, 0b011], 3) == 3 and clique_number([0, 0], 2) == 1
RNG = random.Random(SEED)
LAW = {}
for n, t in SIZES:
    w = [clique_number(gnp_half(n, RNG), n) for _ in range(t)]
    LAW[n] = {k: w.count(k) for k in sorted(set(w))}
assert [k0(n) for n, _ in SIZES] == [8, 9, 11]
assert LAW == {50: {6: 2, 7: 526, 8: 443, 9: 29}, 100: {8: 4, 9: 310, 10: 86}, 200: {10: 2, 11: 94, 12: 4}}

ALT = ("Three bar charts of the clique number of sampled graphs G(n, 1/2). (a) For n = 50, 1000 graphs: 2, 526, 443 "
       "and 29 have clique number 6, 7, 8 and 9, and k_0 = 8. (b) For n = 100, 400 graphs: 4, 310 and 86 have clique "
       "number 8, 9 and 10, and k_0 = 9. (c) For n = 200, 100 graphs: 2, 94 and 4 have clique number 10, 11 and 12, "
       "and k_0 = 11.")


def panel(c, n, t):
    law = LAW[n]
    lo = k0(n) - 3
    c.axes(lo - 0.6, lo + 4.6, 0, 1, xlabel=r"\omega", ylabel="", xticks=list(range(lo, lo + 5)), yticks=[0.5, 1],
           origin=(lo - 0.6, 0))
    for k, m in law.items():
        h = m / t
        color = "series1" if k == k0(n) else "series2"
        c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, h), (k - 0.35, h)], color=color, edge=color)
    c.caption = rf"$n = {n}$, $k_0 = {k0(n)}$"


@figure("d4-jsn-clique", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def clique(a, b, c):
    for cv, (n, t) in zip((a, b, c), SIZES):
        panel(cv, n, t)
