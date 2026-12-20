"""D4, Chapter 2, fig:altr-dominating. The random method for a dominating set of the 7 x 7 grid.

The grid has minimum degree 2, at its corners, so p = ln 3 / 3. The method: the program puts each vertex into X with
probability p, from a seeded generator, and takes the first seed from 1 on for which X misses two to four vertices
and the set X together with the missed vertices Y has at most the bound 49 (1 + ln 3) / 3 = 34.3 of the theorem. It
checks that X misses exactly the vertices of Y and that X together with Y dominates the grid.
"""

import math
import random

from mhb.figlib import FULL, figure, style

R = 7
V = [(i, j) for i in range(R) for j in range(R)]


def nbrs(v):
    i, j = v
    return [(a, b) for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if 0 <= a < R and 0 <= b < R]


DELTA = min(len(nbrs(v)) for v in V)
assert DELTA == 2
P = math.log(DELTA + 1) / (DELTA + 1)
BOUND = len(V) * (1 + math.log(DELTA + 1)) / (DELTA + 1)
assert abs(BOUND - 34.3) < 0.05


def missed(x):
    return {v for v in V if v not in x and not any(u in x for u in nbrs(v))}


for SEED in range(1, 10000):
    rng = random.Random(SEED)
    X = {v for v in V if rng.random() < P}
    Y = missed(X)
    if 2 <= len(Y) <= 4 and len(X | Y) <= BOUND:
        break
D = X | Y
assert not missed(D) and X.isdisjoint(Y)

ALT = ("Two drawings of a 7 by 7 grid of dots. (a) Some dots are colored, and a few dots that are neither colored nor "
       "next to a colored dot are hollow. (b) The hollow dots are now colored too, and every dot is colored or next "
       "to a colored dot.")


def grid(c):
    for v in V:
        for u in nbrs(v):
            if u > v:
                c.segment(v, u, color="light", width=style.CTRL)


@figure("d4-altr-dominating", size=(FULL, 2.4), panels=2, alt=ALT)
def dominating(a, b):
    grid(a)
    for v in V:
        if v in X:
            a.point(v, color="accent", r=2.8)
        elif v in Y:
            a.point(v, color="accent", hollow=True, r=2.8)
        else:
            a.point(v, color="muted", r=1.6)
    a.caption = rf"$X$, with {len(X)} vertices"
    grid(b)
    for v in V:
        b.point(v, color="accent" if v in D else "muted", r=2.8 if v in D else 1.6)
    b.caption = rf"$X \cup Y$, with {len(D)} vertices"
