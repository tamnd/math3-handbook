"""D3, Chapter 8, fig:tur-symmetrization. One step of Zykov symmetrization: the vertex u becomes a copy of v.

The vertices v and u are not adjacent, and deg u = 1 < 3 = deg v. In panel (b) u loses its edge to d and gains the
edges to the three neighbours a, b, c of v. The method: the program checks that both graphs have no triangle, that u
and v have the same neighbours in (b), and that the edge count grows by deg v - deg u = 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from turkit import dot, edge, has_clique, nbrs  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS = {"v": (0.0, 0.6), "a": (1.0, 1.2), "b": (1.0, 0.6), "c": (1.0, 0.0), "u": (2.0, 0.6), "d": (2.0, 1.55)}
KEEP = [("v", "a"), ("v", "b"), ("v", "c"), ("d", "a"), ("d", "b")]
OLD, NEW = [("u", "d")], [("u", "a"), ("u", "b"), ("u", "c")]
G, H = KEEP + OLD, KEEP + NEW
assert not has_clique(POS, G, 3) and not has_clique(POS, H, 3)
assert nbrs(H)["u"] == nbrs(H)["v"] and len(H) - len(G) == 3 - 1

ALT = ("Two panels with six dots. (a) A dot v at the left is joined to three dots a, b, c in a middle column; a dot u "
       "at the right is joined only to a dot d above it, and d is joined to a and b. (b) The edge from u to d is "
       "drawn dashed and grey, and u is now joined to a, b and c by colored edges, like v.")


@figure("d3-tur-symmetrization", size=(WIDE * 0.85, 1.9), panels=2, alt=ALT)
def symmetrization(a, b):
    for c, extra in ((a, OLD), (b, NEW)):
        for p, q in KEEP:
            edge(c, POS[p], POS[q])
        for p, q in extra:
            edge(c, POS[p], POS[q], color="series1" if c is b else "ink", width=style.VECTOR * (1.8 if c is b else 1))
        if c is b:
            edge(c, POS["u"], POS["d"], color="light", dash="dashed")
        for w, p in POS.items():
            lp = {"v": "left", "u": "right", "d": "right", "c": "left"}.get(w, "above left")
            dot(c, p, 1 if w in "uv" else None, w, pos=lp)
    a.caption = r"$G$, with $\deg u < \deg v$"
    b.caption = r"$u$ made a copy of $v$"
