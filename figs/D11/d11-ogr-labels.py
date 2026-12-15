"""D11, Chapter 9, fig:ogr-labels. The labelling of IMO 1991, Problem 4, by walks along unused edges.

A connected graph with 7 vertices and 10 edges. The first walk starts at v_0 and labels the edges 1, 2, 3, ... in the
order it uses them, until it stops at a vertex with no unused edge. Each later walk starts at a vertex that some walk
has already reached and goes on with the next labels. The edges of the first walk are coloured. The method: the
program runs the walks (each step takes the unused edge to the neighbour with the least number), checks that every
label 1, ..., 10 is used once, and checks that the labels at each vertex of degree 2 or more have greatest common
divisor 1.
"""

from functools import reduce
from math import gcd

from mhb.figlib import FULL, figure

POS = {0: (0.0, 0.0), 1: (1.2, 0.0), 2: (2.4, 0.0), 3: (0.0, 1.0), 4: (1.2, 1.0), 5: (2.4, 1.0), 6: (1.2, 2.0)}
EDGES = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 6), (4, 6), (5, 6)]


def walks():
    lab, walk_of, seen, k, w = {}, {}, [0], 0, 0
    nb = {v: sorted(u for e in EDGES for u in e if v in e and u != v) for v in POS}
    while k < len(EDGES):
        v = next(x for x in seen if any(frozenset((x, u)) not in lab for u in nb[x]))
        while True:
            free = [u for u in nb[v] if frozenset((v, u)) not in lab]
            if not free:
                break
            u = free[0]
            k += 1
            lab[frozenset((v, u))] = k
            walk_of[frozenset((v, u))] = w
            if u not in seen:
                seen.append(u)
            v = u
        w += 1
    return lab, walk_of


LAB, WALK = walks()
assert sorted(LAB.values()) == list(range(1, len(EDGES) + 1))
for v in POS:
    at = [LAB[e] for e in LAB if v in e]
    if len(at) >= 2:
        assert reduce(gcd, at) == 1
FIRST = sorted(LAB[e] for e in LAB if WALK[e] == 0)
assert FIRST == list(range(1, len(FIRST) + 1)) and max(WALK.values()) >= 1

ALT = ("A graph of seven dots: three in a bottom row, three in a middle row and one at the top, with ten edges. Each "
       "edge carries a number from 1 to 10. The first " + str(len(FIRST)) + " numbers lie on a coloured walk that "
       "starts at the bottom left dot, marked v0.")


@figure("d11-ogr-labels", size=(FULL, 2.2), alt=ALT)
def labels(c):
    for e, k in LAB.items():
        a, b = sorted(e)
        first = WALK[e] == 0
        c.segment(POS[a], POS[b], color="accent" if first else "ink", width=1.6 if first else 0.8)
        m = ((POS[a][0] + POS[b][0]) / 2, (POS[a][1] + POS[b][1]) / 2)
        c.label(m, str(k), pos="center", size="footnotesize", halo=True)
    for v, p in POS.items():
        c.point(p, r=2.4)
    c.label((POS[0][0] - 0.2, POS[0][1] - 0.15), "v_0", pos="center")
