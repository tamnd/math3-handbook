"""D3, Chapter 5, fig:vcol-deletion-contraction. P(C4) = P(C4 - e) - P(C4 / e).

Panel (a): the 4-cycle with the edge e = uv. Panel (b): C4 - e, the path P4, with k (k - 1)^3 colorings. Panel (c):
C4 / e, where u and v become one vertex, the triangle K3, with k (k - 1)(k - 2) colorings. The method: the program
counts the proper colorings of the three graphs with k colors, k = 0..6, by trying all of them, and checks the three
formulas and the identity (k - 1)^4 + (k - 1) = k (k - 1)^3 - k (k - 1)(k - 2).
"""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

C4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
E = (0, 1)
P4 = [f for f in C4 if f != E]
K3 = [(0, 2), (2, 3), (3, 0)]       # 1 merged into 0


def count(n, edges, k):
    return sum(all(c[u] != c[v] for u, v in edges) for c in itertools.product(range(k), repeat=n))


TRI = [(0, 1), (1, 2), (2, 0)]
for k in range(7):
    assert count(4, P4, k) == k * (k - 1) ** 3 and count(3, TRI, k) == k * (k - 1) * (k - 2)
    assert count(4, C4, k) == count(4, P4, k) - count(3, TRI, k) == (k - 1) ** 4 + (k - 1)

POS = {0: (0.0, 1.0), 1: (1.0, 1.0), 2: (1.0, 0.0), 3: (0.0, 0.0)}
MERGED = {0: (0.5, 1.0), 2: (1.0, 0.0), 3: (0.0, 0.0)}

ALT = ("Three small graphs. (a) A square whose top edge e, from u to v, is thick and colored. (b) The square with "
       "the top edge removed and drawn dashed: a path of four vertices. (c) The top two vertices merged into one: a "
       "triangle.")


@figure("d3-vcol-deletion-contraction", size=(FULL, 1.5), panels=3, alt=ALT)
def deletion_contraction(a, b, c):
    for u, v in C4:
        if (u, v) == E:
            edge(a, POS[u], POS[v], color="accent", width=style.CURVE + 0.3)
            edge(b, POS[u], POS[v], color="muted", width=style.CTRL, dash="dashed")
        else:
            edge(a, POS[u], POS[v])
            edge(b, POS[u], POS[v])
    for u, v in K3:
        edge(c, MERGED[u], MERGED[v])
    for p, name in ((a, "u"), (b, "u")):
        p.label(POS[0], name, pos="above left", gap=6)
        p.label(POS[1], "v", pos="above right", gap=6)
    a.label(((POS[0][0] + POS[1][0]) / 2, 1.0), "e", pos="above", gap=4)
    for v, q in POS.items():
        a.point(q, r=2.4)
        b.point(q, r=2.4)
    for v, q in MERGED.items():
        c.point(q, r=2.4)
    c.label(MERGED[0], "uv", pos="above", gap=6)
    a.caption = r"$C_4$"
    b.caption = r"$C_4 - e$: $k(k-1)^3$"
    c.caption = r"$C_4 / e$: $k(k-1)(k-2)$"
