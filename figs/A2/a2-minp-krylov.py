"""A2, Chapter 5, fig:minp-krylov. The Krylov sequence of a vector stops growing after two steps.

A = [[2, 1, 0], [0, 2, 0], [0, 0, 3]] and v = (1, 1, 0). Then Av = (3, 2, 0) and A^2 v = (8, 4, 0), all in the plane
z = 0, and A^2 v = 4Av - 4v. Since v and Av are independent, m_{A,v} = x^2 - 4x + 4 = (x - 2)^2. The method: the
program computes the sequence with integers and checks the relation and the independence.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

A = np.array([[2, 1, 0], [0, 2, 0], [0, 0, 3]])
V = np.array([1, 1, 0])
AV, A2V = A @ V, A @ A @ V
assert list(AV) == [3, 2, 0] and list(A2V) == [8, 4, 0]
assert list(A2V) == list(4 * AV - 4 * V)                    # A^2 v = 4Av - 4v
assert V[0] * AV[1] - V[1] * AV[0] != 0                     # v and Av are independent
O = np.zeros(3)
VIEW = (-80, 55)

ALT = ("A light horizontal plane z = 0 seen in perspective, with a short vertical axis. Three arrows from the "
       "origin lie in the plane: v = (1, 1, 0), Av = (3, 2, 0) and A squared v = (8, 4, 0). Dashed lines show "
       "A squared v as 4Av minus 4v.")


@figure("a2-minp-krylov", size=(WIDE, 2.6), view=VIEW, alt=ALT)
def krylov(c):
    c.polygon3([(-2, -1, 0), (13, -1, 0), (13, 9, 0), (-2, 9, 0)], k=0.88, edge="muted")
    c.segment3(O, (0, 0, 3), color="muted", width=style.CTRL)
    c.label((0, 0, 3), "z", pos="above", color="muted")
    c.segment3(O, 4 * AV, color="muted", width=style.CONSTR, dash="dashed")
    c.segment3(4 * AV, A2V, color="muted", width=style.CONSTR, dash="dashed")
    c.label(4 * AV, "4Av", pos="above", color="muted")
    c.arrow3(O, V, label="v", pos="left")
    c.arrow3(O, AV, label="Av", pos="above left")
    c.arrow3(O, A2V, color="accent", label="A^2 v = 4Av - 4v", pos="below right")
    c.label((13, -1, 0), "z = 0", pos="below left", color="muted")
