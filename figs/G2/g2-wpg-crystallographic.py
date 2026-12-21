"""G2, Chapter 4, fig:wpg-crystallographic. Why a lattice has no rotation of order 5 or 8.

Let u be a shortest nonzero vector of a lattice and rho a rotation that keeps it. (a) For a rotation by 72 degrees,
u + rho^2 u lies in the lattice and has the length 2 cos 72 degrees |u|, about 0.618 |u|. (b) For a rotation by 45
degrees, rho u - u lies in the lattice and has the length 2 sin 22.5 degrees |u|, about 0.765 |u|. The program checks
both lengths and that each is less than |u|.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from wpgkit import rot

U = np.array([1.0, 0.0])
R5, R8 = rot(72), rot(45)
S5 = U + R5 @ R5 @ U
D8 = R8 @ U - U
assert math.isclose(np.linalg.norm(S5), 2 * math.cos(math.radians(72))) and np.linalg.norm(S5) < 1
assert math.isclose(np.linalg.norm(D8), 2 * math.sin(math.radians(22.5))) and np.linalg.norm(D8) < 1

ALT = ("Two panels. Left: five arrows of equal length from a point O to the corners of a regular pentagon, labelled u "
       "to rho to the fourth u; a coloured arrow u plus rho squared u, shorter than u, points up and right. Right: "
       "arrows u and rho u at 45 degrees, with a short coloured arrow from the tip of u to the tip of rho u.")


@figure("g2-wpg-crystallographic", size=(FULL, 2.0), panels=2, alt=ALT)
def crystallographic(a, b):
    labels = ["u", r"\rho u", r"\rho^2 u", r"\rho^3 u", r"\rho^4 u"]
    pos = ["right", "above right", "above left", "below left", "below right"]
    P = np.zeros(2)
    a.polygon([np.linalg.matrix_power(R5, k) @ U for k in range(5)], color="muted", width=0.4, dash="dashed")
    for k in range(5):
        w = np.linalg.matrix_power(R5, k) @ U
        a.arrow(P, w, label=labels[k], pos=pos[k])
    a.helper(U, S5)
    a.helper(R5 @ R5 @ U, S5)
    a.arrow(P, S5, color="accent", width=1.2)
    a.label(P + 0.3 * (S5 - P), r"u + \rho^2 u", pos="right", color="accent", halo=True)
    a.point(P, "O", pos="left")
    b.arc(P, 0.3, 0, 45, color="muted", width=0.5)
    b.label(rot(22.5) @ np.array([0.3, 0.0]), r"45^\circ", pos="right", size="small")
    b.arrow(P, U, label="u", pos="below")
    b.arrow(P, R8 @ U, label=r"\rho u", pos="above")
    b.arrow(U, R8 @ U, color="accent", width=1.2, label=r"\rho u - u", pos="right", at=0.5)
    b.point(P, "O", pos="left")
    b.view(-0.3, 1.4, -0.85, 1.05)
