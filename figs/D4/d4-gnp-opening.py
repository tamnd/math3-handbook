"""D4, Chapter 4, fig:gnp-opening. G(100, p) at four values of p, from scattered edges to a connected graph.

The method: the program draws one uniform number for each of the 4950 pairs of 100 vertices, from a seeded generator,
and the graph at p has the pairs whose number is at most p. So the four graphs grow with p, as in the coupling of
Section 4.2. It takes the first seed from 1 on for which the graph at p = 0.06 is connected. It checks that the graphs
are nested, that the graph at p = 0.005 has no component with 10 vertices or more, and that the numbers in the ALT
text are the computed ones. The edges of the largest component are drawn in the accent color.
"""

import math
import random
from itertools import combinations

from mhb.figlib import FULL, figure, style

N = 100
PS = [0.005, 0.015, 0.03, 0.06]
PAIRS = list(combinations(range(N), 2))


def components(edges):
    parent = list(range(N))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in edges:
        parent[find(u)] = find(v)
    comp = {}
    for v in range(N):
        comp.setdefault(find(v), []).append(v)
    return sorted(comp.values(), key=len, reverse=True)


for SEED in range(1, 1000):
    rng = random.Random(SEED)
    U = {e: rng.random() for e in PAIRS}
    GRAPHS = [[e for e in PAIRS if U[e] <= p] for p in PS]
    if len(components(GRAPHS[-1])) == 1:
        break
COMPS = [components(g) for g in GRAPHS]
SIZES = [[len(c) for c in cs] for cs in COMPS]
for a, b in zip(GRAPHS, GRAPHS[1:]):
    assert set(a) <= set(b)
assert SIZES[0][0] < 10 and len(SIZES[-1]) == 1
EDGES = [len(g) for g in GRAPHS]
LARGEST = [s[0] for s in SIZES]
ISOLATED = [s.count(1) for s in SIZES]
assert SEED == 1 and EDGES == [28, 81, 165, 313] and LARGEST == [8, 76, 95, 100] and ISOLATED == [57, 17, 5, 0]

POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N))
       for v in range(N)}

ALT = ("Four drawings of 100 dots on a circle with the edges of a random graph as chords, for p = 0.005, 0.015, 0.03 "
       "and 0.06. Each graph contains the one before it. They have 28, 81, 165 and 313 edges, and their largest "
       "components have 8, 76, 95 and 100 vertices. The number of dots with no edge falls from 57 to 17, 5 and 0, "
       "and the last graph is connected.")


def draw(c, i):
    big = set(COMPS[i][0])
    for u, v in GRAPHS[i]:
        c.segment(POS[u], POS[v], color="accent" if u in big else "muted", width=style.CTRL)
    for v in range(N):
        c.point(POS[v], r=0.9, color="ink")
    c.caption = rf"$p = {PS[i]}$"


@figure("d4-gnp-opening", size=(FULL, 1.75), panels=4, alt=ALT)
def opening(a, b, c, d):
    for i, cv in enumerate((a, b, c, d)):
        draw(cv, i)
