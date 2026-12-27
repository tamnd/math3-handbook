"""C7, Chapter 8, fig:mati-rank. Four matroids, each with one circuit.

The program tests in each of the four matroids that the colored set is dependent and that it is independent after one
element is taken out."""

import math
from itertools import permutations

from mhb.figlib import FULL, figure

GRAPH = {1: (0, 0), 2: (2, 0), 3: (3.4, 1.2), 4: (2, 2.4), 5: (0, 2.4)}
EDGES = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1), (2, 4)]
CYCLE = [(2, 3), (3, 4), (2, 4)]


def forest(edges):
    at = {v: v for v in GRAPH}
    for p, q in edges:
        if at[p] == at[q]:
            return False
        a, b = at[p], at[q]
        at = {v: b if x == a else x for v, x in at.items()}
    return True


VECTORS = {"u": (1.7, 0.2), "v": (1.1, 1.3), "w": (-0.6, 1.5), "2w": (-1.2, 3.0)}


def plane(vs):
    if len(vs) < 2:
        return True
    (a, b), (c, d) = (VECTORS[v] for v in vs[:2])
    return len(vs) == 2 and abs(a * d - b * c) > 1e-9


CLASS = {1: 0, 2: 0, 3: 0, 4: 1, 5: 1}
LIMIT = [2, 1]


def limits(s):
    return all(sum(CLASS[e] == k for e in s) <= LIMIT[k] for k in (0, 1))


NEAR = {1: "p", 2: "pq", 3: "q", 4: "qs"}


def matched(s):
    return any(all(y in NEAR[x] for x, y in zip(s, p)) for p in permutations("pqs", len(s)))


for test, circuit in ((forest, CYCLE), (plane, ["u", "v", "w"]), (limits, [1, 2, 3]), (matched, [1, 2, 3])):
    assert not test(circuit) and all(test([x for x in circuit if x != e]) for e in circuit)
assert not plane(["w", "2w"]) and matched([1, 2, 4]) and matched([1, 3, 4])

ALT = ("Four panels. (a) A graph with five vertices and six edges; three edges that form a triangle are thick. (b) Four arrows from one "
       "point: u to the right, v up and to the right, w up and to the left, and 2w, twice as long as w and gray; u, v, w are thick. (c) "
       "Two rounded boxes: the first one has the limit 2 and three filled points 1, 2, 3, the second one the limit 1 and two hollow points "
       "4, 5. (d) A bipartite graph with 1, 2, 3, 4 on the left and p, q, s on the right and the edges 1p, 2p, 2q, 3q, 4q, 4s; the "
       "vertices 1, 2, 3 and their four edges are thick.")


@figure("c7-mati-rank", size=(FULL, 1.75), panels=4, share=False, alt=ALT)
def kinds(a, b, c, d):
    a.view(-0.4, 3.8, -0.6, 3.0)
    for p, q in EDGES:
        on = (p, q) in CYCLE
        a.segment(GRAPH[p], GRAPH[q], color="accent" if on else "ink", width=2.1 if on else 0.8)
    for p in GRAPH.values():
        a.point(p, r=2.2)
    b.view(-1.7, 2.3, -0.5, 3.2)
    for v, p in VECTORS.items():
        if v == "2w":
            b.arrow((0.12, 0.05), (p[0] + 0.12, p[1] + 0.05), color="muted", width=0.9)
            b.label(p, v, pos="left", color="muted", size="footnotesize")
        else:
            b.arrow((0, 0), p, color="accent", width=1.8)
            b.label(p, v, pos="right" if v != "w" else "left", color="accent", size="footnotesize")
    b.point((0, 0), r=1.8)
    c.view(-0.5, 3.9, -0.6, 3.0)
    for x0, x1, name in ((-0.3, 1.6, "2"), (2.1, 3.7, "1")):
        c.rounded_rect(x0, -0.35, x1, 2.2, 0.3, color="ink", width=0.8)
        c.label(((x0 + x1) / 2, 2.2), name, pos="above", size="footnotesize")
    for e, p in {1: (0.25, 1.6), 2: (0.85, 0.95), 3: (0.25, 0.25), 4: (2.6, 1.5), 5: (2.9, 0.4)}.items():
        on = e < 4
        c.point(p, str(e), pos="right", color="accent" if on else "ink", hollow=not on, r=2.6, size="footnotesize")
    d.view(-0.6, 3.2, -0.6, 3.0)
    left = {x: (0, 2.7 - 0.9 * (x - 1)) for x in NEAR}
    right = {"p": (2.6, 2.4), "q": (2.6, 1.3), "s": (2.6, 0.2)}
    for x, ys in NEAR.items():
        for y in ys:
            d.segment(left[x], right[y], color="accent" if x < 4 else "ink", width=1.9 if x < 4 else 0.8)
    for x, p in left.items():
        d.point(p, str(x), pos="left", color="accent" if x < 4 else "ink", hollow=x == 4, r=2.6, size="footnotesize")
    for y, p in right.items():
        d.point(p, y, pos="right", r=2.2, size="footnotesize")
    assert math.isclose(left[1][1] - left[2][1], 0.9)
