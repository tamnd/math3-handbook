"""D7, Chapter 5, fig:rmvl-critical. The Turan graph T_2(10) with one more edge uv and a pentagon through this edge.

The program checks the number of edges and that the five vertices form a cycle that uses uv.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, nbrs  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

UP = [("a", i) for i in range(5)]
DOWN = [("b", i) for i in range(5)]
U, W = ("a", 1), ("a", 3)
E = [(p, q) for p in UP for q in DOWN] + [(U, W)]
NB = nbrs(UP + DOWN, E)
CYCLE = [U, ("b", 1), ("a", 2), ("b", 3), W]
assert len(E) == 26 and all(CYCLE[(i + 1) % 5] in NB[CYCLE[i]] for i in range(5))
ALT = ("Five dots above and five dots below, all joined by thin lines. A thick arc joins the second and the fourth dot "
       "above, labeled u and v. A thick path goes from u down, up to the third dot above, down again and up to v.")


@figure("d7-rmvl-critical", size=(0.62 * FULL, 2.0), alt=ALT)
def critical(c):
    def at(p):
        return 0.85 * p[1], 1.6 if p[0] == "a" else 0.0
    for p, q in E[:-1]:
        c.segment(at(p), at(q), color="muted", width=style.CONSTR)
    for p, q in zip(CYCLE, CYCLE[1:]):
        c.segment(at(p), at(q), color="series1", width=1.8)
    x0, x1, y = at(U)[0], at(W)[0], at(U)[1]
    c.path([(x0 + (x1 - x0) * k / 40, y + 1.6 * (k / 40) * (1 - k / 40)) for k in range(41)], color="accent", width=1.8)
    for p in UP + DOWN:
        c.point(at(p), r=R)
    c.label(at(U), "u", pos="above left")
    c.label(at(W), "v", pos="above right")
