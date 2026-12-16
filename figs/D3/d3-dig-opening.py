"""D3, Chapter 9, fig:dig-opening. A round robin of five teams a, b, c, d, e as a tournament.

The arcs: a beats b, c, d; b beats c, e; c beats d, e; d beats b, e; e beats a. The method: the program checks that
this is a tournament, that the scores are 3, 2, 2, 2, 1, that a is a king (it reaches e along a -> b -> e) and that
e wins one game only.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, is_tournament, kings, ring, scores  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

V = "abcde"
ARCS = [("a", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "e"), ("c", "d"), ("c", "e"), ("d", "b"), ("d", "e"),
        ("e", "a")]
assert is_tournament(ARCS, V)
S = scores(ARCS, V)
assert S == {"a": 3, "b": 2, "c": 2, "d": 2, "e": 1}
assert "a" in kings(ARCS, V)
POS = dict(zip(V, ring(5, 1.0, start=90.0)))

ALT = ("Five dots a to e on a regular pentagon, with a on top, and an arrow between every two of them. The three "
       "arrows out of a are drawn in color. The dot e has only one arrow out, to a.")


@figure("d3-dig-opening", size=(2.4, 2.3), alt=ALT)
def opening(c):
    for u, v in ARCS:
        col = "series1" if u == "a" else "ink"
        arc(c, POS[u], POS[v], color=col, gap=0.12, width=style.CURVE if u == "a" else style.VECTOR)
    for i, v in enumerate(V):
        dot(c, POS[v], 1 if v == "a" else None, v, pos=90.0 + 72.0 * i)
