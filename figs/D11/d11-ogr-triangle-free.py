"""D11, Chapter 9, fig:ogr-triangle-free. The extremal graph for triangles, and the edge used in the induction.

Left: the complete bipartite graph K_{4,4}, with 16 = 8^2/4 edges and no triangle. One more edge inside the top side,
dashed, closes a triangle, which is coloured. Right: an edge uv of a graph with no triangle on eight vertices. No
other vertex is joined to both u and v, so deg(u) + deg(v) <= 8. The method: the program checks that K_{4,4} has
16 edges and no triangle, that the extra edge makes 4 triangles, and that the graph on the right has no triangle and
deg(u) + deg(v) = 7.
"""

import itertools

from mhb.figlib import FULL, figure, tint

TOP, BOT = [0, 1, 2, 3], [4, 5, 6, 7]
EDGES = {frozenset((a, b)) for a in TOP for b in BOT}


def triangles(E, n=8):
    return [t for t in itertools.combinations(range(n), 3)
            if all(frozenset(p) in E for p in itertools.combinations(t, 2))]


assert len(EDGES) == 8 * 8 // 4 and not triangles(EDGES)
EXTRA = frozenset((1, 2))
TRI = triangles(EDGES | {EXTRA})
assert len(TRI) == 4 and (1, 2, 5) in TRI

# right: u = 0, v = 1; others 2..7
U, V = 0, 1
NU, NV = [2, 3, 4], [5, 6]
R_EDGES = {frozenset((U, V))} | {frozenset((U, w)) for w in NU} | {frozenset((V, w)) for w in NV}
R_EDGES |= {frozenset((4, 5)), frozenset((6, 7))}
assert not triangles(R_EDGES)
DEG = {x: sum(1 for e in R_EDGES if x in e) for x in range(8)}
assert DEG[U] + DEG[V] == 7 and not (set(NU) & {w for w in range(8) if frozenset((V, w)) in R_EDGES})

ALT = ("Left: four dots in a top row and four in a bottom row, each top dot joined to each bottom dot. A dashed "
       "coloured edge joins the second and third top dots, and the edges from both of them to the second bottom "
       "dot are coloured, forming a triangle. Right: an edge from u to v at the left, and six dots in a column at "
       "the right. u is joined to the top three dots and v to the next two. Two short edges join the third dot to "
       "the fourth and the fifth to the sixth; no dot is joined to both u and v.")


@figure("d11-ogr-triangle-free", size=(FULL, 2.0), panels=2, alt=ALT)
def triangle_free(left, right):
    P = {v: (0.6 * i, 1.2) for i, v in enumerate(TOP)} | {v: (0.6 * i, 0.0) for i, v in enumerate(BOT)}
    hot = {frozenset(p) for p in itertools.combinations((1, 2, 5), 2)}
    for e in EDGES:
        a, b = sorted(e)
        if e not in hot:
            left.segment(P[a], P[b], color=tint("ink", 0.55), width=0.6)
    for e in hot:
        a, b = sorted(e)
        left.segment(P[a], P[b], color="accent", width=1.6, dash="dashed" if e == EXTRA else "solid")
    for v in P:
        left.point(P[v], r=2.2)
    Q = {U: (0.0, 1.0), V: (0.0, 0.2)} | {w: (1.4, 1.5 - 0.3 * i) for i, w in enumerate(range(2, 8))}
    for e in R_EDGES:
        a, b = sorted(e)
        hot_e = U in e or V in e
        right.segment(Q[a], Q[b], color="accent" if e == frozenset((U, V)) else ("ink" if hot_e else "muted"),
                      width=1.6 if e == frozenset((U, V)) else 0.8)
    for w in Q:
        right.point(Q[w], r=2.2)
    right.label((Q[U][0] - 0.15, Q[U][1]), "u", pos="center")
    right.label((Q[V][0] - 0.15, Q[V][1]), "v", pos="center")
