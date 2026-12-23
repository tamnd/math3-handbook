"""D7, Chapter 1, fig:tstb-minimum-degree. The join of the pentagon and an independent set for r = 3: the graph with
8 vertices, and the sizes of the sets for the general graph.

The program checks for a = 1, 2 that the join of the blow-up of the pentagon and an independent set of size 3a has no
K_4, that every degree is 5a = 5n/8, and for a = 1 that no coloring with 3 colors exists.
"""

import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, blowup, has_clique, nbrs, on_circle, row  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402


def join(a):
    parts, edges = blowup(a)
    c = [v for p in parts for v in p]
    z = [("z", i) for i in range(3 * a)]
    return c, z, edges, [(u, w) for u in c for w in z]


for A in (1, 2):
    C, Z, INNER, OUTER = join(A)
    NB = nbrs(C + Z, INNER + OUTER)
    assert len(NB) == 8 * A and {len(s) for s in NB.values()} == {5 * A} and not has_clique(C + Z, INNER + OUTER, 4)
C, Z, INNER, OUTER = join(1)
INDEX = {v: i for i, v in enumerate(C + Z)}
assert not any(all(f[INDEX[u]] != f[INDEX[v]] for u, v in INNER + OUTER) for f in product(range(3), repeat=8))

ALT = ("Left: a pentagon with dark sides and corners c1 to c5, and to its right a column of three dots z1, z2, "
       "z3, each joined by thin lines to all five corners. Right: five circles with the letter a in a ring, "
       "joined to a ring by thick lines, and a larger circle with 3a at the right that is joined to all five.")


@figure("d7-tstb-minimum-degree", size=(FULL, 2.2), panels=2, alt=ALT)
def minimum_degree(a, b):
    pos = {v: on_circle(i, 5, start=180) for i, v in enumerate(C)}
    pos.update(zip(Z, reversed(row((2.6, 0), 3, 0.85, 90))))
    for u, v in OUTER:
        a.segment(pos[u], pos[v], color="muted", width=style.CONSTR)
    for u, v in INNER:
        a.segment(pos[u], pos[v], color="ink", width=1.6)
    for i, v in enumerate(C):
        a.point(pos[v], f"c_{i + 1}", pos=["left", "below left", "below", "above", "above left"][i], r=R)
    for i, v in enumerate(Z):
        a.point(pos[v], f"z_{i + 1}", pos="right", r=R)
    a.caption = "(a)"

    ring = [on_circle(i, 5, start=180) for i in range(5)]
    big = (2.6, 0.0)
    for i in range(5):
        b.segment(ring[i], big, color="muted", width=style.VECTOR)
    for i in range(5):
        b.segment(ring[i], ring[(i + 1) % 5], color="ink", width=1.6)
    for p in ring:
        b.circle(p, 0.24, color="ink", width=style.VECTOR, fill="white")
        b.label(p, "a", pos="center")
    b.circle(big, 0.42, color="ink", width=style.VECTOR, fill="white")
    b.label(big, "3a", pos="center")
    b.caption = "(b)"
