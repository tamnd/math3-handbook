"""D12, Chapter 5, fig:dsu-opening. The mean length of a find path during random unions, for three variants.

The program starts with n = 10^6 singletons and does 2n unions of random pairs (x, y). Each union runs Find(x) and
Find(y) and links the two roots. It counts the nodes on each find path, root included, and takes the mean over each
block of n/20 unions, so 40 blocks in all. The three variants are union by rank without compression, compression
with a plain link (the root of y goes below the root of x), and both. The program checks the shape that the text
describes: union by rank ends near 3, both rules stay near 2, and compression only climbs higher and then falls.
It also checks the claim of the text on the plain forest: with neither rule and n = 10^4, the mean of the last block
is about 1,150 nodes.
"""

import random

from mhb.figlib import FULL, figure


def run(n, compress, byrank, seed=1):
    rnd = random.Random(seed)
    parent = list(range(n))
    rank = [0] * n
    out, tot, cnt, block = [], 0, 0, n // 20
    for op in range(1, 2 * n + 1):
        roots = []
        for z in (rnd.randrange(n), rnd.randrange(n)):
            r, s = z, 1
            while parent[r] != r:
                r = parent[r]
                s += 1
            if compress:
                while parent[z] != r:
                    parent[z], z = r, parent[z]
            tot += s
            cnt += 1
            roots.append(r)
        r, q = roots
        if r != q:
            if byrank and rank[r] < rank[q]:
                r, q = q, r
            parent[q] = r
            if byrank and rank[r] == rank[q]:
                rank[r] += 1
        if op % block == 0:
            out.append(tot / cnt)
            tot = cnt = 0
    return out


N = 10 ** 6
RANK = run(N, False, True)
COMP = run(N, True, False)
BOTH = run(N, True, True)
PLAIN = run(10 ** 4, False, False)
assert len(RANK) == len(COMP) == len(BOTH) == 40
assert 2.9 < RANK[-1] < 3.3 and max(BOTH) < 2.3 and 1.95 < BOTH[-1] < 2.1
assert max(COMP) > 5 and COMP[-1] < max(COMP) - 0.5
assert 1100 < PLAIN[-1] < 1200
YMAX = 6.5

ALT = ("A plot of the mean number of nodes on a find path against the number of unions, from 0 to 2 million. "
       "All three curves start near 1. The curve for union by rank rises to about 3 and stays there. The curve "
       "for path compression only rises to about 6 near 1 million unions and then falls to about 5. The curve "
       "for both rules rises to about 2.1 and stays near 2.")


@figure("d12-dsu-opening", size=(FULL, 2.4), alt=ALT, aspect="auto")
def opening(c):
    c.axes(0, 2.0, 0, YMAX, xlabel=r"\text{unions } (10^6)", ylabel="", xticks=[0.5, 1.0, 1.5, 2.0],
           yticks=[1, 2, 3, 4, 5, 6], over=0.08, grid=True)
    xs = [(i + 1) * 0.05 for i in range(40)]
    for ys, col, name in ((COMP, "series1", "compression only"), (RANK, "series2", "union by rank only"),
                          (BOTH, "series3", "both rules")):
        c.path(list(zip(xs, ys)), color=col, width=1.1)
        c.text((2.04, ys[-1]), name, pos="right", color=col, size="footnotesize")
    c.text((0.05, YMAX), "mean nodes on a find path", pos="right", size="footnotesize")
