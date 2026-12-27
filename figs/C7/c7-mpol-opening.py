"""C7, Chapter 6, fig:mpol-opening. Two triangles with halves, and the odd cut between them.

The program checks the sums at the vertices, the cost 3, the value 0 of the cut, and the cost 12 of the best perfect matching."""

from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import WIDE, figure

NEAR, FAR = ["ab", "ac", "bc", "de", "df", "ef"], ["ad", "be", "cf"]
X = {e: Q(1, 2) for e in NEAR} | {e: Q(0) for e in FAR}
COST = {e: 1 for e in NEAR} | {e: 10 for e in FAR}
assert all(sum(x for e, x in X.items() if v in e) == 1 for v in "abcdef")
assert sum(COST[e] * X[e] for e in X) == 3 and sum(X[e] for e in FAR) == 0
MATCHINGS = [m for m in combinations(X, 3) if len(set("".join(m))) == 6]
assert len(MATCHINGS) == 4 and min(sum(COST[e] for e in m) for m in MATCHINGS) == 12

AT = {"a": (0, 1.2), "b": (0, -1.2), "c": (1.35, 0), "d": (5.4, 1.2), "e": (5.4, -1.2), "f": (4.05, 0)}
POS = {"a": "left", "b": "left", "c": "above right", "d": "right", "e": "right", "f": "above left"}
HALF = {"ab": "left", "ac": "above right", "bc": "below right", "de": "right", "df": "above left", "ef": "below left"}
ALT = ("A triangle a, b, c on the left and a triangle d, e, f on the right with solid edges. Each of these six edges has the label 1/2. "
       "Three dotted edges ad, be and cf join the triangles. A vertical dashed line between the triangles crosses the three dotted "
       "edges.")


@figure("c7-mpol-opening", size=(WIDE, 1.9), alt=ALT)
def opening(c):
    c.view(-0.8, 6.2, -1.75, 1.75)
    for e in FAR:
        c.segment(AT[e[0]], AT[e[1]], color="muted", width=0.9, dash="dotted")
    for e in NEAR:
        p, q = AT[e[0]], AT[e[1]]
        c.segment(p, q, color="accent", width=1.5)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\frac12", pos=HALF[e], size="footnotesize")
    c.segment((2.7, -1.65), (2.7, 1.65), color="ink", width=1.0, dash="dashed")
    for v, p in AT.items():
        c.point(p, v, pos=POS[v], r=2.2)
