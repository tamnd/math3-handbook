"""S7, Chapter 10, fig:cubv-double. Double every edge of a cube and the volume is 8 times as big. (a) A cube with
edges of 1 cm: 1 cube. (b) Edges of 2 cm: 2 x 2 x 2 = 8 cubes. (c) Edges of 3 cm: 3 x 3 x 3 = 27 cubes.

Method: each cube is s7_cubv.block(n, n, n). The asserts check the counts 1, 8 and 27 and that 8 = 2 x 2 x 2.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cubv import block, cubes, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

C1, C2, C3 = block(1, 1, 1), block(2, 2, 2), block(3, 3, 3)
assert [len(c) for c in (C1, C2, C3)] == [1, 8, 27]
assert len(C2) == 8 * len(C1)


@figure("s7-cubv-double", size=(FULL * 0.7, 1.4), panels=3, ratios=(1.3, 2.5, 3.6), share=True, alt="Three cubes made of small cubes: one small cube, a cube with edges of 2 small cubes made of 8, and a cube with edges of 3 small cubes made of 27.")
def cubv_double(a, b, c):
    for p, s, cap in ((a, C1, "1 cube"), (b, C2, "8 cubes"), (c, C3, "27 cubes")):
        kid(p)
        cubes(p, s)
        p.caption = cap
