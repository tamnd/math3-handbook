"""N2, Chapter 1, fig:rn-vectors-r3.

The point p = (2, 3, 2) of R^3, reached by the steps 2 e1, 3 e2, 2 e3 along the edges of a box, and the arrow from p
to q = (1, 1, 3), the vector q - p = (-1, -2, 1).

The method: the program builds p as the sum of the three steps and checks q - p.
"""

import numpy as np

from mhb.figlib import figure

E = np.eye(3)
P = 2 * E[0] + 3 * E[1] + 2 * E[2]
Q = np.array([1, 1, 3])
assert tuple(P) == (2, 3, 2) and tuple(Q - P) == (-1, -2, 1)
ALT = ("Three axes x, y, z in space. From the origin O a dashed path goes 2 units along x, 3 units parallel to y and "
       "2 units up, to the point p = (2, 3, 2), the corner of a box. An arrow goes straight from O to p. An arrow "
       "goes from p to the point q = (1, 1, 3) and is labelled q - p.")


@figure("n2-vectors-r3", size=(3.4, 2.6), view=(35, 20), alt=ALT)
def vectors(c):
    c.axes3((3.0, 4.0, 3.4))
    a, b = 2 * E[0], 2 * E[0] + 3 * E[1]
    for p, q in [((0, 0, 0), a), (a, b), (b, P)]:
        c.segment3(p, q, color="muted", width=0.6, dash="dashed")
    c.segment3((0, 0, 0), b, color="muted", width=0.4, dash="dotted")
    c.segment3((0, 3, 0), b, color="muted", width=0.4, dash="dotted")
    c.label(E[0], r"2\mathbf{e}_1", pos="above left", color="muted")
    c.label(a + 1.5 * E[1], r"3\mathbf{e}_2", pos="below", color="muted")
    c.label(b + 1.4 * E[2], r"2\mathbf{e}_3", pos="right", color="muted")
    c.arrow3((0, 0, 0), P, color="ink", width=0.8)
    c.point(P, r"\mathbf{p}", pos="right")
    c.arrow3(P, Q, color="accent", width=1.2)
    c.point(Q, r"\mathbf{q}", pos="above", color="accent")
    c.label((P + Q) / 2, r"\mathbf{q} - \mathbf{p}", pos="above right", color="accent")
    c.label((0, 0, 0), "O", pos="above left")
