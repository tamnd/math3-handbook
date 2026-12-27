"""C7, Chapter 8, fig:mati-dual. A plane graph with five vertices, its dual graph, a spanning tree and the dual tree.

The program lists the faces by hand, checks that each edge is on two of them, and tests for all 128 sets of edges that
the set is a spanning tree exactly if the other edges form a spanning tree of the dual graph."""

from itertools import combinations

from mhb.figlib import FULL, figure

AT = {1: (0, 0), 2: (4.4, 0), 3: (4.4, 3), 4: (0, 3), 5: (2.4, 1.3)}
EDGES = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 5), (2, 5), (3, 5)]
FACE = {"p": [(1, 2), (2, 5), (1, 5)], "q": [(2, 3), (3, 5), (2, 5)], "s": [(1, 5), (3, 5), (3, 4), (4, 1)],
        "o": [(1, 2), (2, 3), (3, 4), (4, 1)]}
DUAL = {e: tuple(f for f, es in FACE.items() if e in es) for e in EDGES}
assert all(len(d) == 2 for d in DUAL.values()) and 5 - 7 + 4 == 2


def tree(vertices, edges):
    at = {v: v for v in vertices}
    for p, q in edges:
        if at[p] == at[q]:
            return False
        a, b = at[p], at[q]
        at = {v: b if x == a else x for v, x in at.items()}
    return len(set(at.values())) == 1


for k in range(8):
    for s in combinations(EDGES, k):
        assert tree(AT, s) == tree(FACE, [DUAL[e] for e in EDGES if e not in s])
T = [(1, 2), (2, 5), (3, 5), (3, 4)]
assert tree(AT, T) and tree(FACE, [DUAL[e] for e in EDGES if e not in T])

CENTER = {"p": (2.3, 0.5), "q": (3.75, 1.5), "s": (1.3, 2.05), "o": (6.2, 1.5)}
WAY = {(1, 2): [(2.3, 0.5), (2.5, -0.35), (4.6, -0.6), (5.9, 0.2), (6.2, 1.5)], (2, 3): [(3.75, 1.5), (4.4, 1.5), (6.2, 1.5)],
       (3, 4): [(1.3, 2.05), (1.9, 3.0), (3.0, 3.6), (5.2, 3.3), (6.2, 1.5)],
       (4, 1): [(1.3, 2.05), (0, 1.9), (-0.65, 2.6), (-0.1, 3.75), (2.5, 4.3), (5.6, 3.8), (6.2, 1.5)],
       (1, 5): [(1.3, 2.05), (1.35, 0.95), (2.3, 0.5)], (2, 5): [(2.3, 0.5), (3.2, 0.78), (3.75, 1.5)],
       (3, 5): [(3.75, 1.5), (3.1, 1.95), (1.3, 2.05)]}
assert all({w[0], w[-1]} == {CENTER[f] for f in DUAL[e]} for e, w in WAY.items())


def smooth(ps, n=16):
    """A curve through the points (Catmull-Rom)."""
    q = [ps[0], *ps, ps[-1]]
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(n):
            t = i / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                                    + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return [*out, ps[-1]]


ALT = ("A plane graph with the vertices 1, 2, 3, 4 at the corners of a rectangle and 5 inside, with the four sides and the edges from 5 to "
       "1, 2 and 3. The edges 12, 25, 35, 34 are thick. The dual graph has square vertices p in the triangle 125, q in the triangle 235, s "
       "in the face 1534 and o outside. Seven dashed lines cross the seven edges. The dashed lines through 23, 41 and 15 are thick: they "
       "join q with o, o with s, and s with p.")


@figure("c7-mati-dual", size=(FULL * 0.72, 2.5), alt=ALT)
def dual(c):
    c.view(-0.9, 6.7, -0.8, 4.5)
    for e in EDGES:
        on = e in T
        c.segment(AT[e[0]], AT[e[1]], color="ink", width=2.3 if on else 0.8)
    for e, w in WAY.items():
        on = e not in T
        c.path(smooth(w), color="accent", width=1.9 if on else 0.8, dash="dashed")
    for f, p in CENTER.items():
        c.polygon([(p[0] - 0.17, p[1] - 0.17), (p[0] + 0.17, p[1] - 0.17), (p[0] + 0.17, p[1] + 0.17), (p[0] - 0.17, p[1] + 0.17)],
                  fill="white", color="accent", width=1.0)
        c.label(p, f, pos="center", size="scriptsize", color="accent")
    for v, p in AT.items():
        c.circle(p, 0.2, color="ink", fill="white", width=0.8)
        c.label(p, str(v), pos="center", size="footnotesize")
