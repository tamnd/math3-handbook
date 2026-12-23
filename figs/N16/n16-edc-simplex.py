"""N16, Chapter 10, fig:edc-simplex. A measure as the center of mass of three ergodic ones, and a square.

The weights of mu are 0.5, 0.2, 0.3. The program solves for the weights of the point in the triangle and asserts
that they are these. For the square it asserts that the center is the mean of each of the two pairs of opposite
corners.
"""

import math

from mhb.figlib import FULL, figure, tint

V = [(0.0, 0.0), (4.0, 0.0), (2.0, 2 * math.sqrt(3))]
W = (0.5, 0.2, 0.3)
MU = tuple(sum(w * v[i] for w, v in zip(W, V)) for i in (0, 1))
w3 = MU[1] / V[2][1]
w2 = (MU[0] - w3 * V[2][0]) / V[1][0]
assert max(abs(w2 - W[1]), abs(w3 - W[2]), abs(1 - w2 - w3 - W[0])) < 1e-12
S = 3.2
Q = [(0.0, 0.0), (S, 0.0), (S, S), (0.0, S)]
C = (S / 2, S / 2)
for a, b in ((0, 2), (1, 3)):
    assert all(abs((Q[a][i] + Q[b][i]) / 2 - C[i]) < 1e-12 for i in (0, 1))

ALT = ("Left, a triangle with three corners and a point mu in it, with a thin line to each corner that has a weight."
       " Right, a square with both diagonals, which cross at its center.")


@figure("n16-edc-simplex", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def simplex(left, right):
    left.polygon(V, fill=tint("accent", 0.88), color="accent", width=0.9)
    for v, name, pos, w, side in zip(V, (r"\nu_1", r"\nu_2", r"\nu_3"), ("below", "below", "above"), W,
                                     ("below right", "above", "right")):
        left.segment(MU, v, color="muted", width=0.6)
        left.point(v, color="accent", r=2.2)
        left.label(v, name, pos=pos, gap=4)
        left.label(((MU[0] + v[0]) / 2, (MU[1] + v[1]) / 2), str(w), pos=side, size="footnotesize", gap=2)
    left.point(MU, color="ink", r=2.0)
    left.label(MU, r"\mu", pos="below", gap=4)
    right.polygon(Q, fill=tint("accent", 0.88), color="accent", width=0.9)
    right.segment(Q[0], Q[2], color="ink", width=0.7)
    right.segment(Q[1], Q[3], color="muted", width=0.7, dash="dashed")
    for q in Q:
        right.point(q, color="accent", r=2.2)
    right.point(C, color="ink", r=2.0)
