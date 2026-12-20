"""D3, Chapter 12, fig:kur-fragments. Fragments with respect to a hexagon, and when they overlap.

The hexagon C has the vertices v_0, ..., v_5 at the angles 90 + 60k degrees. (a) B_1 is the chord v_0 v_3, B_2 the
chord v_1 v_5 (drawn outside C, around v_0), and B_3 a vertex w inside C joined to v_3, v_4, v_5. (b) The three long
diagonals v_0 v_3, v_1 v_4, v_2 v_5, bent a little so that each two cross at their own point. The method: the program
applies the definition of overlap (three common attachments, or attachments that alternate around C) and checks the
caption: in (a) only B_1 and B_2 overlap, in (b) every two diagonals overlap, and the graph of (b) is K_{3,3}, with
the even and the odd vertices as its parts.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, ring  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def between(a, b, x, n=6):
    """True when x lies strictly inside the arc of C from a to b, counterclockwise."""
    return 0 < (x - a) % n < (b - a) % n


def overlap(s, t, n=6):
    if len(set(s) & set(t)) >= 3:
        return True
    for a, b in combinations(s, 2):
        inside = any(between(a, b, x, n) for x in t if x not in (a, b))
        outside = any(between(b, a, x, n) for x in t if x not in (a, b))
        if inside and outside:
            return True
    return False


B = {1: (0, 3), 2: (1, 5), 3: (3, 4, 5)}
assert overlap(B[1], B[2]) and not overlap(B[1], B[3]) and not overlap(B[2], B[3])
DIAG = [(0, 3), (1, 4), (2, 5)]
assert all(overlap(s, t) for s, t in combinations(DIAG, 2))
K = {key((i, (i + 1) % 6)) for i in range(6)} | set(DIAG)
assert len(K) == 9 and all((u + v) % 2 == 1 for u, v in K)

V = ring(6, 1.0)
W = (0.25, -0.45)


def bent(c, p, q, h, **kw):
    """The edge pq as a curve bent by h to the left of the direction p to q."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    cx, cy = mx - h * dy / d, my + h * dx / d
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * cx + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * cy + t * t * q[1]) for t in [i / 30 for i in range(31)]]
    c.path(pts, **kw)
    return (0.25 * p[0] + 0.5 * cx + 0.25 * q[0], 0.25 * p[1] + 0.5 * cy + 0.25 * q[1])


ALT = ("Two hexagons. (a) Inside the hexagon, a diagonal B 1 from the top vertex to the bottom vertex, and a small "
       "star B 3 in the right half: one vertex joined to three hexagon vertices. Outside, a curve B 2 joins the two "
       "neighbours of the top vertex around it. (b) The three long diagonals, slightly bent, cross in pairs at "
       "three points.")


@figure("d3-kur-fragments", size=(4.0, 2.0), panels=2, alt=ALT)
def fragments(a, b):
    S = [dict(color=f"series{i + 1}", width=style.CURVE, dash=style.SERIES_DASH[i]) for i in range(3)]
    for c in (a, b):
        for i in range(6):
            edge(c, V[i], V[(i + 1) % 6], width=style.CURVE)
        c.label((-0.8, -0.85), "C", pos="center")
    edge(a, V[0], V[3], **S[0])
    a.label((0.0, 0.0), "B_1", pos="left", color="series1")
    bent(a, V[1], V[5], 1.4, **S[1])
    a.label((-0.52, 0.95), "B_2", pos="above left", color="series2")
    for v in (3, 4, 5):
        edge(a, W, V[v], **S[2])
    a.point(W, color="series3", r=2.2)
    a.label((0.66, -0.15), "B_3", pos="center", color="series3")
    for i, (u, v) in enumerate(DIAG):
        bent(b, V[u], V[v], 0.35, **S[i])
    for c in (a, b):
        for k, p in enumerate(V):
            c.point(p, f"v_{k}", pos=-62 if c is a and k == 0 else 90 + 60 * k, r=2.2, size="small")
