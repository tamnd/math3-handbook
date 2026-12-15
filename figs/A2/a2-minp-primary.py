"""A2, Chapter 5, fig:minp-primary. The two primary components of a matrix with m = (x^2 + 1)(x - 2)^2.

In a basis v, Av of V_1 and u, w of V_2 the matrix is diag(R, J) with R = [[0, -1], [1, 0]] and J = [[2, 1], [0, 2]].
On V_1, R^2 = -I, so the orbit is v, Av, -v, -Av. On V_2, Ju = 2u and Jw = 2w + u, and (J - 2I)^2 = 0 while
J - 2I is not 0. The method: the program checks these and that (x^2 + 1)(x - 2)^2 is the least product of the two
factors that kills diag(R, J).
"""

import numpy as np

from mhb.figlib import FULL, figure, style

R = np.array([[0, -1], [1, 0]])
J = np.array([[2, 1], [0, 2]])
I2 = np.eye(2, dtype=int)
B = np.block([[R, np.zeros((2, 2), int)], [np.zeros((2, 2), int), J]])
I4 = np.eye(4, dtype=int)
assert (R @ R == -I2).all()
assert ((J - 2 * I2) @ (J - 2 * I2) == 0).all() and (J - 2 * I2).any()
M = B @ B + I4
N = B - 2 * I4
assert not (M @ N @ N).any()                                # (x^2 + 1)(x - 2)^2 kills B
assert (M @ N).any() and (N @ N).any() and M.any()          # smaller products do not
v = np.array([1, 0])
ORBIT = [v, R @ v, R @ R @ v, R @ R @ R @ v]
assert [list(p) for p in ORBIT] == [[1, 0], [0, 1], [-1, 0], [0, -1]]
u, w = np.array([1, 0]), np.array([0, 1])
assert list(J @ u) == [2, 0] and list(J @ w) == [1, 2]      # Aw = 2w + u

ALT = ("Two panels. Left, V_1: four arrows from the origin, v to the right, Av up, A squared v = -v to the left and "
       "A cubed v = -Av down, joined by a dashed circle. Right, V_2: a horizontal eigenline with u and Au = 2u on "
       "it, the vector w up, and Aw = 2w + u leaning to the right.")


@figure("a2-minp-primary", size=(FULL, 2.4), panels=2, alt=ALT)
def primary(a, b):
    a.view(-1.6, 1.6, -1.5, 1.5)
    a.circle((0, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    labs = [("v", "right"), ("Av", "above"), ("A^2 v = -v", "left"), ("A^3 v = -Av", "below")]
    for p, (t, ps) in zip(ORBIT, labs):
        a.arrow((0, 0), p, color="ink" if t == "v" else "accent", label=t, pos=ps)
    a.caption = "$V_1 = \\ker(A^2 + I)$"
    b.view(-0.6, 2.8, -0.5, 2.4)
    b.segment((-0.6, 0), (2.8, 0), color="muted", width=style.CTRL)
    b.label((2.8, 0), "\\text{eigenline}", pos="above left", color="muted")
    b.segment(u, J @ w, color="muted", width=style.CONSTR, dash="dashed")
    b.arrow((0, 0), J @ u, color="accent", label="Au = 2u", pos="below")
    b.arrow((0, 0), u, label="u", pos="below")
    b.arrow((0, 0), w, label="w", pos="left")
    b.arrow((0, 0), J @ w, color="accent", label="Aw = 2w + u", pos="right")
    b.caption = "$V_2 = \\ker(A - 2I)^2$"
