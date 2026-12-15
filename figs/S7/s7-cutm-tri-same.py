"""S7, Chapter 7, fig:cutm-tri-same. Three triangles with the same base AB = 4 cm and their top corners on a line
parallel to AB, 3 cm above it. All three have the area 4 x 3 / 2 = 6 cm², even the one that leans far.

Method: the base is (0,0) to (4,0) in each panel; the top corners are at x = 1, 4 and 8 on the line y = 3. The asserts
check the areas.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, area, dim, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TOPS = [(1, 3), (4, 3), (8, 3)]
TRIS = [[(0, 0), (4, 0), t] for t in TOPS]
assert all(area(t) == 6 for t in TRIS)


@figure("s7-cutm-tri-same", size=(FULL, 1.35), panels=3, ratios=(1, 1, 1.6), share=True, alt="Three triangles, each with a base of 4 cm on a lower line and its top corner on an upper line 3 cm above, parallel to it. The first is acute, the second has a right angle, and the third leans far to the right. Each has an area of 6 square centimetres.")
def cutm_tri_same(a, b, c):
    for k, t, cap in zip((a, b, c), TRIS, ("acute", "right", "obtuse")):
        kid(k)
        k.segment((-0.5, 3), (max(4.5, t[2][0] + 0.5), 3), width=0.5, dash="dotted")
        k.segment((-0.5, 0), (max(4.5, t[2][0] + 0.5), 0), width=0.5)
        k.polygon(t, fill=LIGHT, width=0.9)
        dim(k, (0, 0), (4, 0), "4 cm", "below")
        k.text((t[2][0] / 3 + 4 / 3, 1.0), "6 cm²", size="small")
        k.caption = f"an {cap} triangle" if cap != "right" else "a right triangle"
