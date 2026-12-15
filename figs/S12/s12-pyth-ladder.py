"""S12, Chapter 9, fig:pyth-ladder. A ladder of 5 m leans on a wall. Its foot is 1.4 m from the wall, and its top
is at the unknown height h.

Method: drawn to scale, with the top at the height 4.8 m that the example finds: 1.4^2 + 4.8^2 = 1.96 + 23.04 = 25.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

F, W, T = (1.4, 0.0), (0.0, 0.0), (0.0, 4.8)
assert abs(dist2(F, T) - 25) < 1e-9


@figure("s12-pyth-ladder", size=(1.9, 2.4), alt="A wall on the left and the ground at the bottom. A ladder of 5 m goes from the ground, 1.4 m from the wall, up to the wall at the height h. The wall meets the ground at a right angle.")
def ladder(c):
    c.polygon([(-0.4, -0.25), (0.0, -0.25), (0.0, 5.3), (-0.4, 5.3)], fill=LIGHT, color="ink", width=0.6)
    c.segment((0.0, 0.0), (2.4, 0.0), color="ink", width=0.8)
    c.segment(F, T, color="accent", width=2.2)
    c.right_angle(W, F, T, s=7)
    c.text((0.78, 2.5), "5 m", pos="right")
    c.text((0.7, 0.0), "1.4 m", pos="below")
    c.label((0.0, 2.4), "h", pos="right")
