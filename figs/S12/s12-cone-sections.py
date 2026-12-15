"""S12, Chapter 12, fig:cone-sections. A plane parallel to the base cuts a square pyramid. The pyramid has the height
h, and the plane is at the height z above the base, so h - z below the apex. The cut (dark) is a smaller copy of
the base.

Method: s12kit_cone.pyramid() in glass colours; the cut is the base shrunk toward the foot of the height by the
factor k = (h - z)/h and lifted to the height z. Muted bars on the right measure h - z and z. The code checks that
each corner of the cut lies on the edge from the apex to a corner of the base.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import CUT, GLASS, proj, pyramid  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

H, Z = 3.0, 1.2
K = (H - Z) / H
SQ = [np.array(p) for p in ((-1.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0), (-1.0, 1.0, 0.0))]
APEX = np.array([0.0, 0.0, H])
CUTS = [np.array([K * p[0], K * p[1], Z]) for p in SQ]
for p, q in zip(SQ, CUTS):
    t = (q[2] - p[2]) / (APEX[2] - p[2])
    assert np.allclose(p + t * (APEX - p), q)


@figure("s12-cone-sections", size=(WIDE, 2.0), alt="A square pyramid of height h cut by a plane parallel to its base at the height z. The cut is a dark square, smaller than the base. Bars at the side measure z from the base to the cut and h minus z from the cut to the apex.")
def sections(c):
    pyramid(c, SQ, APEX, colors=GLASS)
    c.polygon([proj(p) for p in CUTS], fill=CUT, width=0.8)
    c.segment(proj(APEX), proj((0, 0, 0)), color="muted", width=0.5, dash="dashed")
    x = proj((1.0, -1.0, 0))[0] + 0.7
    y0, y1, y2 = proj((0, 0, 0))[1], proj((0, 0, Z))[1], proj(APEX)[1]
    c.segment((x, y0), (x, y2), color="muted", width=0.5)
    for y in (y0, y1, y2):
        c.segment((x - 0.1, y), (x + 0.1, y), color="muted", width=0.5)
        c.segment((x - 0.1, y), (proj((0, 0, 0))[0], y), color="muted", width=0.3, dash="dotted")
    c.label((x, (y0 + y1) / 2), "z", pos="right")
    c.label((x, (y1 + y2) / 2), "h - z", pos="right")
    c.label(proj((0, -1.0, 0)), "base", pos="below", math=False)
