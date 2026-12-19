"""A2, Chapter 12, fig:wedge-projections. The coefficients of u ^ v in R^3 are the signed areas of the shadows.

u = (1, 2, 0) and v = (0, 1, 3) give u ^ v = 1 e1 ^ e2 + 3 e1 ^ e3 + 6 e2 ^ e3. The program projects the parallelogram
on u and v to the three coordinate planes and checks that the shadows have the areas 1, 3 and 6, and that the area of
the parallelogram is sqrt(1 + 9 + 36) = sqrt(46), the length of the cross product u x v.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure, style

U = np.array([1.0, 2.0, 0.0])
V = np.array([0.0, 1.0, 3.0])
PL = {(i, j): U[i] * V[j] - U[j] * V[i] for i, j in itertools.combinations(range(3), 2)}
assert PL == {(0, 1): 1.0, (0, 2): 3.0, (1, 2): 6.0}
assert abs(np.linalg.norm(np.cross(U, V)) - math.sqrt(46)) < 1e-12
assert abs(sum(p * p for p in PL.values()) - 46) < 1e-12
CORNERS = [np.zeros(3), U, U + V, V]


def shadow(drop):
    """The parallelogram with the coordinate `drop` set to 0."""
    out = []
    for p in CORNERS:
        q = p.copy()
        q[drop] = 0.0
        out.append(q)
    return out


ALT = ("Three panels, each with the coordinate axes in space and the tilted parallelogram spanned by u = (1, 2, 0) "
       "and v = (0, 1, 3) drawn in outline. In each panel the shadow of the parallelogram on one coordinate plane is "
       "shaded and marked with its area: 1 on the plane xy, 3 on the plane xz, 6 on the plane yz.")

PANELS = ((2, "1", r"on the plane $xy$: area 1"), (1, "3", r"on the plane $xz$: area 3"),
          (0, "6", r"on the plane $yz$: area 6"))


@figure("a2-wedge-projections", size=(FULL, 2.1), panels=3, view=(-35, 22), alt=ALT)
def projections(*cs):
    for c, (drop, area, cap) in zip(cs, PANELS, strict=True):
        c.axes3(length=(1.6, 3.4, 3.4), labels=("x", "y", "z"))
        pts = shadow(drop)
        c.polygon3(pts, fill="accent", k=0.6, opacity=0.85, edge="accent")
        # the shadow on the plane xy is too thin to hold its number, so that number goes below it
        c.label(sum(pts) / 4, area, pos="below" if drop == 2 else "center", size="footnotesize")
        for i in range(4):
            c.segment3(CORNERS[i], CORNERS[(i + 1) % 4], color="ink", width=style.CTRL, dash="dashed")
            if drop != 0 or i:
                c.segment3(CORNERS[i], pts[i], color="muted", width=0.3, dash="dotted")
        c.caption = cap
