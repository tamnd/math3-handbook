"""N2, Chapter 4, fig:tot-c1-proof-path.

The path of the proof of thm:c1-implies-differentiable for n = 2. The ball B(a, r) with a = (0, 0) and r = 1, the
increment h = (0.62, 0.45), the corners p_1 = a + h_1 e_1 and p_2 = a + h, and points q_1 on the first piece and
q_2 on the second piece.

The method: the program checks that |h| < r, so that both pieces of the path stay in the ball, and that q_1 and q_2
lie on the right pieces.
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([0.0, 0.0])
R = 1.0
H = np.array([0.62, 0.45])
P1 = A + np.array([H[0], 0])
P2 = A + H
Q1 = A + np.array([0.27, 0])
Q2 = P1 + np.array([0, 0.19])
assert np.linalg.norm(H) < R and np.linalg.norm(P1) < R
assert 0 < Q1[0] < P1[0] and 0 < Q2[1] - P1[1] < H[1]
ALT = ("A circle with centre a. From a, a horizontal arrow goes right to a point p1, and from p1 a vertical arrow "
       "goes up to a point p2 = a + h, inside the circle. A dashed segment joins a to p2 directly. A point q1 is "
       "marked on the horizontal piece and a point q2 on the vertical piece.")


@figure("n2-c1-proof-path", size=(2.6, 2.4), alt=ALT)
def path(c):
    c.circle(A, R, color="muted", width=0.7)
    c.label(A + R * np.array([math.cos(2.3), math.sin(2.3)]), r"B(\mathbf{a}, r)", pos="above left", size="small",
            color="muted")
    c.segment(A, P2, color="muted", width=0.6, dash="dashed")
    c.arrow(A, P1, color="accent", width=1.1)
    c.arrow(P1, P2, color="accent", width=1.1)
    c.point(A, r"\mathbf{a}", pos="left")
    c.point(P1, r"\mathbf{p}_1", pos="below right")
    c.point(P2, r"\mathbf{p}_2 = \mathbf{a} + \mathbf{h}", pos="above left")
    c.point(Q1, r"\mathbf{q}_1", pos="below", hollow=True)
    c.point(Q2, r"\mathbf{q}_2", pos="right", hollow=True)
