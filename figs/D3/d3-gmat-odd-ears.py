"""D3, Chapter 2, fig:gmat-odd-ears. An odd ear decomposition of a factor-critical graph.

P0 is the vertex w. P1 = w x y w and P3 = w s t w are closed ears, P2 = x p q y and P4 = q s are open ears. The
method: the program checks that each ear has an odd number of edges, that its inner vertices are new and its ends
old, and that the graph is factor-critical, by brute force over the matchings of G - v for each v.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, edge, factor_critical  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

EARS = [["w", "x", "y", "w"], ["x", "p", "q", "y"], ["w", "s", "t", "w"], ["q", "s"]]
seen = {"w"}
for ear in EARS:
    assert (len(ear) - 1) % 2 == 1 and ear[0] in seen and ear[-1] in seen
    assert all(v not in seen for v in ear[1:-1])
    seen |= set(ear)
EDGES = [(e[i], e[i + 1]) for e in EARS for i in range(len(e) - 1)]
ADJ = adjacency(sorted(seen), EDGES)
assert factor_critical(ADJ) and len(seen) == 7

POS = {"w": (0.0, 0.0), "x": (-0.7, 0.75), "y": (0.7, 0.75), "p": (-0.7, 1.55), "q": (0.7, 1.55),
       "s": (1.35, 0.15), "t": (0.75, -0.55)}
LPOS = [(0.0, 0.5), (0.0, 1.75), (0.7, -0.05), (1.25, 0.95)]
COLOR = ["series1", "series2", "series3", "series4"]

ALT = ("Seven dots. The dot w at the bottom center. A triangle w, x, y is drawn in the first color. A path x, p, q, "
       "y of three lines in the second color sits above it. A triangle w, s, t in the third color lies to the right. "
       "A single line q, s in the fourth color closes the drawing.")


@figure("d3-gmat-odd-ears", size=(WIDE * 0.45, 2.0), alt=ALT)
def odd_ears(c):
    for i, ear in enumerate(EARS):
        for j in range(len(ear) - 1):
            edge(c, POS[ear[j]], POS[ear[j + 1]], color=COLOR[i], width=style.CURVE)
        c.label(LPOS[i], f"P_{i + 1}", pos="center", color=COLOR[i])
    for v, p in POS.items():
        c.point(p, v, pos="below" if v in "wt" else "auto", r=2.4)
