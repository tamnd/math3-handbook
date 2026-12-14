"""A1, Chapter 4, fig:span-smallest. The span of v1 and v2 is the plane of their combinations.

The grid shows the combinations s v1 + t v2 with whole numbers s, t; the plane is all of them. Any subspace that
holds v1 and v2 holds this whole plane. The vector w = v1 + v2 is in the plane, so adding it to the list does not
change the span. The method: the program checks that det[v1 v2 w] = 0 and that v1 x v2 is not zero.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

V1, V2 = np.array([1.2, 0.0, 0.4]), np.array([0.2, 1.0, 0.5])
W = V1 + V2
assert abs(np.linalg.det(np.array([V1, V2, W]))) < 1e-12
assert np.linalg.norm(np.cross(V1, V2)) > 0.5
O = np.zeros(3)
LO, HI = -1.5, 2.5
VIEW = (-60, 24)

ALT = ("A plane through the origin in space with a grid of lines on it. Two arrows v1 and v2 lie in the plane, and "
       "a third arrow w, their sum, lies in the same plane.")


@figure("a1-span-smallest", size=(WIDE, 2.4), view=VIEW, alt=ALT)
def span_smallest(c):
    c.polygon3([s * V1 + t * V2 for s, t in [(LO, LO), (HI, LO), (HI, HI), (LO, HI)]], k=0.88, edge="accent")
    for k in range(-1, 3):
        c.segment3(k * V1 + LO * V2, k * V1 + HI * V2, color=tint("accent", 0.6), width=0.4)
        c.segment3(LO * V1 + k * V2, HI * V1 + k * V2, color=tint("accent", 0.6), width=0.4)
    c.arrow3(O, V1, label=r"\mathbf{v}_1", pos="below")
    c.arrow3(O, V2, label=r"\mathbf{v}_2", pos="left")
    c.arrow3(O, W, color="accent", label=r"\mathbf{w}", pos="above right")
    c.label(HI * V1 + LO * V2, r"\operatorname{span}(\mathbf{v}_1, \mathbf{v}_2)", pos="right", color="accent")
