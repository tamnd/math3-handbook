"""S12, Chapter 9, fig:pyth-opening. A park in the shape of a rectangle of 40 m by 30 m. The path along two sides
goes from the gate A to the gate C, and a shorter path goes straight across, with an unknown length.

Method: one unit is 10 m. The code checks that the way along the sides is 70 m and that the way across is 50 m,
because 40^2 + 30^2 = 50^2; the figure shows a question mark, and the chapter finds the 50 m.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, LINE, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

W, H = 4.0, 3.0
A, B, C, D = (0.0, 0.0), (W, 0.0), (W, H), (0.0, H)
assert 10 * (W + H) == 70
assert abs(10 * dist2(A, C) ** 0.5 - 50) < 1e-9


@figure("s12-pyth-opening", size=(2.9, 2.2), alt="A rectangle of 40 m by 30 m for a park. A path runs along the bottom side and up the right side from gate A to gate C. A dashed path goes straight across from A to C, marked with a question mark.")
def opening(c):
    c.polygon([A, B, C, D], fill=LIGHT, color="ink", width=LINE)
    c.arrow((0.05, -0.18), (W - 0.05, -0.18), color="accent", width=1.4)
    c.arrow((W + 0.18, 0.05), (W + 0.18, H - 0.05), color="accent", width=1.4)
    c.segment(A, C, color="ink", width=1.2, dash="dashed")
    c.right_angle(B, A, C)
    c.point(A, "A", pos="below left")
    c.point(C, "C", pos="above right")
    c.text((W / 2, -0.45), "40 m", pos="below")
    c.text((W + 0.4, H / 2), "30 m", pos="right")
    c.label((W / 2 - 0.25, H / 2 + 0.2), "?", pos="above left")
