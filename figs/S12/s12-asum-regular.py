"""S12, Chapter 2, fig:asum-regular. A regular pentagon, a regular hexagon and a regular octagon, with one interior
angle marked in each: 108, 120 and 135 degrees.

Method: the vertices come from regular() of the kit, with the first vertex at the bottom left. The code checks
each marked angle against (n - 2) x 180 / n.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import LIGHT, angle_at, direction, kid, mark, regular  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

NS = (5, 6, 8)
POLYS = [regular(n, r=1.0, start=-90 - 180 / n) for n in NS]
for n, P in zip(NS, POLYS):
    assert abs(angle_at(P[0], P[-1], P[1]) - (n - 2) * 180 / n) < 1e-9


@figure("s12-asum-regular", size=(WIDE, 1.7), panels=3, share=True, alt="A regular pentagon, a regular hexagon and a regular octagon. One interior angle of each is marked: 108 degrees, 120 degrees and 135 degrees.")
def asum_regular(*cs):
    for c, n, P in zip(cs, NS, POLYS):
        kid(c)
        c.polygon(P, color="ink", width=1.3, fill=LIGHT)
        size = round((n - 2) * 180 / n)
        mark(c, P[0], direction(P[0], P[1]), direction(P[0], P[-1]), label=rf"{size}^\circ", r=16, color="ink")
