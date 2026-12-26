"""A1, Chapter 4, fig:intersection-planes. The planes x + y + z = 0 and x - y = 0 meet in a line.

Both planes are subspaces of R^3, and so is the line where they meet: the multiples of (1, 1, -2). The method:
the program checks that (1, 1, -2) satisfies both equations, draws each plane where it cuts the cube
[-1.2, 1.2]^3, and takes a view where neither plane is seen edge on.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style
from mhb.figlib.geom import plane_in_box
from mhb.figlib.space import Camera

N1, N2 = np.array([1, 1, 1]), np.array([1, -1, 0])
D = np.array([1, 1, -2])
assert N1 @ D == 0 and N2 @ D == 0
assert np.array_equal(np.cross(N1, N2), D)
O = np.zeros(3)
LO, HI = (-1.2, -1.2, -1.2), (1.2, 1.2, 1.2)
P1 = plane_in_box(N1, 0, LO, HI)               # a hexagon
P2 = plane_in_box(N2, 0, LO, HI)               # a rectangle
VIEW = (-25, 26)
EYE = Camera(*VIEW).eye
assert min(abs(n @ EYE) / np.linalg.norm(n) for n in (N1, N2)) > 0.5

ALT = ("Two planes through the origin in space that cross each other. Where they meet there is a line, drawn in "
       "colour, with the point 1/2 (1, 1, -2) marked on it.")


@figure("a1-intersection-planes", size=(WIDE, 2.5), view=VIEW, alt=ALT)
def meet(c):
    c.polygon3(P1, fill="accent", k=0.88, edge="muted")
    c.polygon3(P2, fill="ink", k=0.9, edge="muted")
    c.segment3(-0.6 * D, 0.6 * D, color="accent", width=style.CURVE)
    c.point(D / 2, r"\tfrac12(1, 1, -2)", pos="left", color="accent")
    c.label(max(P1, key=lambda p: c.P(p)[0] + c.P(p)[1]), r"x + y + z = 0", pos="right")
    c.label(max(P2, key=lambda p: c.P(p)[1]), r"x - y = 0", pos="above")
