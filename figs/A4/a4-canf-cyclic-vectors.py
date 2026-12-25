"""A4, Chapter 10, fig:canf-cyclic-vectors. Two Krylov sequences for A = [[0, 0, 1], [-2, 3, 0], [-2, 2, 1]].

(a) u = e1: Au = (0, -2, -2) and A^2 u = (-2, -6, -6) = 3 Au - 2 u, so the three vectors lie in the plane y = z,
which is Z(e1). (b) v = e3: Av = (1, 0, 1) and A^2 v = (1, -2, -1) are independent of v, so Z(e3) = Q^3. The method:
the program computes the sequences with integers, checks the determinants 0 and -2, and checks the relations
A^2 u = 3 Au - 2 u and A^3 v = 4 A^2 v - 5 Av + 2 v.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[0, 0, 1], [-2, 3, 0], [-2, 2, 1]])
U, V = np.array([1, 0, 0]), np.array([0, 0, 1])
KU = [U, A @ U, A @ A @ U]
KV = [V, A @ V, A @ A @ V]
assert [list(w) for w in KU] == [[1, 0, 0], [0, -2, -2], [-2, -6, -6]]
assert [list(w) for w in KV] == [[0, 0, 1], [1, 0, 1], [1, -2, -1]]
assert round(np.linalg.det(np.column_stack(KU))) == 0
assert round(np.linalg.det(np.column_stack(KV))) == -2
assert list(KU[2]) == list(3 * KU[1] - 2 * KU[0])
assert list(A @ KV[2]) == list(4 * KV[2] - 5 * KV[1] + 2 * KV[0])
assert all(w[1] == w[2] for w in KU)                       # the plane y = z
O = np.zeros(3)
VIEW = (-60, 25)

ALT = ("Two panels in perspective. Left: a light plane through the origin, the plane y = z, with three arrows u, A u "
       "and A squared u from the origin, all in the plane. Right: three arrows v, A v and A squared v from the "
       "origin, with dashed lines from the tips of A v and A squared v to a light horizontal plane; they point in "
       "three independent directions.")


@figure("a4-canf-cyclic-vectors", size=(FULL, 2.7), panels=2, view=VIEW, share=False, alt=ALT)
def cyclic_vectors(c1, c2):
    c1.polygon3([(-3, 1, 1), (2, 1, 1), (2, -7, -7), (-3, -7, -7)], k=0.88, edge="muted")
    c1.label((2, -7, -7), "y = z", pos="below right", color="muted")
    for w, name, pos in zip(KU, ["u", "Au", "A^2 u"], ["above", "right", "below right"]):
        c1.arrow3(O, w, color="accent" if name == "A^2 u" else "ink", label=name, pos=pos)
    c1.caption = "$u = e_1$"
    c2.polygon3([(-1, -3, 0), (2, -3, 0), (2, 1, 0), (-1, 1, 0)], k=0.88, edge="muted")
    c2.segment3(O, (0, 0, 1.5), color="muted", width=style.CTRL)
    c2.label((0, 0, 1.5), "z", pos="above", color="muted")
    for w, name, pos in zip(KV, ["v", "Av", "A^2 v"], ["left", "above right", "below"]):
        if w[2]:
            c2.segment3((w[0], w[1], 0), w, color="muted", width=style.CONSTR, dash="dashed")
        c2.arrow3(O, w, color="accent" if name == "A^2 v" else "ink", label=name, pos=pos)
    c2.caption = "$v = e_3$"
