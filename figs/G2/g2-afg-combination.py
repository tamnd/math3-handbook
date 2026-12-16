"""G2, Chapter 5, fig:afg-combination. Affine combinations of two and of three points.

(a) The points (1 - t)P + tQ for t = -1/2, 0, 1/2, 1, 3/2 on the line PQ. (b) The points X = (1/2)P + (1/4)Q + (1/4)R
inside the triangle PQR and Y = -(1/2)P + Q + (1/2)R outside it. The program checks that the weights add up to 1 and
that Y is on the far side of the line QR from P.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.geom import orient

P, Q = np.array([0.0, 0.0]), np.array([1.6, 0.8])
T = [-0.5, 0.0, 0.5, 1.0, 1.5]
PTS = [(1 - t) * P + t * Q for t in T]

P2, Q2, R2 = np.array([0.0, 0.0]), np.array([2.0, 0.2]), np.array([0.8, 1.5])
WX, WY = (0.5, 0.25, 0.25), (-0.5, 1.0, 0.5)
assert sum(WX) == 1 and sum(WY) == 1
X = WX[0] * P2 + WX[1] * Q2 + WX[2] * R2
Y = WY[0] * P2 + WY[1] * Q2 + WY[2] * R2
assert orient(Q2, R2, P2) * orient(Q2, R2, Y) < 0

ALT = ("Two panels. Left: a line through P and Q with five marked points, labelled by the weight t of Q: minus one "
       "half, 0, one half, 1 and three halves. Right: a triangle PQR with a point X inside it and a point Y outside "
       "it, beyond the side QR.")

LAB = {-0.5: "t = -1/2", 0.0: "P", 0.5: "t = 1/2", 1.0: "Q", 1.5: "t = 3/2"}


@figure("g2-afg-combination", size=(FULL, 1.9), panels=2, alt=ALT)
def combination(a, b):
    a.segment(PTS[0] - 0.15 * (Q - P), PTS[-1] + 0.15 * (Q - P), color="muted", width=0.5)
    for t, p in zip(T, PTS):
        if t in (0.0, 1.0):
            a.point(p, LAB[t], pos="above left")
        else:
            a.point(p, LAB[t], pos="below right", color="accent")
    b.polygon([P2, Q2, R2], width=1.0)
    b.region([P2, Q2, R2], color="accent", k=0.88)
    b.segment(R2, Y, color="muted", width=0.5, dash="dashed")
    b.segment(Q2, Y, color="muted", width=0.5, dash="dashed")
    b.point(P2, "P", pos="below left")
    b.point(Q2, "Q", pos="below right")
    b.point(R2, "R", pos="above")
    b.point(X, "X", pos="below", color="accent")
    b.point(Y, "Y", pos="right", color="accent")
