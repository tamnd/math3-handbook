"""D3, Chapter 9, fig:dig-redei. The insertion step in the proof of Rédei's theorem.

The path v1 -> v2 -> v3 -> v4 -> v5 runs along the bottom, and the new vertex v sits above. The arcs at v: v1 -> v,
v2 -> v, v -> v3, v4 -> v, v -> v5. The method: the program finds the least i with v -> v_i, as in the proof, checks
that it is 3, and checks that the new list v1, v2, v, v3, v4, v5 is a directed path.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

PATH = [1, 2, 3, 4, 5]
VARCS = {1: "in", 2: "in", 3: "out", 4: "in", 5: "out"}
ARCS = [(i, i + 1) for i in range(1, 5)] + [(i, "v") if d == "in" else ("v", i) for i, d in VARCS.items()]
i = min(j for j in PATH if VARCS[j] == "out")
assert i == 3 and VARCS[i - 1] == "in"
NEW = PATH[:i - 1] + ["v"] + PATH[i - 1:]
assert all((NEW[k], NEW[k + 1]) in ARCS for k in range(len(NEW) - 1))
THICK = {(2, "v"), ("v", 3)}
POS = {j: (0.8 * (j - 1), 0.0) for j in PATH} | {"v": (1.2, 1.0)}

ALT = ("Five dots v1 to v5 in a row with arrows from each to the next. A dot v above the middle has arrows from v1, "
       "v2 and v4 and arrows to v3 and v5. The arrow from v2 to v and the arrow from v to v3 are thick and colored.")


@figure("d3-dig-redei", size=(3.4, 1.5), alt=ALT)
def redei(c):
    for u, w in ARCS:
        thick = (u, w) in THICK
        arc(c, POS[u], POS[w], color="series1" if thick else "ink", width=style.CURVE * 1.4 if thick else style.VECTOR,
            gap=0.11)
    for j in PATH:
        dot(c, POS[j], label=f"v_{j}", pos="below")
    dot(c, POS["v"], 1, "v", pos="above")
