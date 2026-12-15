"""D3, Chapter 3, fig:fctr-euler-split. The proof of Petersen's 2-factor theorem on the octahedron.

The octahedron is 4-regular: six vertices on a hexagon, each adjacent to all but the opposite one. The Euler circuit
0 1 3 5 1 2 3 4 5 0 2 4 0 orients each edge. The bipartite graph has an edge from u+ to v- for each arc u -> v. The
method: the program checks that the walk is an Euler circuit, that the bipartite graph is 2-regular, and that the
thick edges form a perfect matching of it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import arc, edge, key, ring  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

EDGES = [(i, j) for i in range(6) for j in range(i + 1, 6) if j - i != 3]
WALK = [0, 1, 3, 5, 1, 2, 3, 4, 5, 0, 2, 4, 0]
ARCS = list(zip(WALK, WALK[1:]))
assert sorted(key(a) for a in ARCS) == sorted(EDGES) and WALK[0] == WALK[-1]
assert all(sum(a[0] == v for a in ARCS) == 2 == sum(a[1] == v for a in ARCS) for v in range(6))
SIGMA = {0: 2, 2: 4, 4: 0, 1: 3, 3: 5, 5: 1}
assert all((u, v) in ARCS for u, v in SIGMA.items()) and sorted(SIGMA.values()) == list(range(6))

POS = dict(enumerate(ring(6, 1.0)))
TOP = {v: (2.4 + 0.55 * v, 0.55) for v in range(6)}
BOT = {v: (2.4 + 0.55 * v, -0.55) for v in range(6)}

ALT = ("Left: six dots 0 to 5 on a hexagon, each joined to all but the opposite dot, and every line carries an arrow "
       "along an Euler circuit. Right: a top row of dots 0+ to 5+ and a bottom row 0- to 5-, with a line from u+ to v- "
       "for each arrow from u to v. Six of these lines are thick and form a perfect matching.")


@figure("d3-fctr-euler-split", size=(FULL * 0.8, 1.8), alt=ALT)
def euler_split(c):
    for u, v in ARCS:
        arc(c, POS[u], POS[v], width=style.VECTOR, gap=0.12)
    for v, p in POS.items():
        c.point(p, str(v), pos="auto", r=2.4)
    for u, v in ARCS:
        thick = SIGMA[u] == v
        edge(c, TOP[u], BOT[v], color="accent" if thick else "muted", width=style.CURVE * 1.8 if thick else style.VECTOR)
    for v in range(6):
        c.point(TOP[v], f"{v}^+", pos="above", r=2.4)
        c.point(BOT[v], f"{v}^-", pos="below", r=2.4)
