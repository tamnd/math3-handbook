"""D3, Chapter 5, fig:vcol-opening. The Grötzsch graph: no triangle, and still four colors are needed.

The graph is the Mycielski graph of the 5-cycle: the outer cycle v0..v4, the inner copies u0..u4 with u_i joined to
the two cycle neighbours of v_i, and the hub w joined to every u_i. The coloring gives v0..v4 the colors 1, 2, 1, 2,
3, each u_i the color of v_i, and w the color 4. The method: the program checks that the coloring is proper, that the
graph has no triangle, and, by trying all 3^11 colorings, that three colors do not suffice.
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "D1"))
from d3kit import ring  # noqa: E402
from d1color import adjacency, proper, vertex  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

N = 5
EDGES = [(i, (i + 1) % N) for i in range(N)]
EDGES += [(N + i, (i + 1) % N) for i in range(N)] + [(N + i, (i - 1) % N) for i in range(N)]
EDGES += [(N + i, 2 * N) for i in range(N)]
ADJ = adjacency(range(2 * N + 1), EDGES)
COL = {i: [1, 2, 1, 2, 3][i] for i in range(N)}
COL.update({N + i: COL[i] for i in range(N)})
COL[2 * N] = 4
assert len(EDGES) == 20 and proper(EDGES, COL)
assert not any(ADJ[u] & ADJ[v] for u, v in EDGES)          # no triangle
assert not any(proper(EDGES, dict(enumerate(c))) for c in itertools.product((1, 2, 3), repeat=2 * N + 1))

POS = dict(enumerate(ring(N, 1.25) + ring(N, 0.62)))
POS[2 * N] = (0.0, 0.0)

ALT = ("An outer pentagon of five disks colored 1, 2, 1, 2, 3, an inner ring of five disks with the same colors, each "
       "joined to the two outer neighbours of its partner, and a centre disk of color 4 joined to the inner five.")


@figure("d3-vcol-opening", size=(2.4, 2.4), alt=ALT)
def opening(c):
    for u, v in EDGES:
        c.segment(POS[u], POS[v], width=style.VECTOR)
    for v, p in POS.items():
        vertex(c, p, COL[v], r=0.15)
