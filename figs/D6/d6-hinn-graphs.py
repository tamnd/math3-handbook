"""D6, Chapter 3, fig:hinn-graphs. The 2-regular graphs on the vertices 1, ..., 5.

The program lists all sets of edges on five labelled vertices, keeps those in which each vertex has the degree 2, and
checks that there are 12 of them and that each one is a single cycle through all five vertices. It draws them in the
order 1, a, b, c, d with a < d, so each cycle is drawn once.
"""

from itertools import combinations, permutations
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

V = range(1, 6)
PAIRS = list(combinations(V, 2))


def degrees(edges):
    return [sum(v in e for e in edges) for v in V]


REGULAR = [set(es) for r in range(len(PAIRS) + 1) for es in combinations(PAIRS, r) if degrees(es) == [2] * 5]
assert len(REGULAR) == 12

CYCLES = []
for rest in permutations(range(2, 6)):
    if rest[0] < rest[-1]:
        walk = (1,) + rest + (1,)
        CYCLES.append({tuple(sorted(walk[i:i + 2])) for i in range(5)})
assert len(CYCLES) == 12
assert sorted(map(sorted, CYCLES)) == sorted(map(sorted, REGULAR))

ALT = ("Twelve small pentagons in two rows of six. In each one the five corners carry the labels 1 to 5 in the same "
       "places, and five edges form one cycle through all five vertices. The twelve cycles are all different, and "
       "they are all the graphs on these five vertices in which each vertex has the degree 2.")

R = 0.3


def place(v, cx, cy):
    a = pi / 2 - 2 * pi * (v - 1) / 5
    return cx + R * cos(a), cy + R * sin(a)


@figure("d6-hinn-graphs", size=(FULL, 2.3), alt=ALT)
def graphs(c):
    for idx, cyc in enumerate(CYCLES):
        cx, cy = 1.05 * (idx % 6), -1.1 * (idx // 6)
        for i, j in sorted(cyc):
            c.segment(place(i, cx, cy), place(j, cx, cy), color="accent", width=style.CTRL)
        for v in V:
            p = place(v, cx, cy)
            c.point(p, color="ink")
            q = place(v, cx, cy)
            lx, ly = cx + 1.45 * (q[0] - cx), cy + 1.45 * (q[1] - cy)
            c.label((lx, ly), str(v), pos="center", size="scriptsize", color="muted")
