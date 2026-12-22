"""D4, Chapter 9, fig:jsn-chromatic. Bounds on the chromatic number of samples of G(n, 1/2) against n/(2 log_2 n).

The method: for n = 25, 50, ..., 200 the program draws G(n, 1/2) from a new generator with the seed 3, each pair an
edge by a fair random bit. Vertex v gets its edges to the vertices below it from one call of getrandbits, so each
graph is the subgraph of the sample of fig:jsn-coloring on its first n vertices. The program colors each graph by
alg:jsn-greedy-coloring, which gives an upper bound on chi, and finds alpha by the same search, which gives the lower
bound ceil(n/alpha). The curves are n/(2 log_2 n) and n/log_2 n. The program checks that each coloring is proper and
the numbers of the caption.
"""

import math
import random

from mhb.figlib import WIDE, figure, style

NS, SEED = list(range(25, 201, 25)), 3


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


def color_count(g, n):
    full = (1 << n) - 1
    comp = [full & ~g[v] & ~(1 << v) for v in range(n)]
    left, classes = full, []
    while left:
        s = max_clique(comp, left)
        classes.append(s)
        for v in s:
            left &= ~(1 << v)
    color = {v: j for j, s in enumerate(classes) for v in s}
    assert len(color) == n and all(color[u] != color[v] for u in range(n) for v in range(n) if g[u] >> v & 1)
    return len(classes), len(classes[0])


ROWS = []
for n in NS:
    k, alpha = color_count(gnp_half(n, random.Random(SEED)), n)
    ROWS.append((n, k, alpha, math.ceil(n / alpha), n / (2 * math.log2(n)), n / math.log2(n)))
assert [r[1] for r in ROWS] == [8, 11, 15, 18, 20, 23, 25, 28]
assert [r[3] for r in ROWS] == [4, 8, 10, 10, 13, 15, 16, 19] and ROWS[-1][2] == 11
assert f"{ROWS[-1][4]:.2f}" == "13.08" and f"{ROWS[-1][5]:.2f}" == "26.16"
assert all(r[3] <= r[1] and r[4] < r[3] for r in ROWS)

ALT = ("Two rows of dots against n from 25 to 200, with two curves. The upper dots are the numbers of colors that the "
       "greedy program uses, from 8 at n = 25 to 28 at n = 200. The lower dots are the lower bounds n over alpha, "
       "rounded up, from 4 to 19. The lower curve, n over 2 log_2 n, ends at 13.08, below all the dots, and the upper "
       "curve, n over log_2 n, ends at 26.16.")


@figure("d4-jsn-chromatic", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def chromatic(c):
    c.axes(0, 210, 0, 30, xlabel="n", ylabel="", xticks=[50, 100, 150, 200], yticks=[10, 20, 30], over=3)
    xs = [8 + 2 * i for i in range(97)]
    c.curve([(x, x / (2 * math.log2(x))) for x in xs], color="series1")
    c.curve([(x, x / math.log2(x)) for x in xs], color="muted", dash="dashed")
    for n, k, alpha, low, half, whole in ROWS:
        c.point((n, k), r=1.8, color="series2")
        c.point((n, low), r=1.8, color="series2", hollow=True)
    c.text((205, 13.08), r"$n/(2\log_2 n)$", pos="right", size="footnotesize")
    c.text((205, 26.16), r"$n/\log_2 n$", pos="right", size="footnotesize")
