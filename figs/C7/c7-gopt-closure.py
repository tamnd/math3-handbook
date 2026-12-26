"""C7, Chapter 1, fig:gopt-closure. A network with five towns, a closed walk through all of them, and the metric closure.

The program computes all distances, checks the ten numbers of the right picture, and checks by complete search that the
tour P, Q, T, R, S with the cost 15 is a shortest one."""

import math
from itertools import combinations, permutations

from mhb.figlib import FULL, figure

ROAD = {"PQ": 3, "QR": 2, "RS": 4, "PS": 4, "QT": 1}
V = "PQTRS"
D = {(u, v): 0 if u == v else ROAD.get(u + v, ROAD.get(v + u, 99)) for u in V for v in V}
for k in V:
    for u in V:
        for v in V:
            D[u, v] = min(D[u, v], D[u, k] + D[k, v])
CLOSURE = {"PQ": 3, "PR": 5, "PS": 4, "PT": 4, "QR": 2, "QS": 6, "QT": 1, "RS": 4, "RT": 3, "ST": 7}
assert all(D[e[0], e[1]] == d for e, d in CLOSURE.items()) and len(CLOSURE) == 10
length = lambda t: sum(D[a, b] for a, b in zip(t, t[1:] + t[:1]))
assert length(list(V)) == 15 == min(length(["P", *p]) for p in permutations("QTRS"))
WALK = "PQTQRSP"
assert sum(D[a, b] for a, b in zip(WALK, WALK[1:])) == 15
assert all(a + b in ROAD or b + a in ROAD for a, b in zip(WALK, WALK[1:]))

AT = {v: (3 * math.cos(math.radians(162 - 72 * i)), 3 * math.sin(math.radians(162 - 72 * i))) for i, v in enumerate(V)}
POS = {"P": "left", "Q": "above", "T": "right", "R": "below right", "S": "below left"}
ALT = ("Two pictures of the towns P, Q, T, R and S on the corners of a regular pentagon. Left: the roads PQ 3, QR 2, "
       "RS 4, PS 4 and QT 1. Small arrows beside the roads run from P to Q, from Q to T and back to Q, from Q to R, "
       "from R to S and from S to P. Right: all ten edges with the distances PQ 3, PR 5, PS 4, PT 4, QR 2, QS 6, QT 1, "
       "RS 4, RT 3 and ST 7. The outer edges PQ, QT, TR, RS and SP are thick.")


def tag(c, u, v, d):
    m = ((AT[u][0] + AT[v][0]) / 2, (AT[u][1] + AT[v][1]) / 2)
    c.circle(m, 0.27, color="white", fill="white", width=0.3)
    c.label(m, str(d), pos="center", size="footnotesize")


@figure("c7-gopt-closure", size=(FULL, 2.4), panels=2, alt=ALT)
def closure(a, b):
    for e, d in ROAD.items():
        a.segment(AT[e[0]], AT[e[1]], width=0.9)
        tag(a, e[0], e[1], d)
    for u, v in zip(WALK, WALK[1:]):
        (x0, y0), (x1, y1) = AT[u], AT[v]
        n = math.hypot(x1 - x0, y1 - y0)
        ox, oy = -(y1 - y0) / n * 0.36, (x1 - x0) / n * 0.36
        s, t = {"TQ": (0.12, 0.66), "QR": (0.34, 0.84)}.get(u + v, (0.2, 0.8))
        a.arrow((x0 + s * (x1 - x0) + ox, y0 + s * (y1 - y0) + oy), (x0 + t * (x1 - x0) + ox, y0 + t * (y1 - y0) + oy),
                color="accent", width=0.8)
    for u, v in combinations(V, 2):
        outer = (V.index(v) - V.index(u)) % 5 in (1, 4)
        b.segment(AT[u], AT[v], color="accent" if outer else "muted", width=1.8 if outer else 0.6)
    for u, v in combinations(V, 2):
        tag(b, u, v, D[u, v])
    for c in (a, b):
        for v in V:
            c.point(AT[v], v, pos=POS[v], r=2.2)
