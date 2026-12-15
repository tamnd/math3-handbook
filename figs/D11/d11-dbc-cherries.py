"""D11, Chapter 6, fig:dbc-cherries. Cherries counted at their middle vertex and at their two ends.

A cherry is a path u - v - w of length 2; v is its middle and {u, w} its pair of ends. Left: a graph on six vertices,
each labelled with C(d(v), 2), the number of cherries with middle v; one cherry is drawn thick. Right: the same
graph, with the pair {1, 3} marked and its common neighbours 0, 2 and 4 drawn thick. The method: the program
counts the cherries by middles, as the sum of C(d(v), 2), and by ends, as the sum over pairs of the number of
common neighbours, and checks that both give 19.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

N = 6
EDGES = [(i, (i + 1) % N) for i in range(N)] + [(0, 2), (0, 3), (1, 4)]
NB = {v: {u for e in EDGES for u in e if v in e and u != v} for v in range(N)}
DEG = [len(NB[v]) for v in range(N)]
assert DEG == [4, 3, 3, 3, 3, 2]
BY_MIDDLE = sum(math.comb(d, 2) for d in DEG)
BY_ENDS = sum(len(NB[u] & NB[w]) for u, w in itertools.combinations(range(N), 2))
assert BY_MIDDLE == BY_ENDS == 19
CHERRY = (1, 0, 5)
assert CHERRY[0] in NB[CHERRY[1]] and CHERRY[2] in NB[CHERRY[1]]
PAIR = (1, 3)
COMMON = sorted(NB[PAIR[0]] & NB[PAIR[1]])
assert COMMON == [0, 2, 4]

POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N))
       for v in range(N)}

ALT = ("Two copies of a graph on six vertices around a hexagon, with the hexagon edges and three chords. Left: "
       "each vertex carries the number of pairs of its neighbours, 6, 3, 3, 3, 3 and 1, which add up to 19; one "
       "path of length 2 through the top vertex is drawn thick. Right: the vertices 1 and 3 are circled, and the "
       "three paths of length 2 between them, through 0, 2 and 4, are drawn thick.")


def base(c, s):
    for u, w in EDGES:
        c.segment((POS[u][0] * s, POS[u][1] * s), (POS[w][0] * s, POS[w][1] * s), color=tint("ink", 0.45),
                  width=0.7)


@figure("d11-dbc-cherries", size=(FULL, 2.4), panels=2, alt=ALT)
def cherries(left, right):
    s = 1.0
    P = {v: (x * s, y * s) for v, (x, y) in POS.items()}
    base(left, s)
    left.path([P[v] for v in CHERRY], color="accent", width=2.0)
    for v in range(N):
        left.point(P[v], r=2.2)
        x, y = POS[v]
        left.label((x * 1.32, y * 1.32), rf"\tbinom{{{DEG[v]}}}{{2}} = {math.comb(DEG[v], 2)}", pos="center",
                   size="scriptsize")
    base(right, s)
    for m in COMMON:
        right.path([P[PAIR[0]], P[m], P[PAIR[1]]], color="accent", width=2.0)
    for v in range(N):
        right.point(P[v], label=str(v), pos="auto", r=2.2)
    for v in PAIR:
        right.circle(P[v], 0.11, color="accent", width=1.0)
