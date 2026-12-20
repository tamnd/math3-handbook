"""D3, Chapter 4, fig:ham-toughness. A set S of two vertices whose removal leaves three components.

The graph has the two vertices s, t of S, a triangle, an edge and a single vertex, each joined to both s and t. The
method: the program checks that G - S has 3 = |S| + 1 components, so G is not 1-tough, and checks by a full search
that G has no Hamiltonian cycle but has a Hamiltonian path.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

S = ["s", "t"]
EDGES = [("a", "b"), ("b", "c"), ("a", "c"), ("d", "e"), ("s", "a"), ("s", "b"), ("t", "b"), ("t", "c"), ("s", "d"),
         ("t", "e"), ("s", "f"), ("t", "f")]
ADJ = adjacency(list("stabcdef"), EDGES)
COMPS = components(ADJ, S)
assert len(COMPS) == len(S) + 1 and len(components(ADJ)) == 1


def ham(adj, closed):
    vs = list(adj)

    def go(path, seen):
        if len(path) == len(vs):
            return not closed or path[0] in adj[path[-1]]
        return any(go(path + [w], seen | {w}) for w in adj[path[-1]] if w not in seen)

    return any(go([v], {v}) for v in vs)


assert not ham(ADJ, True) and ham(ADJ, False)
POS = {"s": (0, 0.75), "t": (0, -0.75), "a": (-1.55, 0.3), "b": (-1.15, 0), "c": (-1.55, -0.3), "d": (-0.25, 0),
       "e": (0.25, 0), "f": (1.25, 0)}
LPOS = {"s": "above", "t": "below", "a": "left", "b": "above", "c": "left", "d": "below", "e": "above", "f": "right"}

ALT = ("Two colored dots s above and t below. Between them, three groups: a triangle on the left, an edge in the "
       "middle and one dot on the right. Each group is joined to both s and t.")


@figure("d3-ham-toughness", size=(WIDE * 0.6, 1.6), alt=ALT)
def toughness(c):
    for comp in COMPS:
        pts = [POS[v] for v in comp]
        x0, x1 = min(p[0] for p in pts) - 0.26, max(p[0] for p in pts) + 0.26
        y0, y1 = min(p[1] for p in pts) - 0.26, max(p[1] for p in pts) + 0.26
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="muted", width=style.CTRL, dash="dashed")
    for u, v in EDGES:
        edge(c, POS[u], POS[v], width=style.VECTOR)
    for v, p in POS.items():
        c.point(p, v, pos=LPOS[v], color="accent" if v in S else "ink", r=2.6 if v in S else 2.2)
