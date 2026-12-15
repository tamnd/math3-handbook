"""S7, Chapter 5, fig:perim-l-shape. A garden in the shape of an L, with two sides not given. (a) The bottom is
10 m, the left side 7 m, the top 4 m and the right side 3 m; the two sides of the step are marked "?". (b) The
sides that go across at the top, 4 m and 6 m, together are as long as the bottom, 10 m. The sides that go up on
the right, 3 m and 4 m, together are as long as the left side, 7 m. The perimeter is 34 m.

Method: the corners come from the four given lengths; asserts check the two missing sides, the two sums and the
perimeter.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_perim import LIGHT, kid, perimeter, side_label, sides  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

BOTTOM, LEFT, TOP, RIGHT = 10, 7, 4, 3
L = [(0, 0), (BOTTOM, 0), (BOTTOM, RIGHT), (TOP, RIGHT), (TOP, LEFT), (0, LEFT)]
ACROSS, UP = BOTTOM - TOP, LEFT - RIGHT
assert sides(L) == [BOTTOM, RIGHT, ACROSS, UP, TOP, LEFT] and (ACROSS, UP) == (6, 4)
assert perimeter(L) == 2 * (BOTTOM + LEFT) == 34


@figure("s7-perim-l-shape", size=(FULL, 1.9), panels=2, alt="An L shaped garden. The bottom is 10 metres, the left side 7 metres, the top 4 metres and the right side 3 metres. The two sides of the step are 6 metres and 4 metres.")
def l_shape(a, b):
    labels_a = [f"{BOTTOM}\\text{{ m}}", f"{RIGHT}\\text{{ m}}", "?", "?", f"{TOP}\\text{{ m}}", f"{LEFT}\\text{{ m}}"]
    labels_b = labels_a[:2] + [f"{ACROSS}\\text{{ m}}", f"{UP}\\text{{ m}}"] + labels_a[4:]
    for c, labels in ((a, labels_a), (b, labels_b)):
        kid(c, "normalsize")
        c.polygon(L, fill=LIGHT, width=1.0)
        for p, q, t in zip(L, L[1:] + L[:1], labels):
            side_label(c, p, q, t, gap=5)
    for p, q in ((L[2], L[3]), (L[4], L[5]), (L[0], L[1])):
        b.segment(p, q, color="accent", width=2.6)
    for p, q in ((L[1], L[2]), (L[3], L[4]), (L[5], L[0])):
        b.segment(p, q, color="ink", width=2.4)
    a.caption = "two sides are missing"
    b.caption = "4 + 6 = 10 and 3 + 4 = 7"
