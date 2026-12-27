"""C7, Chapter 5, fig:wmat-triangles. Two triangles: the solution with halves, and the moat.

The edges in a triangle cost 1, and the edges between the triangles cost 10. The program checks the sums at the vertices
and the cost 3 of the solution with halves, and that the radii 1/2 with a moat of the width 9 prove the cost 12 of the best
matching. The picture is not to scale."""

from fractions import Fraction as Q
from itertools import combinations
from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure, tint

S = "abc"
COST = {p: 1 if (p[0] in S) == (p[1] in S) else 10 for p in combinations("abcdef", 2)}
X = {p: Q(1, 2) if k == 1 else 0 for p, k in COST.items()}
assert all(sum(x for p, x in X.items() if v in p) == 1 for v in "abcdef") and sum(COST[p] * x for p, x in X.items()) == 3
Y, MOAT = Q(1, 2), 9
assert all(2 * Y + (MOAT if (p[0] in S) != (p[1] in S) else 0) <= k for p, k in COST.items())
M = [("a", "b"), ("c", "d"), ("e", "f")]
assert sum(COST[p] for p in M) == 12 == 6 * Y + MOAT

ALT = ("Two panels with the triangles a, b, c and d, e, f. Left: the six edges of the triangles are solid, with the number 1/2 at "
       "ab and at ef, and the nine edges between the triangles are dotted. Right: around each vertex there is a gray disk, and the "
       "disks of a triangle touch. A light ring with a dashed border surrounds the three disks of a, b and c. The edges ab, cd and "
       "ef are thick, and cd crosses the ring.")
H = 3 ** 0.5 / 2
AT = {"a": (0, 0.5), "b": (0, -0.5), "c": (H, 0), "d": (4.4, 0), "e": (4.4 + H, 0.5), "f": (4.4 + H, -0.5)}
POS = ({"a": "above", "b": "below", "c": "left", "d": "right", "e": "above", "f": "below"},
       {"a": "left", "b": "left", "c": "below", "d": "below", "e": "right", "f": "right"})


def outline(points, r):
    """The parts of the circles with radius r around the points that are the border of their union."""
    n = 720
    for i, p in enumerate(points):
        ring = [(p[0] + r * cos(2 * pi * k / n), p[1] + r * sin(2 * pi * k / n)) for k in range(n)]
        out = [all(hypot(x - q[0], y - q[1]) >= r - 1e-9 for j, q in enumerate(points) if j != i) for x, y in ring]
        starts = [k for k in range(n) if out[k] and not out[k - 1]]
        for k in starts:
            piece = []
            while out[k % n]:
                piece.append(ring[k % n])
                k += 1
            yield piece


@figure("c7-wmat-triangles", size=(FULL, 1.55), panels=2, alt=ALT)
def triangles(a, b):
    for p, k in COST.items():
        if k == 10:
            a.segment(AT[p[0]], AT[p[1]], color="muted", width=0.5, dash="dotted")
    for p, x in X.items():
        if x:
            u, v = AT[p[0]], AT[p[1]]
            a.segment(u, v, color="accent", width=1.4)
    for x in (-0.27, 4.4 + H + 0.27):
        a.label((x, 0), r"\frac12", pos="center", size="scriptsize")
    pts, w = [AT[v] for v in S], 0.7
    for p in pts:
        b.circle(p, 0.5 + w, color=None, fill=tint("accent", 0.88))
    for piece in outline(pts, 0.5 + w):
        b.path(piece, color="accent", width=0.8, dash="dashed")
    for p in AT.values():
        b.circle(p, 0.5, color="muted", fill=tint("muted", 0.7), width=0.4)
    for p in M:
        b.segment(AT[p[0]], AT[p[1]], color="accent", width=2.0)
    b.label((-0.85, 0), "9", pos="center", size="footnotesize")
    for c, place in zip((a, b), POS):
        c.view(-1.35, 5.9, -1.75, 1.75)
        for v, p in AT.items():
            c.point(p, v, pos=place[v], r=2, size="footnotesize")
    a.caption = "halves, cost 3"
    b.caption = "a moat, cost 12"
