"""S7, Chapter 5, fig:perim-push. The staircase trick. (a) A shape with steps at its top right corner, inside a
rectangle 6 cm by 5 cm (dashed). Arrows push each side that goes across up to the top, and each side that goes up
out to the right. (b) The pushed sides make the whole rectangle, so the shape and the rectangle have the same
perimeter: 2 x (6 + 5) = 22 cm.

Method: the corners are on whole centimetres. Asserts check that the across sides at the top add up to the width,
that the up sides on the right add up to the height, and that the perimeter is 22.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, grid, kid, perimeter, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

W, H = 6, 5
STAIR = [(0, 0), (W, 0), (W, 2), (4, 2), (4, 3), (3, 3), (3, H), (0, H)]
TOPS = [(STAIR[2], STAIR[3]), (STAIR[4], STAIR[5]), (STAIR[6], STAIR[7])]      # the sides across at the top
RIGHTS = [(STAIR[1], STAIR[2]), (STAIR[3], STAIR[4]), (STAIR[5], STAIR[6])]    # the sides up on the right
assert sum(abs(p[0] - q[0]) for p, q in TOPS) == W and all(p[1] == q[1] for p, q in TOPS)
assert sum(abs(p[1] - q[1]) for p, q in RIGHTS) == H and all(p[0] == q[0] for p, q in RIGHTS)
assert perimeter(STAIR) == 2 * (W + H) == 22


@figure("s7-perim-push", size=(FULL, 1.9), panels=2, alt="A shape with three steps at its top right corner inside a dashed rectangle 6 by 5 centimetres. Arrows push the steps up and to the right. In the second picture the pushed sides make the whole rectangle.")
def push(a, b):
    for c in (a, b):
        kid(c, "normalsize")
        grid(c, 0, 0, W, H, color="light", width=0.3)
        c.polygon(STAIR, fill=LIGHT, color=None)
    a.polygon(STAIR, width=1.0)
    rect(a, 0, 0, W, H, fill=None, color="muted", width=0.7, dash="dashed")
    for p, q in TOPS:
        a.segment(p, q, color="accent", width=2.4)
        if p[1] < H:
            m = (p[0] + q[0]) / 2
            a.arrow((m, p[1] + 0.12), (m, H - 0.12), color="accent", width=0.9)
    for p, q in RIGHTS:
        a.segment(p, q, color="ink", width=2.4)
        if p[0] < W:
            m = (p[1] + q[1]) / 2
            a.arrow((p[0] + 0.12, m), (W - 0.12, m), color="ink", width=0.9)
    a.caption = "push the steps up and out"
    b.segment((0, H), (W, H), color="accent", width=2.4)
    b.segment((W, 0), (W, H), color="ink", width=2.4)
    b.segment((0, 0), (W, 0), color="ink", width=1.0)
    b.segment((0, 0), (0, H), color="ink", width=1.0)
    b.label((W / 2, 0), "6\\text{ cm}", pos="below", gap=4)
    b.label((W, H / 2), "5\\text{ cm}", pos="right", gap=4)
    b.caption = "the whole rectangle: 22 cm"
