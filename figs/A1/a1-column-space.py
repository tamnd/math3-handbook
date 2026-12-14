"""A1, Chapter 4, fig:column-space. The column space of A = [a1 a2] with a1 = (1, 1, 0), a2 = (0, 1, 1).

C(A) is the plane x - y + z = 0, drawn as the combinations s a1 + t a2. The vector b = (1, 2, 1) = a1 + a2 lies in
it, so Ax = b has the solution x = (1, 1). The vector c = (1, 0, 0) lies off it, so Ax = c has no solution; a dashed
segment joins c to the plane. The method: the program checks the plane equation on a1, a2 and b, and that c fails it.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

A1V, A2V = np.array([1, 1, 0]), np.array([0, 1, 1])
N = np.array([1, -1, 1])
B, C = A1V + A2V, np.array([1, 0, 0])
assert N @ A1V == 0 and N @ A2V == 0 and N @ B == 0 and N @ C != 0
FOOT = C - (N @ C) / (N @ N) * N
O = np.zeros(3)
LO, HI = -0.7, 1.7
CORNERS = [(LO, LO), (HI, LO), (HI, HI), (LO, HI)]
VIEW = (40, 25)                                # the plane seen at a slant, so that c stands out of it

ALT = ("A plane through the origin in space with the two columns of A as arrows in it. "
       "A point b in the plane is the sum of the two columns; a point c above the plane is joined to it by a dashed line.")


@figure("a1-column-space", size=(WIDE, 2.5), view=VIEW, alt=ALT)
def column_space(c):
    c.polygon3([s * A1V + t * A2V for s, t in CORNERS], k=0.86, edge="accent")
    for k in (0, 1):
        c.segment3(k * A1V + LO * A2V, k * A1V + HI * A2V, color=tint("accent", 0.6), width=0.4)
        c.segment3(LO * A1V + k * A2V, HI * A1V + k * A2V, color=tint("accent", 0.6), width=0.4)
    c.axes3(1.6)
    c.arrow3(O, A1V, label=r"\mathbf{a}_1", pos="below")
    c.arrow3(O, A2V, label=r"\mathbf{a}_2", pos="left")
    c.point(B, r"\mathbf{b}", pos="above", color="accent", r=2.2)
    c.segment3(C, FOOT, color="muted", width=0.5, dash="dashed")
    c.point(C, r"\mathbf{c}", pos="right", hollow=True, r=2.2)
    c.label(HI * A1V + LO * A2V, r"C(A)", pos="right", color="accent")
