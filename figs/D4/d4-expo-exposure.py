"""D4, Chapter 7, fig:expo-exposure. The edge exposure martingale of the clique number of G(4, 1/2).

The method: the 6 pairs of the vertices 0, 1, 2, 3 come in the order 01, 02, 12, 03, 13, 23. The program finds the
clique number of each of the 64 graphs and averages out the last edges: the mean at step i over the graphs that
agree on the first i edges is the conditional mean X_i. Each mean is the average of its two children. The program
checks that X_0 = 151/64, that every step moves by at most 1, and that the clique number takes the values 1, 2, 3,
4 on 1, 40, 22 and 1 graphs. One graph, drawn with Python's random.Random(7), gives the marked path; the program
checks that this graph has 4 edges and clique number 3.
"""

import random
from collections import Counter
from fractions import Fraction
from itertools import combinations

from mhb.figlib import FULL, figure

EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]
M = len(EDGES)


def omega(x):
    present = {EDGES[j] for j in range(M) if x >> j & 1}
    best = 1
    for k in (2, 3, 4):
        for s in combinations(range(4), k):
            if all(e in present for e in combinations(s, 2)):
                best = k
    return best


# MEAN[i][x] is the mean of omega over the graphs whose first i edges are the bits of x.
MEAN = [None] * (M + 1)
MEAN[M] = [Fraction(omega(x)) for x in range(1 << M)]
for i in range(M - 1, -1, -1):
    MEAN[i] = [(MEAN[i + 1][x] + MEAN[i + 1][x + (1 << i)]) / 2 for x in range(1 << i)]

assert MEAN[0][0] == Fraction(151, 64)
assert Counter(MEAN[M]) == {1: 1, 2: 40, 3: 22, 4: 1}
for i in range(M):
    for x in range(1 << i):
        for child in (x, x + (1 << i)):
            assert abs(MEAN[i + 1][child] - MEAN[i][x]) <= 1

rng = random.Random(7)
G = sum(1 << j for j in range(M) if rng.random() < 0.5)
PATH = [MEAN[i][G & ((1 << i) - 1)] for i in range(M + 1)]
assert bin(G).count("1") == 4 and PATH[M] == 3

ALT = ("The edge exposure martingale of the clique number of G(4, 1/2): a tree of conditional means over 6 steps, "
       "from the mean 151/64, about 2.36, at step 0 to the values 1, 2, 3 and 4 at step 6. A marked path follows "
       "one graph with 4 edges and ends at 3. Its values are " + ", ".join("%.2f" % float(v) for v in PATH) + ".")


@figure("d4-expo-exposure", size=(FULL, 2.4), aspect="auto", alt=ALT)
def exposure(c):
    c.axes(0, 6.3, 0.6, 4.2, xlabel="i", ylabel="X_i", xticks=range(7), yticks=[1, 2, 3, 4], origin=(0, 0.6),
           zero="")
    for i in range(M):
        for x in range(1 << i):
            for child in (x, x + (1 << i)):
                c.segment((i, float(MEAN[i][x])), (i + 1, float(MEAN[i + 1][child])), color="light", width=0.4)
    for i in range(M + 1):
        for v in sorted(set(MEAN[i])):
            c.point((i, float(v)), color="muted", r=1.0)
    c.path([(i, float(v)) for i, v in enumerate(PATH)], color="accent", width=1.2)
    for i, v in enumerate(PATH):
        c.point((i, float(v)), color="accent", r=1.5)
    c.label((0, float(PATH[0])), "151/64", pos="left", size="footnotesize")
