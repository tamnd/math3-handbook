"""D1, Chapter 13, fig:k5-k33. K5 and K3,3, each drawn with a single crossing.

(a) K5: a triangle a, b, c with d inside and e below the side ab; the edge from e to c goes around the outside, and
the edge de must cross ab. (b) K3,3 with the parts u1, u2, u3 and w1, w2, w3: a hexagon u1 w1 u2 w2 u3 w3, one long
diagonal inside, one around the outside, and the third crosses the one inside. The method: the program samples each
edge as a polyline (curved edges as Bezier curves), checks that the drawing has every edge of K5 or K3,3, and counts
the crossing pairs: exactly one in each panel. The crossing is ringed.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d1color import bezier, crossings  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

K5 = {"a": (0.0, 0.0), "b": (2.0, 0.0), "c": (1.0, 1.75), "d": (1.0, 0.62), "e": (1.0, -0.7)}
C5 = {}
for u, v in [("a", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("b", "d"), ("c", "d"), ("e", "a"), ("e", "b"),
             ("e", "d")]:
    C5[(u, v)] = [K5[u], K5[v]]
C5[("e", "c")] = bezier(K5["e"], (-1.55, -0.55), (-0.45, 1.25), 30)[:-1] + bezier((-0.45, 1.25), (0.1, 1.95),
                                                                                    K5["c"], 20)
assert len(C5) == 10 and {frozenset(k) for k in C5} == {frozenset((u, v)) for u in K5 for v in K5 if u < v}
X5 = crossings(C5)
assert X5 == [(("a", "b"), ("e", "d"))] or X5 == [(("e", "d"), ("a", "b"))], X5

R = 0.95
ANG = {"u1": 90, "w1": 30, "u2": -30, "w2": -90, "u3": -150, "w3": 150}
K33 = {k: (R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for k, a in ANG.items()}
C33 = {}
ring = ["u1", "w1", "u2", "w2", "u3", "w3"]
for i in range(6):
    u, v = ring[i], ring[(i + 1) % 6]
    C33[(u, v)] = [K33[u], K33[v]]
C33[("u1", "w2")] = [K33["u1"], K33["w2"]]                       # inside
C33[("u2", "w3")] = [K33["u2"], K33["w3"]]                       # inside, crosses u1 w2
C33[("u3", "w1")] = (bezier(K33["u3"], (-1.2, -1.45), (0.4, -1.45), 30)[:-1]
                     + bezier((0.4, -1.45), (1.75, -1.4), (1.55, -0.1), 25)[:-1]
                     + bezier((1.55, -0.1), (1.45, 0.5), K33["w1"], 20))
assert {frozenset(k) for k in C33} == {frozenset((u, w)) for u in ("u1", "u2", "u3") for w in ("w1", "w2", "w3")}
X33 = crossings(C33)
assert len(X33) == 1 and {frozenset(x) for x in X33[0]} == {frozenset(("u1", "w2")), frozenset(("u2", "w3"))}, X33


def meet(p, q, r, s):
    p, q, r, s = (np.asarray(x, float) for x in (p, q, r, s))
    t = np.linalg.solve(np.array([q - p, r - s]).T, r - p)[0]
    return tuple(p + t * (q - p))


M5 = meet(K5["a"], K5["b"], K5["e"], K5["d"])
M33 = meet(K33["u1"], K33["w2"], K33["u2"], K33["w3"])

ALT = ("Two drawings. (a) Five vertices: a triangle a, b, c, a vertex d inside it joined to a, b, c, and a vertex e "
       "below the side ab joined to a and b, to c by a curve around the left side, and to d by a straight edge "
       "that crosses ab; the crossing is ringed. (b) Six vertices on a hexagon, alternately u and w. Two long "
       "diagonals cross in the middle, ringed, and the third goes around the outside on the right.")


@figure("d1-k5-k33", size=(FULL, 2.1), panels=2, alt=ALT)
def k5_k33(a, b):
    for cv, curves, pos, m in ((a, C5, K5, M5), (b, C33, K33, M33)):
        for pts in curves.values():
            cv.path(pts, width=0.8)
        cv.circle(m, 0.13, color="accent", width=1.2)
        for v, p in pos.items():
            cv.point(p, r=2.0)
    for v, pos in (("a", "below left"), ("b", "below right"), ("c", "above"), ("d", "above"), ("e", "below")):
        a.label(K5[v], v, pos=pos, size="small")
    for v, ang in ANG.items():
        b.label(K33[v], f"{v[0]}_{v[1]}", pos=ang, size="small")
    a.caption = r"$K_5$: one crossing"
    b.caption = r"$K_{3,3}$: one crossing"
