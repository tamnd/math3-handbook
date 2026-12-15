"""D3, Chapter 1, fig:kcon-contraction. The prism, a 3-connected graph, and the contraction of two of its edges.

The prism has the triangles a b c and a' b' c' and the edges a a', b b', c c'. Contracting a a' to one vertex w gives
the wheel W4 with the hub w and the rim b c c' b', which is 3-connected. Contracting a b to w leaves c with the two
neighbours w and c', so {w, c'} separates c from the rest and the result is not 3-connected. The method: the
program contracts the edges and computes the connectivity of the three graphs by its definition.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, kappa, key  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

NAMES = ["a", "b", "c", "a'", "b'", "c'"]
EDGES = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]


def contract(edges, e):
    """G/e: the ends of e become the vertex 'w'; loops and second edges are dropped."""
    x, y = e
    out = set()
    for u, v in edges:
        u, v = ("w" if u in (x, y) else u), ("w" if v in (x, y) else v)
        if u != v:
            out.add(tuple(sorted((u, v), key=str)))
    return sorted(out, key=str)


def verts(edges):
    return sorted({w for e in edges for w in e}, key=str)


G2, G3 = contract(EDGES, (0, 3)), contract(EDGES, (0, 1))
assert kappa(adjacency(range(6), EDGES)) == 3
assert kappa(adjacency(verts(G2), G2)) == 3 and len(G2) == 8
assert kappa(adjacency(verts(G3), G3)) == 2 and len(adjacency(verts(G3), G3)[2]) == 2
P = {0: (0.0, 1.0), 1: (-0.95, -0.55), 2: (0.95, -0.55), 3: (0.0, 0.4), 4: (-0.42, -0.22), 5: (0.42, -0.22)}
LP = {0: "above", 1: "left", 2: "right", 3: "right", 4: "below", 5: "below"}
P2 = {"w": (0.0, 0.2), 1: (-0.95, -0.55), 2: (0.95, -0.55), 4: (-0.6, 0.8), 5: (0.6, 0.8)}
P3 = {"w": (-0.6, 0.6), 2: (0.95, -0.55), 3: (-0.2, -0.15), 4: (-0.95, -0.55), 5: (0.35, -0.55)}
LAB = {"w": "w", 1: "b", 2: "c", 3: "a'", 4: "b'", 5: "c'"}

ALT = ("Three drawings. Left: a triangle a, b, c with a smaller triangle a', b', c' inside, joined by the lines aa', "
       "bb' and cc'; the line aa' is colored and ab is dashed. Middle: the result of shrinking aa' to a dot w, a "
       "four-sided rim b, c, c', b' with w joined to all four. Right: the result of shrinking ab to a dot w, where c "
       "has only two lines, to w and to c', and is drawn hollow.")


def draw(c, pos, edges, labels, lpos, hollow=(), accent=(), dashed=()):
    for e in edges:
        k = key(e) if all(isinstance(x, int) for x in e) else e
        if k in accent:
            edge(c, pos[e[0]], pos[e[1]], color="accent", width=style.CURVE + 0.4)
        elif k in dashed:
            edge(c, pos[e[0]], pos[e[1]], color="muted", width=style.CURVE, dash="dashed")
        else:
            edge(c, pos[e[0]], pos[e[1]])
    for v, p in pos.items():
        c.point(p, labels[v], pos=lpos.get(v, "auto"), hollow=v in hollow, r=3.0 if v in hollow else 2.0,
                color="accent" if v == "w" else "ink")


@figure("d3-kcon-contraction", size=(FULL, 1.45), panels=3, alt=ALT)
def contraction(a, b, c):
    draw(a, P, EDGES, dict(enumerate(NAMES)), LP, accent={(0, 3)}, dashed={(0, 1)})
    a.caption = "the prism"
    draw(b, P2, G2, LAB, {"w": "below", 1: "left", 2: "right", 4: "above", 5: "above"})
    b.caption = r"contract $aa'$: the wheel $W_4$"
    draw(c, P3, G3, LAB, {"w": "above", 2: "right", 3: "right", 4: "left", 5: "below"}, hollow={2})
    c.caption = r"contract $ab$: $c$ has degree 2"
