"""D3, Chapter 9, fig:dig-king. A king of a tournament on six vertices and its paths of length at most 2.

v beats a, b, c; d and e beat v; a -> d and b -> e. The other arcs: a -> b, b -> c, c -> a, c -> d, c -> e, d -> b,
d -> e, e -> a. The method: the program checks that this is a tournament, that v has the largest score 3, that v is a
king, and that the dashed paths v -> a -> d and v -> b -> e use arcs of the tournament.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, is_tournament, kings, scores  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

V = ["v", "a", "b", "c", "d", "e"]
THICK = [("v", "a"), ("v", "b"), ("v", "c")]
DASHED = [("a", "d"), ("b", "e")]
OTHER = [("d", "v"), ("e", "v"), ("a", "b"), ("b", "c"), ("c", "a"), ("c", "d"), ("c", "e"), ("d", "b"), ("d", "e"),
         ("e", "a")]
ARCS = THICK + DASHED + OTHER
assert is_tournament(ARCS, V)
S = scores(ARCS, V)
assert S["v"] == 3 == max(S.values()) and "v" in kings(ARCS, V)
POS = {"v": (0.0, 0.0), "a": (1.0, 1.0), "b": (1.5, 0.0), "c": (1.0, -1.0), "d": (2.5, 0.9), "e": (2.5, -0.7)}

ALT = ("Six dots. The dot v on the left has thick colored arrows to a, b and c in a column to its right. Dashed "
       "colored arrows go from a to d and from b to e, two dots further right. Thin arrows join the other pairs, "
       "among them arrows from d and from e back to v.")


@figure("d3-dig-king", size=(3.0, 2.2), alt=ALT)
def king(c):
    for u, w in OTHER:
        arc(c, POS[u], POS[w], gap=0.11, color="muted")
    for u, w in THICK:
        arc(c, POS[u], POS[w], color="series1", width=style.CURVE * 1.4, gap=0.11)
    for u, w in DASHED:
        arc(c, POS[u], POS[w], color="series1", width=style.CURVE, gap=0.11, dash="dashed")
    for x, p in POS.items():
        dot(c, p, 1 if x == "v" else None, x, pos={"v": "left", "a": "above", "b": "below", "c": "below",
                                                   "d": "above", "e": "right"}[x])
