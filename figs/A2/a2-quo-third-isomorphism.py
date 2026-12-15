"""A2, Chapter 2, fig:quo-third-isomorphism. Two ways to divide by nested subspaces.

For U inside W inside V, the map from V/U to V/W that sends v + U to v + W is well defined and onto, and its kernel
is W/U. The diagram shows V, the two quotient maps from V, and this map, labelled with its kernel. The program
checks the dimensions on an example: V = Q^4, U = span(e1), W = span(e1, e2), where dim V/U = 3, dim W/U = 1,
dim (V/U)/(W/U) = 2 = dim V/W.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

n, dU, dW = 4, 1, 2
dVU, dWU, dVW = n - dU, dW - dU, n - dW
assert (dVU, dWU, dVW) == (3, 1, 2) and dVU - dWU == dVW

PV, PVU, PVW = np.array([0.0, 0.0]), np.array([3.2, 1.0]), np.array([3.2, -1.0])
ALT = ("A triangle of three spaces: V on the left, V/U at the top right and V/W at the bottom right. Arrows go from "
       "V to V/U and from V to V/W, the quotient maps. A third arrow goes down from V/U to V/W, labelled v + U maps "
       "to v + W, with its kernel W/U written beside it.")


def arrow(c, p, q, text, pos, col="ink"):
    d = (q - p) / np.linalg.norm(q - p)
    c.arrow(p + 0.45 * d, q - 0.5 * d, color=col, width=style.VECTOR)
    c.label((p + q) / 2, text, pos=pos, color=col, size="footnotesize")


@figure("a2-quo-third-isomorphism", size=(WIDE, 1.9), alt=ALT)
def third(c):
    arrow(c, PV, PVU, "q_U", "above left")
    arrow(c, PV, PVW, "q_W", "below left")
    arrow(c, PVU, PVW, r"v + U \mapsto v + W", "right", col="accent")
    c.label((PVU + PVW) / 2 + np.array([0.0, -0.42]), r"\text{kernel } W/U", pos="right", color="accent",
            size="footnotesize")
    c.label(PV, "V", pos="center")
    c.label(PVU, "V/U", pos="center")
    c.label(PVW, "V/W", pos="center")
