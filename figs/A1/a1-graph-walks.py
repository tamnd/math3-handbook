"""A1, Chapter 3, fig:graph-walks. Walks in a graph and the powers of its adjacency matrix.

The graph has the vertices 1 to 4 and the edges 1-2, 2-3, 3-4, 4-1 and 1-3. (a) The two walks of length 3 from 2 to
4, one in each copy of the graph. (b) A^3, with the entry (2, 4) tinted. (c) The two triangles 1-2-3 and 1-3-4
through vertex 1; each gives two closed walks of length 3 at 1, one in each direction. The method: the program lists
all walks of length 3 by brute force and checks the counts against A^3.
"""

from itertools import product

from c3kit import cells, mul

from mhb.figlib import FULL, figure, style

V = [1, 2, 3, 4]
EDGES = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
ADJ = [[int((i, j) in EDGES or (j, i) in EDGES) for j in V] for i in V]
A3 = mul(mul(ADJ, ADJ), ADJ)
assert A3 == [[4, 5, 5, 5], [5, 2, 5, 2], [5, 5, 4, 5], [5, 2, 5, 2]]


def walks(i, j, k):
    out = []
    for mid in product(V, repeat=k - 1):
        w = (i, *mid, j)
        if all(ADJ[a - 1][b - 1] for a, b in zip(w, w[1:])):
            out.append(w)
    return out


assert all(len(walks(i, j, 3)) == A3[i - 1][j - 1] for i in V for j in V)
W24 = walks(2, 4, 3)
assert W24 == [(2, 1, 3, 4), (2, 3, 1, 4)]
CLOSED = walks(1, 1, 3)
assert sorted(CLOSED) == [(1, 2, 3, 1), (1, 3, 2, 1), (1, 3, 4, 1), (1, 4, 3, 1)]
POS = {1: (0, 1.4), 2: (1.4, 1.4), 3: (1.4, 0), 4: (0, 0)}
SPOT = {1: "above left", 2: "above right", 3: "below right", 4: "below left"}


def graph(c, dx=0.0, walk=None):
    at = {v: (x + dx, y) for v, (x, y) in POS.items()}
    for a, b in EDGES:
        c.segment(at[a], at[b], color="muted", width=style.VECTOR)
    if walk:
        for a, b in zip(walk, walk[1:]):
            p, q = at[a], at[b]
            d = ((q[0] - p[0]) * 0.12, (q[1] - p[1]) * 0.12)
            c.arrow((p[0] + d[0], p[1] + d[1]), (q[0] - d[0], q[1] - d[1]), color="accent", width=style.CURVE)
    for v in V:
        c.point(at[v], str(v), pos=SPOT[v], r=2.2)
    return at


ALT = ("(a) Two copies of a square graph, 1 and 2 on top, 4 and 3 below, with the diagonal 1 to 3; arrows trace 2, "
       "1, 3, 4 and 2, 3, 1, 4. (b) A cubed, rows 4 5 5 5, 5 2 5 2, 5 5 4 5, 5 2 5 2, entry (2, 4) shaded. (c) Both "
       "triangles shaded, each with a circular arrow.")


@figure("a1-graph-walks", size=(FULL, 1.9), panels=3, ratios=(2, 1.3, 1), share=False, alt=ALT)
def graph_walks(a, b, c):
    graph(a, 0.0, W24[0])
    graph(a, 2.4, W24[1])
    a.caption = "two walks from 2 to 4"
    cells(b, A3, tinted={(1, 3)}, k=0.6)
    b.caption = "$A^3$"
    at = graph(c)
    c.region([at[1], at[2], at[3]], color="accent", k=0.8)
    c.region([at[1], at[3], at[4]], color="accent", k=0.8)
    for tri in ((1, 2, 3), (1, 3, 4)):
        cx = sum(at[v][0] for v in tri) / 3
        cy = sum(at[v][1] for v in tri) / 3
        c.arc((cx, cy), 0.18, 30, 330, color="accent", width=style.VECTOR, arrow="<->")
    c.caption = "closed walks at 1"
