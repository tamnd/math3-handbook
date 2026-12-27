"""A15, Chapter 1, fig:prim-orbitals. The two orbital graphs of S_5 on the ten pairs from five elements.

The program computes the orbits of S_5 on the ordered pairs of pairs, and it checks the numbers of edges and neighbors, that both
graphs are connected, and that no edge goes through the disk of another point."""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure, tint

OUTER, INNER = ["12", "34", "15", "23", "45"], ["35", "25", "24", "14", "13"]
V = OUTER + INNER
assert sorted(V) == ["".join(p) for p in combinations("12345", 2)]
ORBITS = {frozenset((("".join(sorted(g[int(x) - 1] for x in u))), "".join(sorted(g[int(x) - 1] for x in v)))
                    for g in permutations("12345")) for u in V for v in V}
assert sorted(map(len, ORBITS)) == [10, 30, 60]
EDGES = {}
for orb in ORBITS:
    if len(orb) > 10:
        assert {(v, u) for u, v in orb} == orb
        EDGES[len(orb) // 2] = [(u, v) for u, v in combinations(V, 2) if (u, v) in orb]
assert {n: len(e) for n, e in EDGES.items()} == {15: 15, 30: 30}
assert all(not set(u) & set(v) for u, v in EDGES[15])

R, RAD = 0.235, {0: 2.6, 1: 1.1}
POS = {v: (RAD[k] * math.cos(math.radians(90 + 72 * i)), RAD[k] * math.sin(math.radians(90 + 72 * i)))
       for k, ring in enumerate((OUTER, INNER)) for i, v in enumerate(ring)}


def neighbors(edges, x):
    return {v if u == x else u for u, v in edges if x in (u, v)}


def connected(edges):
    seen, todo = {"12"}, ["12"]
    while todo:
        for y in neighbors(edges, todo.pop()) - seen:
            seen.add(y)
            todo.append(y)
    return len(seen) == 10


def clearance(edges):
    best = 9.0
    for u, v in edges:
        (x0, y0), (x1, y1) = POS[u], POS[v]
        d2 = (x1 - x0) ** 2 + (y1 - y0) ** 2
        for w in V:
            if w not in (u, v):
                t = min(1, max(0, ((POS[w][0] - x0) * (x1 - x0) + (POS[w][1] - y0) * (y1 - y0)) / d2))
                best = min(best, math.dist(POS[w], (x0 + t * (x1 - x0), y0 + t * (y1 - y0))))
    return best


assert all(connected(e) and clearance(e) > R + 0.03 for e in EDGES.values())
assert [len(neighbors(EDGES[n], "12")) for n in (15, 30)] == [3, 6]

ALT = ("Two graphs on the same ten points, which are disks with the names 12, 34, 15, 23, 45 on an outer circle and 35, 25, 24, 14, 13 "
       "on an inner circle. Left: the graph of Petersen, an outer pentagon, an inner star with five points and five lines "
       "between them. The three neighbors 34, 45 and 35 of 12 are filled. Right: the 30 other lines. The six neighbors 15, 23, "
       "25, 24, 14 and 13 of 12 are filled. The lines at 12 are thick, and 12 has a thick circle.")


def graph(c, edges):
    near = neighbors(edges, "12")
    for u, v in edges:
        at = "12" in (u, v)
        c.segment(POS[u], POS[v], color="accent" if at else "muted", width=1.5 if at else 0.6)
    for v, p in POS.items():
        c.circle(p, R, color="accent" if v == "12" else "ink", width=1.6 if v == "12" else 0.7,
                 fill=tint("accent", 0.6) if v in near else "white")
        c.label(p, v, pos="center", size="scriptsize")


@figure("a15-prim-orbitals", size=(FULL, 2.6), panels=2, alt=ALT)
def orbitals(a, b):
    graph(a, EDGES[15])
    a.caption = "disjoint pairs"
    graph(b, EDGES[30])
    b.caption = "pairs with one element in common"
