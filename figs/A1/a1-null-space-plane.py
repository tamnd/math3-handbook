"""A1, Chapter 4, fig:null-space-plane. The null space of A = [1 2 -1] is the plane x + 2y - z = 0.

The plane is drawn as a patch round 0, with the special solutions s1 = (-2, 1, 0) and s2 = (1, 0, 1) inside it and
the row r = (1, 2, -1) of A standing on it at a right angle. The method: the program checks A s1 = A s2 = 0 and
r . s = 0 for both, so that the plane through s1 and s2 is the null space and r is normal to it.
"""

import numpy as np

from mhb.figlib import WIDE, figure
from mhb.figlib.geom import plane_patch

ROW = np.array([1, 2, -1])
S1, S2 = np.array([-2, 1, 0]), np.array([1, 0, 1])
assert ROW @ S1 == 0 and ROW @ S2 == 0
assert np.any(np.cross(S1, S2) != 0)
O = np.zeros(3)
R = ROW / np.linalg.norm(ROW) * 1.6           # the row, drawn shorter so that it fits
PATCH = plane_patch(ROW, 0, O, half=(2.2, 1.6), along=S1)
VIEW = (0, 18)                                 # the plane seen at a slant, so that r stands out of it

ALT = ("A tilted plane through the origin in space with two arrows lying in it, s1 and s2, "
       "and a third arrow, the row of A, standing on the plane at a right angle.")


@figure("a1-null-space-plane", size=(WIDE, 2.5), view=VIEW, alt=ALT)
def null_plane(c):
    c.polygon3(PATCH, k=0.86, edge="accent")
    c.axes3(1.8)
    c.arrow3(O, S1, label=r"\mathbf{s}_1", pos="above left")
    c.arrow3(O, S2, label=r"\mathbf{s}_2", pos="right")
    c.arrow3(O, R, color="accent", label=r"\mathbf{r} = (1, 2, -1)", pos="below")
    c.label(max(PATCH, key=lambda p: c.P(p)[1]), r"N(A)", pos="above", color="accent")
