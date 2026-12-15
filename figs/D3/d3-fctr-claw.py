"""D3, Chapter 3, fig:fctr-claw. The claw K_{1,3}, and a claw-free graph with a perfect matching.

The claw-free graph is the 8-cycle 0 ... 7 with the chords 02, 24, 46 and 60. The method: the program checks by
brute force that the right graph has no induced claw, that it is connected with 8 vertices, and that the thick edges
form a perfect matching; it also checks that the claw has no perfect matching.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, components, edge, is_matching, nu, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

CLAW = [("s", "a"), ("s", "b"), ("s", "c")]
EDGES = [(i, (i + 1) % 8) for i in range(8)] + [(0, 2), (2, 4), (4, 6), (6, 0)]
ADJ = adjacency(8, EDGES)


def has_claw(adj):
    return any(all(y not in adj[x] for x, y in combinations(t, 2)) for v in adj for t in combinations(adj[v], 3))


assert has_claw(adjacency(["s", "a", "b", "c"], CLAW)) and nu(adjacency(["s", "a", "b", "c"], CLAW)) == 1
assert not has_claw(ADJ) and len(components(ADJ)) == 1
M = [(1, 2), (3, 4), (5, 6), (7, 0)]
assert is_matching(ADJ, M) and len(M) == 4

CPOS = {"s": (-2.6, 0.0), "a": (-2.6, 0.8), "b": (-3.29, -0.4), "c": (-1.91, -0.4)}
POS = dict(enumerate(ring(8, 1.0)))

ALT = ("Left: the claw, a dot s joined to three dots a, b, c that are not joined to each other. Right: eight dots on a "
       "circle forming an 8-cycle, with four chords that make triangles on alternate sides. Four thick lines on the "
       "cycle form a perfect matching.")


@figure("d3-fctr-claw", size=(WIDE * 0.6, 1.8), alt=ALT)
def claw(c):
    for u, v in CLAW:
        edge(c, CPOS[u], CPOS[v], width=style.CURVE)
    for v, p in CPOS.items():
        c.point(p, v, pos="right" if v == "s" else "auto", r=2.4)
    for u, v in EDGES:
        thick = (u, v) in M or (v, u) in M
        edge(c, POS[u], POS[v], color="accent" if thick else "muted",
             width=style.CURVE * 1.8 if thick else style.VECTOR)
    for v, p in POS.items():
        c.point(p, str(v), pos="auto", r=2.4)
