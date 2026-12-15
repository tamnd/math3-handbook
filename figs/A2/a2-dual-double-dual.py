"""A2, Chapter 3, fig:dual-double-dual. V, its dual and its double dual.

The map from V to V^** that sends v to "evaluate at v" needs no basis. The maps from V to V^* that send a basis to
its dual basis do need one, and they change with the basis. The program checks this on R^2. In standard coordinates
the map that sends a basis b_1, b_2 (the columns of B) to its dual basis has the matrix (B^{-1})^T B^{-1}, which is
the identity for the standard basis and not for b_1 = (2, 1), b_2 = (1, 1). The map to V^** has the identity matrix
in the double dual coordinates for every basis.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style


def to_dual(B):
    Bi = np.linalg.inv(B)
    return Bi.T @ Bi


assert np.allclose(to_dual(np.eye(2)), np.eye(2))
assert not np.allclose(to_dual(np.array([[2.0, 1.0], [1.0, 1.0]])), np.eye(2))

PV, PD, PDD = np.array([0.0, 0.0]), np.array([2.4, 1.3]), np.array([4.8, 0.0])

ALT = ("A triangle of three spaces: V on the left, V star at the top and V double star on the right. A solid arrow "
       "along the bottom from V to V double star is labelled v maps to evaluation at v, no basis. Two dashed arrows, "
       "from V to V star and from V star to V double star, are labelled needs a basis.")


def arrow(c, p, q, text, pos, col="ink", dash=False):
    d = (q - p) / np.linalg.norm(q - p)
    a, b = p + 0.4 * d, q - 0.45 * d
    if dash:
        c.segment(a, b - 0.12 * d, color=col, width=style.CTRL, dash="dashed")
        c.arrow(b - 0.13 * d, b, color=col, width=style.CTRL)
    else:
        c.arrow(a, b, color=col, width=style.VECTOR)
    c.label((p + q) / 2, text, pos=pos, color=col, size="footnotesize")


@figure("a2-dual-double-dual", size=(WIDE, 1.9), alt=ALT)
def double(c):
    arrow(c, PV, PDD, r"v \mapsto \mathrm{ev}_v", "below", col="series1")
    arrow(c, PV, PD, r"\text{needs a basis}", "above left", col="muted", dash=True)
    arrow(c, PD, PDD, r"\text{needs a basis}", "above right", col="muted", dash=True)
    c.label(PV, "V", pos="center")
    c.label(PD, "V^{*}", pos="center")
    c.label(PDD, "V^{**}", pos="center")
