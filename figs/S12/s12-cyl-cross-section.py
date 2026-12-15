"""S12, Chapter 11, fig:cyl-cross-section. Cross-sections parallel to the base. (a) A prism with a regular pentagon
as its base, cut by a flat plane at one third of its height: the cut is a pentagon equal to the base. (b) A cylinder
cut in the same way: the cut is a circle with the radius of the base.

Method: the solids come from s12kit_cyl.prism() and s12kit_cyl.cylinder(), drawn as if made of glass. The cut is
the base moved up by the height of the plane, filled in the strong tint CUT; a muted parallelogram shows the plane.
The code checks that the cut of the prism has the area of the base.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import CUT, cylinder, ellipse, poly_area, prism, proj  # noqa: E402

from mhb.figlib import WIDE, figure, tint  # noqa: E402

R, H, Z = 1.3, 2.4, 0.9
PENT = [(R * math.cos(math.radians(90 + 72 * k)), R * math.sin(math.radians(90 + 72 * k)), 0.0) for k in range(5)]
SECTION = [(x, y, Z) for x, y, _ in PENT]
assert abs(poly_area(PENT) - poly_area(SECTION)) < 1e-12
GLASS = (tint("accent", 0.93), tint("accent", 0.8), tint("accent", 0.88))
PLANE = [(-2.0, -2.0, Z), (2.0, -2.0, Z), (2.0, 2.0, Z), (-2.0, 2.0, Z)]


@figure("s12-cyl-cross-section", size=(WIDE, 2.1), panels=2, alt="Two solids cut by a flat plane parallel to the base. In the first, a prism with a pentagon at each end; the cut, shaded dark, is a pentagon equal to the ends. In the second, a cylinder; the cut is a circle equal to the ends.")
def cross_section(a, b):
    prism(a, PENT, (0, 0, H), colors=GLASS)
    a.polygon([proj(p) for p in PLANE], color="muted", width=0.4, dash="dashed")
    a.polygon([proj(p) for p in SECTION], fill=CUT, width=0.8)
    a.caption = "a pentagon"
    cylinder(b, (0, 0, 0), 1.1, H, colors=GLASS)
    b.polygon([proj(p) for p in PLANE], color="muted", width=0.4, dash="dashed")
    b.polygon(ellipse((0, 0, Z), 1.1), fill=CUT, width=0.8)
    b.caption = "a circle"
