"""S12, Chapter 11, fig:cyl-half-box. (a) A box 4 by 3 by 2 cut by the upright plane through a diagonal of its base.
(b) The two pieces pulled apart: two equal triangular prisms, each with half the volume of the box.

Method: the box and the pieces come from s12kit_cyl.prism(). The cut is the rectangle over the diagonal, in the tint
CUT. In (b) the piece farther from the reader is moved away from the cut, at a right angle to it, and drawn first.
The code checks that each triangle is half of the rectangle and that the two pieces have equal volumes.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import CUT, D, dim, poly_area, prism, proj  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

L, W, H = 4.0, 3.0, 2.0
RECT = [(0, 0, 0), (L, 0, 0), (L, W, 0), (0, W, 0)]
T1 = [(0, 0, 0), (L, 0, 0), (0, W, 0)]
T2 = [(L, 0, 0), (L, W, 0), (0, W, 0)]
assert abs(poly_area(T1) - poly_area(RECT) / 2) < 1e-12 and abs(poly_area(T2) - poly_area(T1)) < 1e-12
assert abs(poly_area(T1) * H - L * W * H / 2) < 1e-12
GAP = np.array([0.6, 0.8, 0.0]) * 0.9


@figure("s12-cyl-half-box", size=(WIDE, 1.9), panels=2, alt="Two panels. In the first, a box 4 units long, 3 wide and 2 high, cut by an upright plane through the diagonal of its bottom face. In the second, the two pieces are pulled apart. Each piece is a prism with a right triangle at each end.")
def half_box(a, b):
    prism(a, RECT, (0, 0, H))
    cut = [(L, 0, 0), (0, W, 0), (0, W, H), (L, 0, H)]
    a.polygon([proj(p) for p in cut], fill=CUT, width=0.6)
    dim(a, (0, 0, 0), (L, 0, 0), "4", pos="below")
    dim(a, (L, 0, 0), (L, W, 0), "3", pos="below right")
    dim(a, (0, 0, 0), (0, 0, H), "2", pos="left")
    a.caption = "cut along a diagonal"
    near, far = (T1, T2) if np.mean(T1, axis=0) @ D > np.mean(T2, axis=0) @ D else (T2, T1)
    prism(b, [tuple(np.add(p, GAP)) for p in far], (0, 0, H))
    prism(b, near, (0, 0, H))
    b.caption = "two equal prisms"
