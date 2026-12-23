"""D7, Chapter 5, fig:rmvl-opening. The 36 triples (x, x + a, x + 2a) modulo 9 with a in {1, 2, 4, 5}.

The program checks that no 6 points contain 3 of the triples and that each edge of the graph is in one triangle.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, graph_of, system, triangles  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

A = (1, 2, 4, 5)
S = system(9, A)
V, E = graph_of(S)
assert len(V) == 27 and len(S) == 36 and len(E) == 108
assert all(len(set(a) | set(b) | set(c)) > 6 for a, b, c in combinations(S, 3))
assert sorted(triangles(V, E)) == sorted(tuple(sorted(t)) for t in S)

COLOR = {1: "accent", 2: "ink", 4: "series1", 5: "series2"}
ALT = ("Three columns with nine dots each, numbered 0 to 8 from the bottom. Broken lines go from the first column over "
       "the second to the third. Four thick ones start at 0 and reach 1, 2, 4, 5 in the second column and 2, 4, 8, 1 "
       "in the third. The other 32 are thin.")


@figure("d7-rmvl-opening", size=(0.8 * FULL, 2.9), alt=ALT)
def opening(c):
    def at(p):
        return 2.3 * p[0], 0.4 * p[1]
    for t in S:
        if t[0][1]:
            c.path([at(p) for p in t], color="light", width=style.CTRL)
    for (x, y, z), a in zip(S[:4], A):
        c.path([at(x), at(y), at(z)], color=COLOR[a], width=1.6)
    for p in V:
        c.point(at(p), str(p[1]), pos=("left", "above", "right")[p[0]], r=1.8, size="scriptsize", halo=p[0] == 1)
    for i, name in enumerate(("x", "x+a", "x+2a")):
        c.label((2.3 * i, -0.45), name, pos="center")
