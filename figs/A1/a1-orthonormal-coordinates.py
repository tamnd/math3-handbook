"""A1, Chapter 10, fig:orthonormal-coordinates. In an orthonormal basis the coordinates of v are dot products.

The method: q1 = (3/5, 4/5) and q2 = (-4/5, 3/5) are unit vectors at a right angle, and v = (2, 1). The program
computes c1 = v . q1 = 2 and c2 = v . q2 = -1, checks that c1 q1 + c2 q2 = v, and draws the two pieces c1 q1 and
c2 q2 as the sides of a rectangle with v as its diagonal.
"""

import numpy as np
from c10kit import right_angle2

from mhb.figlib import WIDE, figure

Q1, Q2 = np.array([3, 4]) / 5, np.array([-4, 3]) / 5
V = np.array([2.0, 1.0])
assert abs(Q1 @ Q2) < 1e-12 and abs(Q1 @ Q1 - 1) < 1e-12 and abs(Q2 @ Q2 - 1) < 1e-12
C1, C2 = V @ Q1, V @ Q2
assert abs(C1 - 2) < 1e-12 and abs(C2 + 1) < 1e-12
assert np.allclose(C1 * Q1 + C2 * Q2, V)
O = np.zeros(2)
ALT = ("Two unit arrows q1 and q2 at a right angle, turned away from the axes, and an arrow v to the point (2, 1). "
       "Dashed lines from the tip of v meet the line of q1 at 2 q1 and the line of q2 at minus q2, so v is the "
       "diagonal of a rectangle with sides 2 q1 and minus q2.")


@figure("a1-orthonormal-coordinates", size=(WIDE, 2.3), alt=ALT)
def coords(c):
    c.axes(-1.2, 2.5, -1.0, 2.0, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    for q in (Q1, Q2):
        c.segment(-1.3 * q, 2.6 * q if q is Q1 else 1.3 * q, color="light", width=0.4)
    c.segment(C1 * Q1, V, color="muted", width=0.4, dash="dashed")
    c.segment(C2 * Q2, V, color="muted", width=0.4, dash="dashed")
    c.arrow(O, C1 * Q1, color="muted", label=r"2\mathbf{q}_1", pos="left")
    c.arrow(O, C2 * Q2, color="muted", label=r"-\mathbf{q}_2", pos="below")
    c.arrow(O, Q1, color="accent", width=1.2, label=r"\mathbf{q}_1", pos="left")
    c.arrow(O, Q2, color="accent", width=1.2, label=r"\mathbf{q}_2", pos="left")
    c.arrow(O, V, label=r"\mathbf{v} = (2, 1)", pos="right")
    right_angle2(c, O, Q1, Q2, s=0.15)
    right_angle2(c, C1 * Q1, -Q1, -Q2, s=0.15, color="muted")
