"""D3, Chapter 11, fig:srg-moore-tree. The Petersen graph seen from one vertex, as in the Moore bound.

The vertex v is on top, its 3 neighbours below it and their 6 other neighbours at the bottom, each under its parent.
The tree edges are solid; the 6 other edges are dashed curves below the bottom row. The method: the program builds
the Petersen graph from the 2-subsets of {1, ..., 5}, checks that the layers have the sizes 1, 3 and 6 with
1 + 3 + 6 = 10 = 3^2 + 1, that the edges not in the tree join the bottom row into one 6-cycle, and that the two
children of each middle vertex are opposite on that cycle, as in the proof of cor:srg-petersen-unique.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

VS = list(combinations(range(1, 6), 2))
EDGES = [(p, q) for p, q in combinations(VS, 2) if not set(p) & set(q)]
ADJ = adjacency(VS, EDGES)
V = (1, 2)
N = sorted(ADJ[V])
KIDS = {w: [x for x in sorted(ADJ[w]) if x != V] for w in N}
BOTTOM = [x for w in N for x in KIDS[w]]
assert 1 + len(N) + len(BOTTOM) == len(VS) == 3 ** 2 + 1 and len(set(BOTTOM)) == 6
TREE = {frozenset((V, w)) for w in N} | {frozenset((w, x)) for w in N for x in KIDS[w]}
REST = [e for e in EDGES if frozenset(e) not in TREE]
assert len(REST) == 6 and all(p in BOTTOM and q in BOTTOM for p, q in REST)
CYC = adjacency(BOTTOM, REST)
assert all(len(CYC[x]) == 2 for x in BOTTOM) and len(components(CYC)) == 1


def dist(a, b):
    seen, layer, d = {a}, {a}, 0
    while b not in layer:
        layer = {y for x in layer for y in CYC[x] if y not in seen}
        seen |= layer
        d += 1
    return d


assert all(dist(*KIDS[w]) == 3 for w in N)


def spread(order):
    at = {x: i for i, x in enumerate(order)}
    return sum(abs(at[p] - at[q]) for p, q in REST)


# swap the two children of a middle vertex where this shortens the dashed curves
BOTTOM = min(([x for i, w in enumerate(N) for x in (KIDS[w][::-1] if s >> i & 1 else KIDS[w])] for s in range(8)),
             key=spread)

ALT = ("A tree drawn downward: the top vertex v, three vertices below it, and two vertices under each of these, six "
       "at the bottom. Six dashed curves below the bottom row join the six bottom vertices into one cycle; the two "
       "children of each middle vertex are opposite on that cycle.")


def bent(c, p, q, h, **kw):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    cx, cy = mx - h * dy / d, my + h * dx / d
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * cx + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * cy + t * t * q[1]) for t in [i / 40 for i in range(41)]]
    c.path(pts, **kw)


@figure("d3-srg-moore-tree", size=(3.0, 2.8), alt=ALT)
def moore_tree(c):
    pos = {V: (0.0, 1.7)}
    for i, w in enumerate(N):
        pos[w] = (1.2 * (i - 1), 0.85)
    for i, x in enumerate(BOTTOM):
        pos[x] = (0.6 * (i - 2.5), 0.0)
    for e in TREE:
        p, q = tuple(e)
        edge(c, pos[p], pos[q], width=style.CURVE)
    for p, q in REST:
        if pos[p][0] > pos[q][0]:
            p, q = q, p
        span = pos[q][0] - pos[p][0]
        bent(c, pos[p], pos[q], -0.2 - 0.4 * span, color="series2", width=style.VECTOR, dash="dashed")
    c.point(pos[V], "v", pos="above", r=2.4)
    for x in N + BOTTOM:
        c.point(pos[x], r=2.4)
