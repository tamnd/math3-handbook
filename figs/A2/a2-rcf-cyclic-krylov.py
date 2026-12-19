"""A2, Chapter 7, fig:rcf-cyclic-krylov. Two Krylov sequences for A = [[2, 1, 0], [0, 2, 0], [0, 0, 3]].

(a) v = (1, 1, 0): Av = (3, 2, 0) and A^2 v = (8, 4, 0) stay in the plane z = 0, so Z(v) is that plane.
(b) v = (1, 1, 1): Av = (3, 2, 3) and A^2 v = (8, 4, 9) leave the plane, the three vectors are independent, and
Z(v) = R^3. The method: the program computes the sequences with integers, checks the determinants, and checks
A^3 v = 7 A^2 v - 16 Av + 12 v for the second vector.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[2, 1, 0], [0, 2, 0], [0, 0, 3]])
V1, V2 = np.array([1, 1, 0]), np.array([1, 1, 1])
K1 = [V1, A @ V1, A @ A @ V1]
K2 = [V2, A @ V2, A @ A @ V2]
assert [list(u) for u in K1] == [[1, 1, 0], [3, 2, 0], [8, 4, 0]]
assert [list(u) for u in K2] == [[1, 1, 1], [3, 2, 3], [8, 4, 9]]
assert round(np.linalg.det(np.column_stack(K1))) == 0
assert round(np.linalg.det(np.column_stack(K2))) == -1
assert list(A @ K2[2]) == list(7 * K2[2] - 16 * K2[1] + 12 * K2[0])
O = np.zeros(3)
VIEW = (-80, 30)

ALT = ("Two panels in perspective, each with a light horizontal plane z = 0 and a vertical axis. (a) Three arrows "
       "from the origin, v, A v and A squared v, all lie in the plane. (b) Three arrows v, A v and A squared v "
       "rise out of the plane, higher at each step; their tips are marked with dashed lines down to the plane.")


def scene(c, ks, names, vpos="left"):
    c.polygon3([(-1, -1, 0), (9, -1, 0), (9, 5, 0), (-1, 5, 0)], k=0.88, edge="muted")
    c.segment3(O, (0, 0, 9.5), color="muted", width=style.CTRL)
    c.label((0, 0, 9.5), "z", pos="above", color="muted")
    for u, name, pos in zip(ks, names, [vpos, "above left", "below right"]):
        if u[2]:
            c.segment3((u[0], u[1], 0), u, color="muted", width=style.CONSTR, dash="dashed")
        c.arrow3(O, u, color="accent" if name.startswith("A^2") else "ink", label=name, pos=pos)
    c.label((9, -1, 0), "z = 0", pos="below left", color="muted")


@figure("a2-rcf-cyclic-krylov", size=(FULL, 2.9), panels=2, view=VIEW, alt=ALT)
def cyclic_krylov(c1, c2):
    scene(c1, K1, ["v", "Av", "A^2 v"], vpos="above left")  # here Av runs on from the tip of v
    c1.caption = "$v = (1, 1, 0)$"
    scene(c2, K2, ["v", "Av", "A^2 v"])
    c2.caption = "$v = (1, 1, 1)$"
