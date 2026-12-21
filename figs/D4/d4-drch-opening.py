"""D4, Chapter 6, fig:drch-opening. The common neighborhood of two random vertices in a dense bipartite graph.

The graph has a part X of 12 vertices (top row) and a part Y of 12 vertices (bottom row). Each pair x, y is an edge
with probability 1/2, from a seeded generator (seed 1). The method: the program picks t = 2 vertices of Y uniformly
with repetition, from the first seed s = 1, 2, ... for which the two are distinct and their common neighborhood A in
X has 3 vertices. It checks A against the edges, and computes the mean size of A, which is the sum over x in X of
(d(x)/12)^2, and the bound 12 (e/144)^2 from the mean degree.
"""

import random

from mhb.figlib import FULL, figure, style

N = 12
rng = random.Random(1)
EDGES = [(x, y) for x in range(N) for y in range(N) if rng.random() < 0.5]
E = len(EDGES)
DEG = [sum(1 for x, _ in EDGES if x == v) for v in range(N)]

for SEED in range(1, 1000):
    r2 = random.Random(SEED)
    T = [r2.randrange(N), r2.randrange(N)]
    A = [x for x in range(N) if all((x, y) in EDGES for y in T)]
    if T[0] != T[1] and len(A) == 3:
        break
assert all((x, y) in EDGES for x in A for y in T)
assert not any(all((x, y) in EDGES for y in T) for x in range(N) if x not in A)
MEAN = sum((d / N) ** 2 for d in DEG)
BOUND = N * (E / N ** 2) ** 2
assert MEAN >= BOUND - 1e-12
assert (E, SEED, sorted(T), A) == (74, 1, [2, 9], [2, 4, 11])
assert abs(MEAN - 3.736) < 0.001 and abs(BOUND - 3.169) < 0.001


def top(x):
    return (x, 1.0)


def bottom(y):
    return (y, 0.0)


ALT = ("Two drawings of the same bipartite graph, with 12 dots in a top row, 12 dots in a bottom row and 74 edges "
       "between the rows. (a) Two dots of the bottom row are colored, and all edges are thin. (b) Only the edges from "
       "the two colored bottom dots are drawn. Three top dots are joined to both of them, and they are colored.")


@figure("d4-drch-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    for x, y in EDGES:
        a.segment(top(x), bottom(y), color="light", width=style.CTRL)
    for v in range(N):
        a.point(top(v), color="ink", r=1.8)
        a.point(bottom(v), color="accent" if v in T else "ink", r=2.6 if v in T else 1.8)
    a.caption = r"$G$ and $T$"
    for x, y in EDGES:
        if y in T:
            b.segment(top(x), bottom(y), color="accent" if x in A else "muted",
                      width=style.CURVE if x in A else style.CTRL)
    for v in range(N):
        b.point(top(v), color="accent" if v in A else "muted", r=2.6 if v in A else 1.8)
        b.point(bottom(v), color="accent" if v in T else "muted", r=2.6 if v in T else 1.8)
    b.caption = r"$A = N(T)$"
