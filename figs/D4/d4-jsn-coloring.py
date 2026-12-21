"""D4, Chapter 9, fig:jsn-coloring. The coloring of a sample of G(200, 1/2) by repeated largest independent sets.

The method: the program draws one graph G(200, 1/2) from a generator with the seed 3, each pair an edge by a fair
random bit. As in alg:jsn-greedy-coloring, it finds a largest independent set of the vertices that are left, by the
branch and bound search of alg:smm-clique-number on the complement, gives it a new color and removes it, until no
vertex is left. The bars are the sizes of the color classes in order. The dots are k_0(m) for the number m of
vertices left before each step, the largest k with C(m, k) 2^(-C(k, 2)) >= 1. The program checks that the coloring
is proper, that the first class has the size alpha(G), and the numbers of the caption.
"""

import math
import random

from mhb.figlib import WIDE, figure

N, SEED = 200, 3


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


def max_clique(adj, p):
    best = []

    def grow(chosen, p):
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
            if len(chosen) + colors[i] <= len(best):
                return
            v = order[i]
            q = p & adj[v]
            if q:
                grow(chosen + [v], q)
            elif len(chosen) + 1 > len(best):
                best = chosen + [v]
            p &= ~(1 << v)

    grow([], p)
    return best


def k0(m):
    return max(k for k in range(1, m + 1) if math.comb(m, k) >= 2 ** math.comb(k, 2))


G = gnp_half(N, random.Random(SEED))
FULLSET = (1 << N) - 1
COMP = [FULLSET & ~G[v] & ~(1 << v) for v in range(N)]
left, CLASSES, LEFT = FULLSET, [], []
while left:
    LEFT.append(bin(left).count("1"))
    s = max_clique(COMP, left)
    CLASSES.append(s)
    for v in s:
        left &= ~(1 << v)
COLOR = {v: j for j, s in enumerate(CLASSES) for v in s}
assert len(COLOR) == N and all(COLOR[u] != COLOR[v] for u in range(N) for v in range(N) if G[u] >> v & 1)
SIZES = [len(s) for s in CLASSES]
K0S = [k0(m) for m in LEFT]
assert SIZES == sorted(SIZES, reverse=True)
assert len(SIZES) == 28 and SIZES[:7] == [11, 11, 11, 10, 10, 10, 9] and SIZES.count(9) == 7
assert SIZES[-4:] == [3, 2, 1, 1] and sum(SIZES[:16]) == 150 and LEFT[16] == 50
assert all(abs(a - b) <= 1 for a, b in zip(SIZES, K0S)) and math.ceil(N / SIZES[0]) == 19

ALT = ("A bar chart of the sizes of the 28 color classes of a sample of G(200, 1/2), in the order the program found "
       "them: 11, 11, 11, 10, 10, 10, then seven classes of size 9, and on down to 3, 2, 1, 1. Dots over the bars give "
       "k_0 of the number of vertices left at each step; each dot is within 1 of the top of its bar.")


@figure("d4-jsn-coloring", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def coloring(c):
    c.axes(0, 29, 0, 12, xlabel="j", ylabel="", xticks=[1, 5, 10, 15, 20, 25], yticks=[5, 10])
    for j, h in enumerate(SIZES, start=1):
        c.region([(j - 0.35, 0), (j + 0.35, 0), (j + 0.35, h), (j - 0.35, h)], color="series1", edge="series1")
    for j, k in enumerate(K0S, start=1):
        c.point((j, k), r=1.6, color="ink")
