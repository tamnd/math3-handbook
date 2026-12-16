"""D3, Chapter 11, fig:srg-friendship-proof. The map phi from N(u) to N(v) in prop:srg-friendship-regular.

The vertex u is on top, its neighbours x_1, x_2, x_3 below it, their images phi(x_i) below them and v at the bottom.
Each x_i is joined to phi(x_i), and each phi(x_i) to v. The picture is a scheme of the proof, since no friendship
graph without a centre exists. The method: the program checks the step of the proof on the windmills with 2 to 5
blades: for every nonadjacent pair u, v the map phi, which sends x in N(u) to the common neighbour of x and v, is
defined, lands in N(v) and is one to one.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

for m in range(2, 6):
    E = [e for i in range(1, m + 1) for e in [(0, 2 * i - 1), (0, 2 * i), (2 * i - 1, 2 * i)]]
    A = adjacency(2 * m + 1, E)
    for u, v in combinations(range(2 * m + 1), 2):
        if v in A[u]:
            continue
        phi = {}
        for x in A[u]:
            cn = set(A[x]) & set(A[v])
            assert len(cn) == 1
            phi[x] = cn.pop()
        assert set(phi.values()) <= set(A[v]) and len(set(phi.values())) == len(phi)

ALT = ("Four rows. The top vertex u is joined to three vertices x1, x2, x3. Each x_i is joined to the vertex phi of "
       "x_i straight below it, and the three vertices phi of x_i are joined to the bottom vertex v. The edges from "
       "the x_i to their images are colored.")


@figure("d3-srg-friendship-proof", size=(2.6, 2.6), alt=ALT)
def proof(c):
    u, v = (0.0, 1.8), (0.0, -0.6)
    xs = [(1.0 * (i - 1), 1.0) for i in range(3)]
    ys = [(1.0 * (i - 1), 0.2) for i in range(3)]
    for i in range(3):
        edge(c, u, xs[i], width=style.VECTOR)
        edge(c, xs[i], ys[i], color="series1", width=style.CURVE * 1.4)
        edge(c, ys[i], v, width=style.VECTOR)
    c.point(u, "u", pos="above", r=2.4)
    c.point(v, "v", pos="below", r=2.4)
    for i in range(3):
        c.point(xs[i], f"x_{i + 1}", pos="left" if i == 0 else "right", r=2.4)
        c.point(ys[i], fr"\phi(x_{i + 1})", pos="left" if i == 0 else "right", r=2.4)
