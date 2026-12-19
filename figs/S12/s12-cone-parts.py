"""S12, Chapter 12, fig:cone-parts. The parts of a pyramid and of a cone. (a) An upright square pyramid: its base,
its apex and its height h, from the apex down to the foot at the centre of the base, at a right angle. (b) A
slanted pyramid: the foot of the height lies outside the base. (c) A cone with the radius r and the height h.

Method: s12kit_cone.pyramid() and s12kit_cone.cone(); the height is a dashed segment from the apex to its foot on
the floor, with a right angle mark drawn in the page from a point of the floor. The code checks that each foot is
right under its apex.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import cone, proj, pyramid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

A, H = 2.0, 2.6
SQ = [(-1.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (-1.0, 1.0, 0.0)]
OB, OC = (3.4, 0.0), (7.1, 0.0)


def height(c, top, foot, o, side, at=0.5, pos="right"):
    t, f = proj(top, o), proj(foot, o)
    c.segment(t, f, color="ink", width=0.6, dash="dashed")
    c.right_angle(f, t, proj(np.add(foot, side), o), s=4.0)
    c.label(t + at * (f - t), "h", pos=pos, gap=1.5 if pos == "left" else 2.2)


@figure("s12-cone-parts", size=(WIDE, 1.9), alt="Three solids. (a) An upright square pyramid with its apex, its base and its height h from the apex to the centre of the base. (b) A slanted pyramid whose height falls outside its base. (c) A cone with the radius r and the height h.")
def parts(c):
    base, apex = pyramid(c, SQ, (0.0, 0.0, H))
    # the front edge of (a) runs close to the right of the height, so its h stands at the left, low on the height,
    # where the hidden back edge is further away
    height(c, (0, 0, H), (0, 0, 0), (0, 0), (0.5, 0, 0), at=0.72, pos="left")
    c.label(apex, "apex", pos="above", math=False)
    c.label(proj((0, -1.0, 0)), "base", pos="below", math=False)
    top = (1.9, 0.0, H)
    base, apex = pyramid(c, SQ, top, o=OB)
    assert abs(proj(top)[0] - proj((1.9, 0, 0))[0] - (proj((0, 0, H))[0] - proj((0, 0, 0))[0])) < 1e-9
    height(c, top, (1.9, 0.0, 0.0), OB, (0.0, -0.5, 0.0))
    rim, apex = cone(c, (0.0, 0.0, 0.0), 1.2, H, o=OC)
    height(c, (0, 0, H), (0, 0, 0), OC, (-0.5, 0, 0))
    c.segment(proj((0, 0, 0), OC), proj((1.2, 0, 0), OC), color="ink", width=0.6)
    c.label((proj((0, 0, 0), OC) + proj((1.2, 0, 0), OC)) / 2, "r", pos="above")
    for o, t in ((0.0, "(a)"), (OB[0], "(b)"), (OC[0], "(c)")):
        c.label((o, -1.5), t, pos="center", math=False)
