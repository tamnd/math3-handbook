"""F1, Chapter 4, fig:venn-two. The four operations on two sets inside a universe U, as shaded regions.

(a) the union of A and B, (b) the intersection, (c) the difference A minus B, (d) the complement of A in U. The
method: each region is built from arcs of the two circles by region_loops of _f1.py, and check_region tests the
shading against the definition on a grid of points.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import check_region, fill_outside, outlines, region_loops, shade  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

CIRCLES = [((0.0, 0.0), 1.0), ((1.15, 0.0), 1.0)]
BOX = (-1.35, 2.5, -1.3, 1.3)
for pat in ((True, False), (True, True), (False, True)):
    check_region(CIRCLES, pat, region_loops(CIRCLES, pat), BOX)

ALT = ("Four panels, each a frame U with two overlapping circles A and B. (a) both circles shaded; (b) only the "
       "overlap shaded; (c) the part of A outside B shaded; (d) everything in the frame outside A shaded.")


@figure("f1-venn-two", size=(FULL, 1.45), panels=4, alt=ALT)
def venn_two(a, b, c, d):
    shade(a, CIRCLES, (True, False))
    shade(a, CIRCLES, (True, True))
    shade(a, CIRCLES, (False, True))
    shade(b, CIRCLES, (True, True))
    shade(c, CIRCLES, (True, False))
    fill_outside(d, [CIRCLES[0]], BOX)
    for cv in (a, b, c, d):
        outlines(cv, CIRCLES, BOX, names=("A", "B", "U"), name_at=((-0.55, 0.62), (1.72, 0.62), (2.27, 1.07)))
    a.caption = r"$A \cup B$"
    b.caption = r"$A \cap B$"
    c.caption = r"$A \setminus B$"
    d.caption = r"$A^{c}$"
