"""D3, Chapter 3, fig:fctr-every-edge. A perfect matching of the Petersen graph through a given edge xy.

The two other edges at x are removed (dashed). The method: the program checks that the matching is perfect, that it
contains xy and avoids the two dashed edges, and that every edge of the Petersen graph lies in some perfect matching.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, is_matching, key, petersen  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POSL, EDGES = petersen()
ADJ = adjacency(10, EDGES)
PMS = [set(map(key, m)) for m in combinations(EDGES, 5) if is_matching(ADJ, m)]
assert all(any(key(e) in m for m in PMS) for e in EDGES)
X, Y = 0, 5
AVOID = [key((0, 1)), key((0, 4))]
M = {key(e) for e in [(0, 5), (1, 2), (3, 4), (6, 8), (7, 9)]}
assert M in PMS and key((X, Y)) in M and not set(AVOID) & M

ALT = ("The Petersen graph: an outer pentagon, an inner five-pointed star and five spokes. The top dot x and the dot y "
       "below it on the spoke are marked; the spoke xy is drawn thick in the accent color. The two outer lines at x "
       "are dashed. Four more thick lines complete a perfect matching.")


@figure("d3-fctr-every-edge", size=(WIDE * 0.38, 1.9), alt=ALT)
def every_edge(c):
    for e in EDGES:
        k = key(e)
        if k in AVOID:
            edge(c, POSL[e[0]], POSL[e[1]], color="muted", dash="dashed")
        elif k == key((X, Y)):
            edge(c, POSL[e[0]], POSL[e[1]], color="accent", width=style.CURVE * 1.8)
        elif k in M:
            edge(c, POSL[e[0]], POSL[e[1]], width=style.CURVE * 1.8)
        else:
            edge(c, POSL[e[0]], POSL[e[1]], color="muted")
    for v, p in enumerate(POSL):
        c.point(p, {X: "x", Y: "y"}.get(v), pos="above" if v == X else "below right", r=2.4)
