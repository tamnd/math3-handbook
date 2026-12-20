"""D3, Chapter 1, fig:kcon-lowpoint. The depth-first tree of the graph of fig:kcon-blocks, with the back edges and the
low-point of each vertex.

The search starts at a and takes the neighbours in alphabetical order. Each vertex v carries pre(v), the step at which
the search reaches it, and low(v), the least pre(w) of a vertex w that the subtree of v reaches by one back edge (or
pre(v) if it is smaller). The method: the program runs the search, computes the low-points, and checks the rule of
the text: a vertex u other than the root is a cut vertex exactly when it has a child v with low(v) >= pre(u). The
cut vertices it finds are c, e and g.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import G1_EDGES, G1_NAMES, adjacency, components, dfs, key  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

ADJ = adjacency(12, G1_EDGES)
ORDER, PARENT, PRE = dfs(ADJ, 0)
TREE = {key((v, p)) for v, p in PARENT.items() if p is not None}
BACK = [e for e in G1_EDGES if key(e) not in TREE]
CHILDREN = {v: [w for w in ORDER if PARENT.get(w) == v] for v in range(12)}
LOW = {}
for u in reversed(ORDER):
    LOW[u] = min([PRE[u]] + [PRE[w] for w in ADJ[u] if w != PARENT[u] and PRE[w] < PRE[u]] +
                 [LOW[w] for w in CHILDREN[u]])
RULE = [u for u in ORDER[1:] if any(LOW[v] >= PRE[u] for v in CHILDREN[u])]
assert sorted(RULE) == [v for v in range(12) if len(components(ADJ, [v])) > 1] == [2, 4, 6]
assert len(CHILDREN[0]) == 1
DEPTH = {0: 0}
for v in ORDER[1:]:
    DEPTH[v] = DEPTH[PARENT[v]] + 1
X = {}


def place(v, x):
    if not CHILDREN[v]:
        X[v] = x
        return x + 1
    for w in CHILDREN[v]:
        x = place(w, x)
    X[v] = sum(X[w] for w in CHILDREN[v]) / len(CHILDREN[v])
    return x


place(0, 0)
POS = {v: (1.1 * X[v], -0.42 * DEPTH[v]) for v in range(12)}

ALT = ("A tree drawn downwards from a at the top: a, b, c, d, e in a column, then e has three children f, g and k; "
       "g leads down to h, i, j and k to l. Each dot has its name and two numbers, its step in the search and its "
       "low-point. Dashed curves join c to a, e and f to c, j to g, and l to e.")


LPOS = {5: "below right", 4: "above right", 6: "left"}


@figure("d3-kcon-lowpoint", size=(WIDE * 0.75, 3.0), alt=ALT)
def lowpoint(c):
    for u, v in BACK:
        p, q = POS[u], POS[v]
        dx, dy = q[0] - p[0], q[1] - p[1]
        mid = ((p[0] + q[0]) / 2 - 0.3 * dy, (p[1] + q[1]) / 2 + 0.3 * dx)
        if PRE[u] < PRE[v]:
            mid = ((p[0] + q[0]) / 2 + 0.3 * dy, (p[1] + q[1]) / 2 - 0.3 * dx)
        pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mid[0] + t * t * q[0],
                (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * mid[1] + t * t * q[1]) for t in [i / 30 for i in range(31)]]
        c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    for k in TREE:
        c.segment(POS[k[0]], POS[k[1]], color="accent", width=style.CURVE)
    for v in range(12):
        cut = v in RULE
        c.point(POS[v], fr"{G1_NAMES[v]}\;\, {PRE[v]}, {LOW[v]}", pos=LPOS.get(v, "right"), hollow=cut,
                r=3.0 if cut else 2.0, size="footnotesize")
