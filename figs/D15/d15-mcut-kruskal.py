"""D15, Chapter 1, fig:mcut-kruskal. Kruskal's algorithm on a random order of the edges, stopped at two trees.

The graph has a triangle on 0, 1, 4 and a K_4 on 2, 3, 5, 6, joined by the edges 12 and 45. The order of the edges is
fixed here; it is one of the 11! orders. The program runs Kruskal's algorithm on it and stops when two trees are
left. It checks that the five edges taken form two trees, on 0, 1, 4 and on 2, 3, 5, 6, that the two edges dropped
have both ends in one tree, that the cut between the trees is the edges 12 and 45, and that this cut is a minimum
cut, by a search over all cuts. It checks that every edge after the stop that joins the two trees comes after the
last edge taken: no such edge was looked at.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

N = 7
ORDER = [(0, 4), (2, 6), (3, 6), (0, 1), (1, 4), (2, 3), (5, 6), (3, 5), (2, 5), (1, 2), (4, 5)]
EDGES = {(0, 1), (0, 4), (1, 4), (1, 2), (4, 5), (2, 3), (2, 5), (2, 6), (3, 5), (3, 6), (5, 6)}
assert set(ORDER) == EDGES and len(ORDER) == 11

parent = list(range(N))


def find(v):
    while parent[v] != v:
        v = parent[v]
    return v


taken, dropped, trees, stop = [], [], N, None
for k, (a, b) in enumerate(ORDER):
    if trees == 2:
        stop = k
        break
    ra, rb = find(a), find(b)
    if ra == rb:
        dropped.append((a, b))
    else:
        parent[rb] = ra
        taken.append((a, b))
        trees -= 1
assert stop == 7 and len(taken) == 5 and dropped == [(1, 4), (2, 3)]
LEFT = {v for v in range(N) if find(v) == find(0)}
assert LEFT == {0, 1, 4}
CUT = [e for e in ORDER if (e[0] in LEFT) != (e[1] in LEFT)]
assert CUT == [(1, 2), (4, 5)] and all(ORDER.index(e) >= stop for e in CUT)


def size(side):
    return sum(1 for a, b in EDGES if (a in side) != (b in side))


assert min(size(set(s)) for k in range(1, N) for s in combinations(range(1, N), k)) == 2 == len(CUT)

ALT = ("A graph with seven vertices. On the left a triangle on the vertices 0, 1 and 4; on the right four vertices "
       "2, 3, 5 and 6 with all six edges between them. The edges 1 2 and 4 5 join the two parts. Each edge carries "
       "its place in the random order, from 1 to 11. The edges with the places 1, 4 on the left and 2, 3, 7 on the "
       "right are thick and form two trees, in two colors. The edges with the places 5 and 6 are dashed: they were "
       "looked at and dropped. The edges with the places 8 and 9 are thin and grey. The edges with the places 10 and "
       "11, between the two trees, are colored as the cut.")

POS = {0: (0.0, 0.5), 1: (0.9, 1.0), 4: (0.9, 0.0), 2: (2.0, 1.0), 5: (2.0, 0.0), 3: (3.1, 1.0), 6: (3.1, 0.0)}
TREE = {True: "series1", False: "series3"}


@figure("d15-mcut-kruskal", size=(3.6, 1.6), aspect="equal", alt=ALT)
def draw(c):
    for k, (a, b) in enumerate(ORDER):
        p, q = POS[a], POS[b]
        if (a, b) in taken:
            c.segment(p, q, color=TREE[a in LEFT], width=style.CURVE)
        elif (a, b) in dropped:
            c.segment(p, q, width=style.VECTOR, dash="dashed")
        elif (a, b) in CUT:
            c.segment(p, q, color="series2", width=style.VECTOR)
        else:
            c.segment(p, q, color="muted", width=style.CONSTR)
        t = 0.3 if {a, b} in ({2, 6}, {3, 5}) else 0.5
        m = (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.label(m, str(k + 1), pos="center", size="scriptsize", halo=True)
    for v, p in POS.items():
        c.point(p, str(v), pos="left" if v == 0 else ("above" if p[1] > 0.5 else "below"), r=2.4)
