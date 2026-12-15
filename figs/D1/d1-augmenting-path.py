"""D1, Chapter 12, fig:augmenting-path. An augmenting path and the switch along it.

Left: the matching M = {x1y1, x2y3, x3y2} of the graph of mgraph.py, in the accent colour. The path
x4, y1, x1, y2, x3, y4 starts and ends at vertices that M does not cover, and its edges alternate between edges
outside M (dashed, accent) and edges of M. Right: the switch, the symmetric difference of M and the path, a matching
with four edges. The method: the program checks that the path alternates, that its ends are free, and that the
switch is a matching of size |M| + 1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from graphkit import graph_plot, key  # noqa: E402
from mgraph import EDGES, LAB, LPOS, POS, is_matching  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib import style  # noqa: E402

M = [("x1", "y1"), ("x2", "y3"), ("x3", "y2")]
P = ["x4", "y1", "x1", "y2", "x3", "y4"]
PE = [tuple(sorted((P[i], P[i + 1]))) for i in range(len(P) - 1)]
MK = {key(e) for e in M}
assert is_matching(M) and all(e in EDGES for e in PE)
assert [e in MK for e in PE] == [False, True, False, True, False]
assert all(all(v not in e for e in M) for v in (P[0], P[-1]))
NEW = [e for e in M if key(e) not in PE] + [e for e in PE if e not in MK]
assert is_matching(NEW) and len(NEW) == len(M) + 1

ALT = ("Two copies of a graph with two columns of five dots. Left: three coloured edges form a matching, and a path "
       "from x4 to y4 zigzags between the columns, with dashed coloured edges between the solid ones. Right: after "
       "the switch, the dashed edges are solid and the old matching edges of the path are plain, four coloured edges.")


@figure("d1-augmenting-path", size=(WIDE * 0.75, 2.3), panels=2, alt=ALT)
def augmenting(a, b):
    out = [e for e in PE if e not in MK]
    graph_plot(a, POS, [e for e in EDGES if e not in out], labels=LAB, lpos=LPOS, accent=M,
               hollow={P[0], P[-1]})
    for u, v in out:
        a.segment(POS[u], POS[v], color="accent", width=style.CURVE, dash="dashed")
    a.caption = "a matching and an augmenting path"
    graph_plot(b, POS, EDGES, labels=LAB, lpos=LPOS, accent=NEW)
    b.caption = "after the switch"
