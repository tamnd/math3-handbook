"""S12, Chapter 9, fig:pyth-shortest. The shortest way from a point P to a line l. H is the foot of the
perpendicular from P, and Q is another point of l. The triangle PHQ has a right angle at H, so PQ is its hypotenuse
and is longer than PH.

Method: l is the x-axis, P = (1.5, 1.6), H = (1.5, 0) and Q = (3.6, 0). The code checks PQ^2 = PH^2 + HQ^2 and
PQ > PH.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2, tri  # noqa: E402

from mhb.figlib import figure  # noqa: E402

P, H, Q = (1.5, 1.6), (1.5, 0.0), (3.6, 0.0)
assert abs(dist2(P, Q) - dist2(P, H) - dist2(H, Q)) < 1e-9
assert dist2(P, Q) > dist2(P, H)


@figure("s12-pyth-shortest", size=(2.6, 1.4), alt="A horizontal line l and a point P above it. A segment goes straight down from P to the point H of the line, at a right angle. A second segment goes from P to another point Q of the line, further to the right.")
def shortest(c):
    tri(c, [P, H, Q], fill=LIGHT)
    c.segment((0.0, 0.0), (4.4, 0.0), color="ink", width=0.8)
    c.segment(P, H, color="accent", width=1.6)
    c.right_angle(H, Q, P)
    c.point(P, "P", pos="above")
    c.point(H, "H", pos="below")
    c.point(Q, "Q", pos="below")
    c.label((4.4, 0.0), "l", pos="above")
