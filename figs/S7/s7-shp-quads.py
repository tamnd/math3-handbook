"""S7, Chapter 3, fig:shp-quads. The four new four sided shapes of Section 4, with the marks that tell them apart:
(a) a trapezoid, one pair of parallel sides (one arrow head each); (b) a parallelogram, two pairs of parallel sides
(one and two arrow heads) and opposite sides equal (one and two ticks); (c) a rhombus, two pairs of parallel sides
and four equal sides; (d) a kite, two pairs of equal sides that are next to each other.

Method: the shapes and their marks come from QUADS in s7_shp.py; check_marks() asserts that each mark tells the truth.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_shp import check_marks, frame, kid, marked  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

NAMES = ["trapezoid", "parallelogram", "rhombus", "kite"]
PLACE = {"trapezoid": (0.1, 0.25), "parallelogram": (0.05, 0.25), "rhombus": (0.25, 0.25), "kite": (0.35, 0.05)}
for n in NAMES:
    check_marks(n)


@figure("s7-shp-quads", size=(FULL, 1.2), panels=4, share=True, alt="Four shapes with marks. A trapezoid with arrow heads on its top and bottom sides. A parallelogram with arrow heads on both pairs of opposite sides and ticks on them. A rhombus with arrow heads on both pairs of opposite sides and one tick on every side. A kite with one tick on its two long sides and two ticks on its two short sides.")
def shp_quads(a, b, c, d):
    for k, name in zip((a, b, c, d), NAMES):
        kid(k, "normalsize")
        frame(k, 0.0, 0.0, 2.2, 1.5)
        marked(k, name, *PLACE[name])
        k.caption = name
