"""D7, Chapter 1, fig:tstb-stability. A graph on 12 vertices with no K_4 near the Turán graph T_3(12).

The graph is the complete 3-partite graph with parts of 5, 4 and 3 vertices, with two more edges inside parts and
without seven edges between parts. The program checks that it has no K_4 and that the counts of the proof of
thm:tstb-stability are right: with e(G) = 48 - t, e(H) = 48 - s and i inner edges, i + s <= t, and t - s + i pairs are
missing.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, capsule, has_clique, row  # noqa: E402

from mhb.figlib import figure, style, tint  # noqa: E402

SIZES = {"a": 5, "b": 4, "c": 3}
V = [(p, i) for p, k in SIZES.items() for i in range(k)]
INNER = [(("a", 1), ("a", 2)), (("b", 1), ("b", 2))]
MISSING = [(("a", 1), ("c", 0)), (("a", 2), ("c", 1)), (("a", 2), ("c", 2)), (("a", 2), ("b", 1)),
           (("b", 1), ("c", 0)), (("b", 1), ("c", 1)), (("b", 2), ("c", 2))]
FULL_H = [(u, v) for u, v in combinations(V, 2) if u[0] != v[0]]
assert all(e in FULL_H for e in MISSING)
THIN = [e for e in FULL_H if e not in MISSING]
EDGES = THIN + INNER
TURAN = 4 * 4 * 3
T, S, I = TURAN - len(EDGES), TURAN - len(FULL_H), len(INNER)
assert (len(V), TURAN, len(FULL_H), len(EDGES), T, S, I, len(MISSING)) == (12, 48, 47, 42, 6, 1, 2, 7)
assert I + S <= T and T - S + I == len(MISSING) and not has_clique(V, EDGES, 4)

POS = dict(zip(V[:5], row((0.0, 1.15), 5, 0.42)))
POS.update(zip(V[5:9], row((-1.15, -0.55), 4, 0.42, 120)))
POS.update(zip(V[9:], row((1.15, -0.55), 3, 0.42, 60)))
ENDS = [(V[0], V[4]), (V[5], V[8]), (V[9], V[11])]

ALT = ("Three shaded sets with five dots at the top, four at the lower left and three at the lower right, and thin "
       "lines between the sets. One thick colored line is inside the top set and one inside the left set. Seven "
       "dashed lines between the sets show missing pairs.")


@figure("d7-tstb-stability", size=(3.2, 2.7), alt=ALT)
def stability(c):
    for p, q in ENDS:
        c.region(capsule(POS[p], POS[q], 0.26), color="series1", k=0.82)
    for u, v in THIN:
        c.segment(POS[u], POS[v], color="light", width=style.CTRL)
    for u, v in MISSING:
        c.segment(POS[u], POS[v], color="series2", width=1.0, dash="dashed")
    for u, v in INNER:
        c.segment(POS[u], POS[v], color="series1", width=2.2)
    for v in V:
        c.point(POS[v], r=R)
