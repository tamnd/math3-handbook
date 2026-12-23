"""D7, Chapter 5, fig:rmvl-stability. The graph K_{4,4} with a triangle at one vertex, the graph after one deletion, and
the seven pairs that are missing to K_{5,5}.

The program checks the numbers 19, 18, 25 and 7, that the first graph has one triangle and no pentagon, and that the
second graph is bipartite with sides of size 5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, has_pentagon, triangles  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

UP = ["y", "v", "a", "b", "c"]
DOWN = ["x", "p", "q", "r", "s"]
E = [(u, w) for u in UP[1:] for w in DOWN[1:]] + [("v", "x"), ("x", "y"), ("v", "y")]
V = UP + DOWN
assert len(E) == 19 and len(triangles(V, E)) == 1 and not has_pentagon(V, E)
E1 = [e for e in E if e != ("v", "y")]
assert len(E1) == 18 and all((u in UP) != (w in UP) for u, w in E1)
HAVE = {frozenset(e) for e in E1}
MISSING = [(u, w) for u in UP for w in DOWN if frozenset((u, w)) not in HAVE]
assert len(MISSING) == 7

ALT = ("Three panels with five dots above and five dots below. Left: the four right dots above are joined to the four "
       "right dots below by thin lines, and a thick triangle joins the first dot below to the first two dots above. "
       "Middle: the horizontal side of the triangle is gone. Right: seven dashed lines are added.")


@figure("d7-rmvl-stability", size=(FULL, 1.6), panels=3, alt=ALT)
def stability(a, b, c):
    at = {v: (0.7 * i, 1.7) for i, v in enumerate(UP)} | {v: (0.7 * i, 0.0) for i, v in enumerate(DOWN)}
    for k, e in ((a, E), (b, E1), (c, E1)):
        for u, w in e:
            tri = k is a and {u, w} <= {"v", "x", "y"}
            k.segment(at[u], at[w], color="accent" if tri else "ink", width=1.8 if tri else style.CONSTR)
    for u, w in MISSING:
        c.segment(at[u], at[w], color="accent", width=style.VECTOR, dash="dashed")
    for k in (a, b, c):
        for v in V:
            k.point(at[v], r=R)
