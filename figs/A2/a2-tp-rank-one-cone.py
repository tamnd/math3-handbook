"""A2, Chapter 11, fig:tp-rank-one-cone. The symmetric 2 by 2 matrices of rank at most 1 form a cone, not a subspace.

A symmetric matrix [[a, b], [b, c]] is the point (u, w, s) = ((a - c)/2, b, (a + c)/2) of space. It has rank at most 1
exactly when ac - b^2 = s^2 - u^2 - w^2 = 0, so the matrices v v^T (a, c >= 0) fill the upper half of the circular cone
s = sqrt(u^2 + w^2). The program checks that P = e1 e1^T and Q = e2 e2^T lie on the cone and that P + Q = I lies inside
it, with det = 1, so the sum of two pure tensors leaves the set of pure tensors.
"""

import math

from mhb.figlib import HALF, figure


def coords(a, b, c):
    return ((a - c) / 2, b, (a + c) / 2)


P, Q = coords(1, 0, 0), coords(0, 0, 1)
S = coords(1, 0, 1)
for u, w, s in (P, Q):
    assert abs(s * s - u * u - w * w) < 1e-12
assert S[2] ** 2 - S[0] ** 2 - S[1] ** 2 == 1          # det I = 1: inside the cone

H, N = 1.25, 36

ALT = ("A circular cone with its tip at the origin, opening upward. Two points P and Q on the surface of the cone, "
       "on opposite sides, and their sum P + Q on the axis of the cone, inside it, at twice the height.")


@figure("a2-tp-rank-one-cone", size=(HALF, 2.3), view=(-60, 18), alt=ALT)
def cone(c):
    ang = [2 * math.pi * k / N for k in range(N + 1)]
    for k in range(N):
        a0, a1 = ang[k], ang[k + 1]
        c.polygon3([(0, 0, 0), (H * math.cos(a0), H * math.sin(a0), H), (H * math.cos(a1), H * math.sin(a1), H)],
                   fill="accent", k=0.85, opacity=0.55, edge=None)
    for k in range(N):
        a0, a1 = ang[k], ang[k + 1]
        c.segment3((H * math.cos(a0), H * math.sin(a0), H), (H * math.cos(a1), H * math.sin(a1), H), color="muted",
                   width=0.4)
    for t in (0, math.pi):
        c.segment3((0, 0, 0), (H * math.cos(t), H * math.sin(t), H), color="muted", width=0.4)
    c.segment3((0, 0, 0), (0, 0, 1.45), color="muted", width=0.4, dash="dashed")
    c.segment3(P, S, color="ink", width=0.4, dash="dashed")
    c.segment3(Q, S, color="ink", width=0.4, dash="dashed")
    c.arrow3((0, 0, 0), P, color="accent", label="P", pos="below right")
    c.arrow3((0, 0, 0), Q, color="accent", label="Q", pos="below left")
    c.arrow3((0, 0, 0), S, color="ink", label="P + Q", pos="right")
    c.point((0, 0, 0), "0", pos="below")
