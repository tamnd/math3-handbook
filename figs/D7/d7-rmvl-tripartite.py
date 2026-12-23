"""D7, Chapter 5, fig:rmvl-tripartite. The graph of the triples (x, x + a, x + 2a) modulo 3 with a in {0, 1}.

The program checks that the graph has 18 edges and exactly the 6 triples as triangles.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, graph_of, system, triangles  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

S = system(3, (0, 1))
V, E = graph_of(S)
assert len(V) == 9 and len(S) == 6 and len(E) == 18
assert sorted(triangles(V, E)) == sorted(tuple(sorted(t)) for t in S)

ALT = ("Three groups of three dots on the sides of a large triangle: X at the left, Y at the right, Z at the bottom, "
       "each numbered 0, 1, 2. Six shaded triangles have one corner in each group. Each dot is in two of them.")


def at(p):
    a = math.radians((150, 30, 270)[p[0]])
    t = (p[1] - 1) * 0.62
    return 1.5 * math.cos(a) - t * math.sin(a), 1.5 * math.sin(a) + t * math.cos(a)


@figure("d7-rmvl-tripartite", size=(0.62 * FULL, 2.7), alt=ALT)
def tripartite(c):
    for i, t in enumerate(S):
        c.region([at(p) for p in t], color="series2" if i % 2 else "series1", k=0.8)
    for i, t in enumerate(S):
        c.path([at(p) for p in t], color="series2" if i % 2 else "series1", width=style.CURVE, closed=True)
    for p in V:
        c.point(at(p), str(p[1]), pos=(150, 30, 270)[p[0]], r=R)
    for i, name in enumerate("XYZ"):
        a = math.radians((150, 30, 270)[i])
        c.label((2.08 * math.cos(a), 2.08 * math.sin(a)), name, pos="center", size="large")
