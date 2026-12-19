"""A1, Chapter 10, fig:gram-schmidt-steps. The three steps of Gram-Schmidt on a1 = (1, 1, 0), a2 = (1, 0, 1) and
a3 = (0, 1, 1).

The method: step 1 scales a1 to q1 = a1 / sqrt 2. Step 2 takes v2 = a2 - (a2 . q1) q1 = (1/2, -1/2, 1), which is
orthogonal to q1, and q2 = v2 / |v2|. Step 3 takes v3 = a3 - (a3 . q1) q1 - (a3 . q2) q2 = (-2/3, 2/3, 2/3), which is
orthogonal to the plane of q1 and q2, and q3 = v3 / |v3| = (-1, 1, 1) / sqrt 3. The program runs these steps, checks
each number of the text and of the caption, and checks Q^T Q = I at the end.
"""

import numpy as np
from c10kit import patch, right_angle3

from mhb.figlib import FULL, figure

A1, A2, A3 = np.array([1.0, 1, 0]), np.array([1.0, 0, 1]), np.array([0.0, 1, 1])
Q1 = A1 / np.linalg.norm(A1)
P2 = (A2 @ Q1) * Q1
V2 = A2 - P2
Q2 = V2 / np.linalg.norm(V2)
P3 = (A3 @ Q1) * Q1 + (A3 @ Q2) * Q2
V3 = A3 - P3
Q3 = V3 / np.linalg.norm(V3)
assert np.allclose(P2, (0.5, 0.5, 0)) and np.allclose(V2, (0.5, -0.5, 1))
assert np.allclose(P3, (2 / 3, 1 / 3, 1 / 3)) and np.allclose(V3, (-2 / 3, 2 / 3, 2 / 3))
assert np.allclose(Q3 * np.sqrt(3), (-1, 1, 1))
Q = np.column_stack([Q1, Q2, Q3])
assert np.allclose(Q.T @ Q, np.eye(3))
O = np.zeros(3)
VIEW = (-80, 20)
ALT = ("Three panels in space. In the first, a1 is scaled down to the unit vector q1. In the second, a2 drops its "
       "shadow on the line of q1, and the rest v2 stands at a right angle to q1. In the third, a3 drops its shadow "
       "on the plane of q1 and q2, and the rest v3 stands at a right angle to that plane.")


def axes(c):
    c.axes3(1.25, labels=("", "", ""))


@figure("a1-gram-schmidt-steps", size=(FULL, 2.1), panels=3, view=VIEW, alt=ALT)
def steps(a, b, c):
    axes(a)
    a.arrow3(O, A1, color="muted", label=r"\mathbf{a}_1", pos="below")
    a.arrow3(O, Q1, color="accent", width=1.2, label=r"\mathbf{q}_1", pos="above")
    a.caption = r"$\mathbf{q}_1 = \mathbf{a}_1 / \lVert \mathbf{a}_1 \rVert$"

    axes(b)
    b.segment3(-0.3 * Q1, 1.5 * Q1, color="muted", width=0.4)
    b.arrow3(O, Q1, color="muted", label=r"\mathbf{q}_1", pos="below")
    b.arrow3(O, A2, label=r"\mathbf{a}_2", pos="right")
    b.segment3(P2, A2, color="accent", width=0.6, dash="dashed")
    b.arrow3(O, V2, color="accent", width=1.2, label=r"\mathbf{v}_2", pos="above")
    right_angle3(b, P2, A2 - P2, -Q1, s=0.12)
    b.caption = r"$\mathbf{v}_2 = \mathbf{a}_2 - (\mathbf{a}_2 \cdot \mathbf{q}_1)\mathbf{q}_1$"

    axes(c)
    c.polygon3(patch(Q1, Q2, O + 0.35 * Q1 + 0.2 * Q2, half=(0.75, 0.6)), k=0.88, edge="muted")
    c.arrow3(O, Q1, color="muted", label=r"\mathbf{q}_1", pos="above")
    c.arrow3(O, Q2, color="muted", label=r"\mathbf{q}_2", pos="left")
    c.arrow3(O, A3, label=r"\mathbf{a}_3", pos="right")
    c.segment3(P3, A3, color="accent", width=0.6, dash="dashed")
    c.arrow3(O, V3, color="accent", width=1.2, label=r"\mathbf{v}_3", pos="above")
    right_angle3(c, P3, V3, -P3, s=0.12)
    c.caption = r"$\mathbf{v}_3 \perp \mathbf{q}_1, \mathbf{q}_2$"
