"""P2, Chapter 11, fig:anova-geometry (02-anova-sums-of-squares.md). The decomposition as a right triangle.

The picture keeps the squared lengths of Lan's data: the centred data vector has squared length SST = 133, its
projection onto the treatment space (drawn as a plane) has SSB = 85, and the residual has SSW = 48, at a right angle.
The program checks these lengths and the right angle.
"""

import numpy as np
from anovakit import LAN, oneway

from mhb.figlib import FULL, figure, style

SSB, SSW, _ = oneway(list(LAN.values()))
assert (SSB, SSW) == (85, 48)
S = 1 / 3
P = S * np.sqrt(SSB) * np.array([np.cos(0.5), np.sin(0.5), 0])
R = S * np.array([0, 0, np.sqrt(SSW)])
Y = P + R
assert abs(P @ R) < 1e-12 and abs(Y @ Y - S * S * 133) < 1e-9
PATCH = [(-0.6, -1.4, 0), (3.6, -1.4, 0), (3.6, 2.6, 0), (-0.6, 2.6, 0)]
ALT = ("A horizontal plane, the treatment space. An arrow from the origin leaves the plane: the centred data vector. "
       "Its foot in the plane is a second arrow, the projection. A dashed segment from the foot up to the tip of the "
       "first arrow is the residual, at a right angle to the plane. The squared lengths are 133, 85 and 48.")


@figure("p2-anova-geometry", size=(FULL, 2.4), view=(-60, 25), alt=ALT)
def geometry(c):
    c.polygon3(PATCH, k=0.88, edge="muted")
    c.label(PATCH[1], r"\text{treatment space}", pos="below left", color="muted", size="footnotesize")
    O = np.zeros(3)
    c.arrow3(O, P, color="accent", label=r"\operatorname{SSB} = 85", pos="below right")
    c.arrow3(O, Y, color="ink", label=r"\operatorname{SST} = 133", pos="above left")
    c.segment3(P, Y, color="ink", width=style.VECTOR, dash="dashed")
    c.label((P + Y) / 2, r"\operatorname{SSW} = 48", pos="right", size="footnotesize")
    s = 0.25
    d1, d2 = np.array([0, 0, 1.0]), -P / np.linalg.norm(P)
    c.segment3(P + s * d1, P + s * (d1 + d2), color="ink", width=style.CTRL)
    c.segment3(P + s * (d1 + d2), P + s * d2, color="ink", width=style.CTRL)
