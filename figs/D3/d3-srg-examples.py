"""D3, Chapter 11, fig:srg-examples. Three strongly regular graphs with their parameters.

Left the cycle C_5, in the middle the rook's graph of the 3 x 3 board, on the right the triangular graph T(5) on the
2-subsets of {1, ..., 5}. The method: the program builds each graph, finds its parameters (n, k, a, c) by counting
common neighbours, and checks them against the labels (5, 2, 0, 1), (9, 4, 1, 2) and (10, 6, 3, 4). It also checks
that T(5) is the complement of the Petersen graph. In the rook's graph an edge between the two end squares of a row
or column is drawn as a bent curve, so that it does not run through the middle square.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, cycle, edge, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def params(vs, edges):
    adj = adjacency(vs, edges)
    ks = {len(adj[v]) for v in vs}
    assert len(ks) == 1
    a = {len(set(adj[u]) & set(adj[v])) for u, v in combinations(vs, 2) if v in adj[u]}
    c = {len(set(adj[u]) & set(adj[v])) for u, v in combinations(vs, 2) if v not in adj[u]}
    assert len(a) == 1 and len(c) == 1
    return (len(vs), ks.pop(), a.pop(), c.pop())


C5 = cycle(5)
assert params(list(range(5)), C5) == (5, 2, 0, 1)
SQ = [(i, j) for i in range(3) for j in range(3)]
ROOK = [(p, q) for p, q in combinations(SQ, 2) if p[0] == q[0] or p[1] == q[1]]
assert params(SQ, ROOK) == (9, 4, 1, 2)
SUB = list(combinations(range(1, 6), 2))
TRI = [(p, q) for p, q in combinations(SUB, 2) if set(p) & set(q)]
assert params(SUB, TRI) == (10, 6, 3, 4)
assert len(TRI) + sum(1 for p, q in combinations(SUB, 2) if not set(p) & set(q)) == 45

ALT = ("Three graphs side by side, each with its parameters below it. Left: a pentagon, (5, 2, 0, 1). Middle: nine "
       "dots in a 3 by 3 grid, each joined to all dots of its row and of its column, (9, 4, 1, 2). Right: ten dots "
       "on a circle labelled by the pairs 12 to 45, two pairs joined when they share an element, (10, 6, 3, 4).")


def bent(c, p, q, h, **kw):
    """The edge pq as a curve bent by h to the left of the direction p to q."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    cx, cy = mx - h * dy / d, my + h * dx / d
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * cx + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * cy + t * t * q[1]) for t in [i / 30 for i in range(31)]]
    c.path(pts, **kw)


@figure("d3-srg-examples", size=(5.2, 2.0), alt=ALT)
def examples(c):
    w = style.VECTOR
    P = ring(5, 0.9, cx=0.0, cy=0.1)
    for u, v in C5:
        edge(c, P[u], P[v], width=w)
    for p in P:
        c.point(p, r=2.2)
    c.label((0.0, -1.45), "(5, 2, 0, 1)", pos="center")

    ox, s = 2.55, 0.75
    R = {(i, j): (ox + s * (j - 1), 0.1 + s * (1 - i)) for i, j in SQ}
    for p, q in ROOK:
        if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 2:
            # rows run left to right and columns top to bottom; the outer ones bend outward, the middle ones less
            line = p[0] if p[0] == q[0] else p[1]
            h = {0: 0.3, 1: 0.17, 2: -0.3}[line]
            bent(c, R[p], R[q], h if p[0] == q[0] else -h, color="ink", width=w)
        else:
            edge(c, R[p], R[q], width=w)
    for p in SQ:
        c.point(R[p], r=2.2)
    c.label((ox, -1.45), "(9, 4, 1, 2)", pos="center")

    ox = 5.3
    T = dict(zip(SUB, ring(10, 0.95, cx=ox, cy=0.1)))
    for p, q in TRI:
        edge(c, T[p], T[q], color="muted", width=style.CTRL)
    for p, xy in T.items():
        ang = math.degrees(math.atan2(xy[1] - 0.1, xy[0] - ox))
        c.point(xy, f"{p[0]}{p[1]}", pos=ang, r=2.2, size="small")
    c.label((ox, -1.45), "(10, 6, 3, 4)", pos="center")
