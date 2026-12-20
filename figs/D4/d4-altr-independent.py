"""D4, Chapter 2, fig:altr-independent. The deletion proof of the bound n/(2d) for the independence number.

The graph is the prism over an 8-cycle: 16 vertices and 24 edges, so its average degree is d = 3. The method: the
program puts each vertex into S with probability p = 1/3, from a seeded generator, and takes the first seed from 1 on
for which S has 7 vertices and exactly 3 edges inside it, with no common ends. It removes the larger end of each such
edge and checks that the 4 vertices left form an independent set.
"""

import math
import random

from mhb.figlib import FULL, figure, style

M = 8
N = 2 * M
EDGES = sorted({tuple(sorted(e)) for i in range(M)
                for e in ((i, (i + 1) % M), (M + i, M + (i + 1) % M), (i, M + i))})
assert len(EDGES) == 24 and 2 * len(EDGES) / N == 3
P = 1 / 3

for SEED in range(1, 10000):
    rng = random.Random(SEED)
    S = {v for v in range(N) if rng.random() < P}
    INSIDE = [e for e in EDGES if e[0] in S and e[1] in S]
    if len(S) == 7 and len(INSIDE) == 3 and len({v for e in INSIDE for v in e}) == 6:
        break
GONE = {max(e) for e in INSIDE}
LEFT = S - GONE
assert len(LEFT) == 4 and not any(u in LEFT and v in LEFT for u, v in EDGES)
assert len(LEFT) >= N / (2 * 3) - 1e-9


def place(v):
    r, i = (1.0, v) if v < M else (0.5, v - M)
    t = math.pi / 2 - 2 * math.pi * i / M
    return (r * math.cos(t), r * math.sin(t))


POS = {v: place(v) for v in range(N)}

ALT = ("Two drawings of a graph with an outer ring of eight dots, an inner ring of eight dots and a spoke from each "
       "outer dot to the inner dot below it. (a) Seven dots are colored, and the three edges that join two colored "
       "dots are thick. (b) One end of each thick edge is hollow, and the four colored dots that remain have no edge "
       "between them.")


@figure("d4-altr-independent", size=(FULL, 2.3), panels=2, alt=ALT)
def independent(a, b):
    for u, v in EDGES:
        thick = (u, v) in INSIDE
        a.segment(POS[u], POS[v], color="accent" if thick else "ink",
                  width=style.CURVE * 1.6 if thick else style.CTRL)
    for v in range(N):
        a.point(POS[v], color="accent" if v in S else "ink", r=2.6 if v in S else 1.8)
    a.caption = r"a random set $S$"
    for u, v in EDGES:
        b.segment(POS[u], POS[v], color="light", width=style.CTRL)
    for v in range(N):
        if v in LEFT:
            b.point(POS[v], color="accent", r=2.6)
        elif v in GONE:
            b.point(POS[v], color="accent", hollow=True, r=2.6)
        else:
            b.point(POS[v], color="muted", r=1.8)
    b.caption = r"an independent set"
