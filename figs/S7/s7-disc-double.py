"""S7, Chapter 9, fig:disc-double. What happens when the radius doubles. Circles of radius 1, 2 and 3 cm, each in
the square round it, drawn on squares of 1 cm. The squares round them hold 4, 16 and 36 small squares, and the
circles have areas 3.14, 12.56 and 28.26 square centimetres: twice the radius gives 4 times the area, and 3 times
the radius gives 9 times the area.

Method: the circle of radius r has centre (X0 + r, r), in the square from (X0, 0) to (X0 + 2r, 2r), side by side with
gaps. The asserts check the counts of small squares, the ratios of the areas, and that the squares do not overlap.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_disc import LIGHT, circ, close, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

RS = (1, 2, 3)
assert [(2 * r) ** 2 for r in RS] == [4, 16, 36]
assert close(circ(1), 3.14) and close(circ(2), 12.56) and close(circ(3), 28.26)
assert close(circ(2) / circ(1), 4) and close(circ(3) / circ(1), 9)


X0 = {1: 0, 2: 5, 3: 11}   # the left side of the square round each circle
assert X0[1] + 2 < X0[2] and X0[2] + 4 < X0[3]


@figure("s7-disc-double", size=(FULL, 1.5), alt="Three circles on squares of 1 cm, side by side. The first has a radius of 1 cm and sits in a square of 4 small squares. The second has a radius of 2 cm and sits in a square of 16 small squares. The third has a radius of 3 cm and sits in a square of 36 small squares.")
def disc_double(c):
    kid(c)
    for r in RS:
        x = X0[r]
        c.circle((x + r, r), r, fill=LIGHT, width=0.9)
        for k in range(1, 2 * r):              # the small squares of 1 cm, over the fill, so that they can be counted
            c.segment((x + k, 0), (x + k, 2 * r), color="muted", width=0.5)
            c.segment((x, k), (x + 2 * r, k), color="muted", width=0.5)
        c.polygon([(x, 0), (x + 2 * r, 0), (x + 2 * r, 2 * r), (x, 2 * r)], fill=None, width=0.9)
        c.segment((x + r, r), (x + 2 * r, r), width=0.9)
        c.point((x + r, r), r=1.3)
        c.text((x + r, 0), f"radius {r} cm", pos="below")
        c.text((x + r, 2 * r), f"{(2 * r) ** 2} squares", pos="above")
