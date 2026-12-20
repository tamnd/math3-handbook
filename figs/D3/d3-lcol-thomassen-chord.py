"""D3, Chapter 7, fig:lcol-thomassen-chord. The first case of the proof of Thomassen's theorem: a chord splits the
near-triangulation in two.

The graph is that of fig:lcol-near-triangulation, with the chord v3 v6. G1 is bounded by v1 v2 v3 v6 v7 and contains
a; G2 is bounded by v3 v4 v5 v6 and contains b and c. The lists: v1 = {1}, v2 = {2}, the other outer vertices have
lists of size 3 and the inner ones lists of size 5. The method: the program checks that each part is a
near-triangulation, colors G1 from the lists by search with v1, v2 fixed, then colors G2 with v3 and v6 fixed to the
colors from G1, and checks that the union is a proper coloring of the whole graph from the lists.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402
from lcolkit import NT_FACES, NT_OUTER, dot, list_coloring, near_triangulation, nt_pos, proper_list  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS = nt_pos()
EDGES = near_triangulation(NT_OUTER, NT_FACES)
F1 = [f for f in NT_FACES if "a" in f]
F2 = [f for f in NT_FACES if "a" not in f]
E1 = near_triangulation([1, 2, 3, 6, 7], F1)
E2 = near_triangulation([3, 4, 5, 6], F2)
assert {v for e in E1 for v in e} & {v for e in E2 for v in e} == {3, 6}
L = {1: (1,), 2: (2,), 3: (1, 2, 3), 4: (1, 3, 4), 5: (2, 3, 4), 6: (1, 2, 4), 7: (1, 2, 3),
     "a": (1, 2, 3, 4, 5), "b": (1, 2, 3, 4, 5), "c": (1, 2, 3, 4, 5)}
V1 = {v for e in E1 for v in e}
C1 = list_coloring(E1, {v: L[v] for v in V1})
V2 = {v for e in E2 for v in e}
C2 = list_coloring(E2, {v: (C1[v],) if v in (3, 6) else L[v] for v in V2})
assert C1 is not None and C2 is not None and C1[3] != C1[6]
COL = C1 | C2
assert proper_list(EDGES, L, COL)
LPOS = {1: "below left", 2: "below right", 3: "right", 4: "above right", 5: "above", 6: "above left", 7: "left",
        "c": "above left"}

ALT = ("Two panels with the near-triangulation of the previous figure. (a) The part below the chord from v3 to v6, "
       "with the outer cycle v1, v2, v3, v6, v7 drawn thick, the dot a inside, and v1, v2 filled; the part above "
       "is grey. (b) The part above the chord, with the outer cycle v3, v4, v5, v6 drawn thick and b, c inside; "
       "v3 and v6 are now filled with the colors they got in (a), and the part below is grey.")


def name(v):
    return f"v_{v}" if isinstance(v, int) else v


@figure("d3-lcol-thomassen-chord", size=(WIDE, 2.25), panels=2, alt=ALT)
def split(a, b):
    for c, mine, cyc, pre in ((a, E1, [1, 2, 3, 6, 7], (1, 2)), (b, E2, [3, 4, 5, 6], (3, 6))):
        ring = {frozenset((cyc[i], cyc[(i + 1) % len(cyc)])) for i in range(len(cyc))}
        for e in EDGES:
            if e not in mine:
                edge(c, POS[e[0]], POS[e[1]], color="light")
            elif frozenset(e) in ring:
                edge(c, POS[e[0]], POS[e[1]], width=style.VECTOR * 2.0)
            else:
                edge(c, POS[e[0]], POS[e[1]], color="muted")
        vs = {v for e in mine for v in e}
        for v, p in POS.items():
            if v in vs:
                dot(c, p, COL[v] if v in pre else None, name(v), pos=LPOS.get(v, "auto"))
            else:
                dot(c, p, hollow=True, r=2.0)
    a.caption = r"first $G_1$, from $v_1$ and $v_2$"
    b.caption = r"then $G_2$, from $v_3$ and $v_6$"
