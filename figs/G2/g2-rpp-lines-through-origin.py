"""G2, Chapter 8, fig:rpp-lines-through-origin. Points of RP^2 as lines through 0.

A line through 0 in R^3 that is not horizontal meets the plane z = 1 in one point: the line through (x, y, z) meets it
at (x/z, y/z, 1). A plane through 0 that is not horizontal meets z = 1 in a line. The horizontal lines through 0
meet z = 1 nowhere: they are the points at infinity. The program checks that the plane through 0, P and Q meets
z = 1 in the line PQ.
"""

import numpy as np

from mhb.figlib import figure

O = np.zeros(3)
P = np.array([0.9, -0.5, 1.0])
Q = np.array([-0.5, 0.8, 1.0])
H = np.array([1.0, 0.55, 0.0])          # a horizontal direction: a point at infinity
n = np.cross(P, Q)
for t in np.linspace(-1, 2, 7):
    X = P + t * (Q - P)
    assert abs(n @ X) < 1e-12 and abs(X[2] - 1) < 1e-12

ALT = ("A horizontal square patch of the plane z = 1 floats above the origin O. Two lines through O cross the "
       "patch at points P and Q, and the segment PQ on the patch is drawn in colour: it is where the plane through "
       "O, P and Q cuts the patch. A third line through O is horizontal and never meets the patch.")


@figure("g2-rpp-lines-through-origin", size=(3.4, 2.6), view=(-60, 18), alt=ALT)
def lines(c):
    L = 1.6
    c.polygon3([(-L, -L, 1), (L, -L, 1), (L, L, 1), (-L, L, 1)], fill="accent", k=0.85, opacity=0.6)
    c.polygon3([O, 1.35 * P, 1.35 * Q], fill="accent", k=0.6, opacity=0.5, edge=None)
    for X in (P, Q):
        c.segment3(-0.35 * X, 1.45 * X, color="ink", width=0.9)
    c.segment3(P + -0.6 * (Q - P), Q + 0.6 * (Q - P), color="accent", width=1.2)
    c.segment3(-1.1 * H, 1.3 * H, color="ink", width=0.9, dash="dashed")
    c.point(O, "O", pos="below left")
    c.point(P, "P", pos="right")
    c.point(Q, "Q", pos="above left")
    c.text(np.array([L, -L, 1.0]), "z = 1", pos="right")
