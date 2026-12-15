"""D3, Chapter 7, fig:lcol-near-triangulation. A near-triangulation with its outer cycle, two precolored vertices
and a chord.

The outer cycle is v1, ..., v7; the inner vertices are a, b, c; the chord is v3 v6. The method: the program checks
from the list of triangles that every inner edge lies on two of them and every edge of the outer cycle on one, that
Euler's formula holds, and that v3 v6 is the only chord.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import NT_FACES, NT_OUTER, chords, dot, near_triangulation, nt_pos  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

POS = nt_pos()
EDGES = near_triangulation(NT_OUTER, NT_FACES)
CHORDS = chords(NT_OUTER, EDGES)
assert [set(e) for e in CHORDS] == [{3, 6}]
CYCLE = [(NT_OUTER[i], NT_OUTER[(i + 1) % 7]) for i in range(7)]
LPOS = {1: "below left", 2: "below right", 3: "right", 4: "above right", 5: "above", 6: "above left", 7: "left"}

ALT = ("A plane graph drawn inside a heptagon with corners v1 to v7, the outer cycle, drawn thick. Three dots a, b, c "
       "lie inside, and all inner faces are triangles. The dots v1 and v2 at the bottom are filled in two colors. The "
       "chord from v3 to v6 is dashed and crosses the inside from right to upper left.")


@figure("d3-lcol-near-triangulation", size=(2.4, 2.3), alt=ALT)
def near(c):
    for u, v in EDGES:
        if {u, v} == {3, 6}:
            edge(c, POS[u], POS[v], width=style.VECTOR * 1.3, dash="dashed")
        elif (u, v) not in CYCLE and (v, u) not in CYCLE:
            edge(c, POS[u], POS[v], color="muted")
    for u, v in CYCLE:
        edge(c, POS[u], POS[v], width=style.VECTOR * 2.0)
    for v, p in POS.items():
        name = f"v_{v}" if isinstance(v, int) else v
        dot(c, p, {1: 1, 2: 2}.get(v), name, pos=LPOS.get(v, "auto"))
