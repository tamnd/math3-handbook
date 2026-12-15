"""D1, Chapter 12, fig:tutte-odd. A cubic graph with no perfect matching, and the set that shows it.

The centre s is joined to three blocks. Each block is K_4 with one edge cut in two by a new vertex, and this new
vertex is joined to s. So every vertex has degree 3, and there are 16 vertices. The deletion of S = {s} leaves three
components with 5 vertices each, all odd, and 3 > 1 = |S|. The vertex s is in the accent colour, and each odd
component is in a dashed frame. The method: the program checks the degrees and the odd components, and checks by
search that the graph has no perfect matching.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

POS = {"s": (0.0, 0.0)}
EDGES = []
BLOCKS = []
for k in range(3):
    a = math.radians(90 + 120 * k)
    u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(r, t, u=u, v=v):
        return (r * u[0] + t * v[0], r * u[1] + t * v[1])

    names = [f"{k}{i}" for i in range(5)]
    m, p, q, x, y = names
    POS.update({m: at(0.55, 0), p: at(0.95, -0.38), q: at(0.95, 0.38), x: at(1.5, -0.32), y: at(1.5, 0.32)})
    # K_4 on p, q, x, y with the edge pq cut by m
    EDGES += [("s", m), (m, p), (m, q), (p, x), (p, y), (q, x), (q, y), (x, y)]
    BLOCKS.append(names)

V = list(POS)
DEG = {v: sum(v in e for e in EDGES) for v in V}
assert len(V) == 16 and set(DEG.values()) == {3}


def perfect(vs, es):
    if not vs:
        return True
    v = vs[0]
    for e in es:
        if v in e:
            w = e[1] if e[0] == v else e[0]
            if w in vs:
                rest = [z for z in vs if z not in e]
                if perfect(rest, [f for f in es if f[0] in rest and f[1] in rest]):
                    return True
    return False


assert not perfect(V, EDGES)
assert all(len(b) % 2 == 1 for b in BLOCKS)

ALT = ("A dot s in the middle, coloured, with three edges to three groups of five dots, at the top, lower left and "
       "lower right. Each group is drawn in a dashed oval and is a square with both diagonals, one side of which is "
       "broken by the dot that is joined to s.")


@figure("d1-tutte-odd", size=(WIDE * 0.5, 2.2), alt=ALT)
def tutte_odd(c):
    graph_plot(c, POS, EDGES, vcolor={"s": "accent"}, labels={"s": "s"}, lpos={"s": "below"})
    for b in BLOCKS:
        pts = [POS[v] for v in b]
        cx = sum(p[0] for p in pts) / 5
        cy = sum(p[1] for p in pts) / 5
        c.circle((cx, cy), 0.62, color="muted", dash="dashed", width=0.5)
