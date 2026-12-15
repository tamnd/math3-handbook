"""D3, Chapter 6, fig:ecol-rotation. The rotation of a fan: each fan edge takes the color of the next one.

The fan is v0, v1, v2 at u, with the free colors in braces. Color 4 is free at u and at v2, so no path swap is
needed, and the rotation gives uv0 color 1, uv1 color 2 and uv2 color 4. The method: the program checks that the
coloring before is proper, that v0, v1, v2 is a fan, rotates it, and checks that the coloring after is proper and
colors every edge.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import draw_fan, free_colors, proper_edge  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

BEFORE = {("u", "v1"): 1, ("u", "v2"): 2, ("v0", "a0"): 3, ("v0", "b0"): 4, ("v1", "y"): 3, ("v1", "a1"): 4,
          ("v2", "a2"): 1, ("v2", "b2"): 3, ("y", "z"): 1}
FAN = ["v0", "v1", "v2"]
assert proper_edge(BEFORE)
assert all(BEFORE[("u", FAN[i + 1])] in free_colors(BEFORE, FAN[i]) for i in range(2))
assert 4 in free_colors(BEFORE, "u") and free_colors(BEFORE, "v2") == [4]
assert 4 not in free_colors(BEFORE, "v0") + free_colors(BEFORE, "v1")
AFTER = dict(BEFORE)
for i in range(2):
    AFTER[("u", FAN[i])] = BEFORE[("u", FAN[i + 1])]
AFTER[("u", "v2")] = 4
assert proper_edge(AFTER) and len(AFTER) == len(BEFORE) + 1

ALT = ("Two panels with the fan of u: edges from u to v0, v1, v2 and stubs at v0, v1, v2, with the free colors in "
       "braces. (a) Before: uv0 is dashed grey, uv1 has the first color and uv2 the second. (b) After: uv0 has the "
       "first color, uv1 the second and uv2 the fourth; the three fan edges are thick.")

FANE = {("u", "v0"), ("u", "v1"), ("u", "v2")}


@figure("d3-ecol-rotation", size=(WIDE, 1.9), panels=2, alt=ALT)
def rotation(a, b):
    draw_fan(a, BEFORE, thick=FANE)
    draw_fan(b, AFTER, thick=FANE)
    a.caption = "before"
    b.caption = "after the rotation"
