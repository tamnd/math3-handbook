"""S12, Chapter 10, fig:dist-opening. A harbour at H(-3, 1) and a ship at S(9, 6) on a map with a grid of 1 km. The
question of the chapter is the straight distance HS.

Method: the two points on the plane of the kit; the dashed segment is the way that the boat takes. The asserts check
the answer of the chapter, 13 km, from 12^2 + 5^2 = 169.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_dist import plane, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

H, S = (-3, 1), (9, 6)
assert dist2(H, S) == 169


@figure("s12-dist-opening", size=(3.9, 2.3), alt="A coordinate plane from -4 to 10 across and -1 to 7 up, with a grid of squares of 1 km. The harbour H is at (-3, 1) and the ship S at (9, 6). A dashed line joins them.")
def opening(c):
    P = plane(c, -4, 10, -1, 7, unit=0.4, every=2, halo=("y2",))
    c.segment(P(H), P(S), color="accent", width=1.4, dash="dashed")
    c.point(P(H), color="accent", r=2.4)
    c.point(P(S), color="accent", r=2.4)
    c.label(P(H), "H(-3, 1)", pos="above left", size="footnotesize")
    c.text(P(H), "harbour", pos="below left", size="footnotesize")
    c.label(P(S), "S(9, 6)", pos="above left", size="footnotesize")
    c.text(P(S), "ship", pos="below right", size="footnotesize")
