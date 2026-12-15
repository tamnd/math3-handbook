"""S4, front matter, fig:s4-front-places. The two pictures of place value in S4: (a) base ten blocks, a small cube
(1), a rod (10), a flat (100) and a big cube (1000), with "x 10" between neighbours; (b) a place value chart for
3 040 500 with the places in three groups of three: millions, thousands and ones.

Method: each block is drawn from its count of small cubes along each edge (1, 10, 10 x 10, 10 x 10 x 10), and the
code checks that each block holds 10 of the block before it. The digits of (b) come from groups(3040500), and the
code checks that the groups put back together give the number.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_front import big_cube, cube, flat, groups, grouped_chart, rod, width  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

U = 0.13
SIZES = [(1, 1, 1), (1, 10, 1), (10, 10, 1), (10, 10, 10)]
VALUES = [a * b * d for a, b, d in SIZES]
assert VALUES == [1, 10, 100, 1000]
assert all(VALUES[i + 1] == 10 * VALUES[i] for i in range(3))
N = 3040500
assert groups(N) == ["3", "040", "500"]


@figure("s4-front-places", size=(FULL, 2.3), panels=2, ratios=(1.35, 1), share=False, alt="Base ten blocks for 1, 10, 100 and 1000, each block ten of the one before it, and a place value chart for 3 040 500 with the places in groups of three: millions, thousands and ones.")
def front_places(a, b):
    kid(a)
    kid(b)
    x = 0.0
    draw = [cube, rod, flat, big_cube]
    for i, f in enumerate(draw):
        w = f(a, x, 0.0, U)
        a.label((x + w / 2 - 0.05, -0.32), str(VALUES[i]), pos="center", size="large")
        nxt = x + w + 0.75
        if i < 3:
            a.text(((x + w + nxt) / 2, 0.75), "$\\times 10$", pos="center", size="normalsize", color="accent")
        x = nxt
    a.caption = "base ten blocks"
    grouped_chart(b, N, at=(0.0, 0.3))
    b.caption = "place value chart"
