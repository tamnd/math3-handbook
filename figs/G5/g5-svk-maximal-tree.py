"""G5, Chapter 3, fig:svk-maximal-tree. A graph, a maximal tree, and the three edges outside it.

The graph has the five vertices x_0, v_1, v_2, v_3, v_4 and seven straight edges. The four thick edges x_0 v_1,
x_0 v_2, v_1 v_3 and v_2 v_4 form the tree T. The thin edges e_1 = v_1 v_2, e_2 = v_3 v_4 and e_3 = v_3 v_2 carry an
arrow for their direction. The program checks with union-find that T has no cycle and reaches all five vertices, so it
is a maximal tree, that the graph has E - V + 1 = 3 edges outside T, and that no two edges cross except at a common
end, so the drawing is a picture of the graph.
"""

import numpy as np

from mhb.figlib import FULL, figure

V = {"x_0": (0.0, 0.0), "v_1": (-1.3, 0.8), "v_2": (1.3, 0.8), "v_3": (-0.75, 1.9), "v_4": (0.75, 1.9)}
TREE = [("x_0", "v_1"), ("x_0", "v_2"), ("v_1", "v_3"), ("v_2", "v_4")]
OUT = [("v_1", "v_2"), ("v_3", "v_4"), ("v_3", "v_2")]

parent = {v: v for v in V}


def find(v):
    while parent[v] != v:
        v = parent[v]
    return v


for p, q in TREE:
    assert find(p) != find(q)          # no cycle
    parent[find(p)] = find(q)
assert len({find(v) for v in V}) == 1  # spanning
assert len(TREE) + len(OUT) - len(V) + 1 == len(OUT) == 3


def cross(p1, p2, p3, p4):
    """Do the open segments p1 p2 and p3 p4 meet?"""
    p1, p2, p3, p4 = map(np.array, (p1, p2, p3, p4))

    def orient(a, b, c):
        return np.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))

    return orient(p1, p2, p3) * orient(p1, p2, p4) < 0 and orient(p3, p4, p1) * orient(p3, p4, p2) < 0


EDGES = TREE + OUT
for i, (a, b) in enumerate(EDGES):
    for c, d in EDGES[i + 1:]:
        if {a, b} & {c, d}:
            continue
        assert not cross(V[a], V[b], V[c], V[d]), (a, b, c, d)

ALT = ("A graph with five dots. The dot x zero is at the bottom, v one and v two to its upper left and upper right, and "
       "v three and v four at the top. Thick edges join x zero to v one and v two, v one to v three, and v two to v "
       "four. Thin edges with arrows, marked e one, e two and e three, join v one to v two, v three to v four, and v "
       "three to v two.")

POS = {"x_0": "below", "v_1": "left", "v_2": "right", "v_3": "above left", "v_4": "above right"}


@figure("g5-svk-maximal-tree", size=(FULL * 0.5, 1.8), alt=ALT)
def plot(c):
    for p, q in TREE:
        c.segment(V[p], V[q], color="accent", width=2.0)
    for k, (p, q) in enumerate(OUT):
        P, Q = np.array(V[p]), np.array(V[q])
        c.segment(P, Q, color="ink", width=0.8)
        c.arrow(P + 0.5 * (Q - P), P + 0.56 * (Q - P), width=0.8)
        m = P + 0.5 * (Q - P)
        c.label(m, f"e_{k + 1}", pos=("below", "above", "above right")[k], size="footnotesize")
    for v, p in V.items():
        c.point(p, v, pos=POS[v], r=2.0, size="footnotesize")
    c.label((-0.75, 0.25), "T", pos="center", color="accent", size="footnotesize")
