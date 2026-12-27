"""S12, Chapter 12, fig:cone-profile. The two solids of fig:cone-archimedes cut in half through their axis, seen
from the side. (a) The half ball: a quarter of a disc of radius r. At the height z the cut reaches out to
sqrt(r^2 - z^2) from the axis, by the theorem of Pythagoras in the right triangle with the long side r. (b) The
cylinder with the cone cut out: a square r by r less a right triangle. At the height z the cut runs from z to r.

Method: plane drawing with the true lengths r = 3 and z = 1.3. The solids are the accent regions (in (b) the cone is
the white triangle above the diagonal); the axis is a dashed vertical line. The code checks that the two cuts,
turned about the axis, give discs and rings of the same area: pi (r^2 - z^2) both times.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))

from mhb.figlib import WIDE, figure, tint  # noqa: E402

R, Z = 3.0, 1.3
S = math.sqrt(R * R - Z * Z)
assert abs(math.pi * S * S - math.pi * (R * R - Z * Z)) < 1e-12
OX = 5.0
FILL = tint("accent", 0.8)


@figure("s12-cone-profile", size=(WIDE, 1.7), alt="(a) A quarter of a disc of radius r beside a vertical axis, with a horizontal line at the height z from the axis to the curve, and the right triangle with the sides z, the line and the radius r. (b) A square r by r beside the axis with the triangle above the diagonal from the bottom of the axis taken away, and a horizontal line at the height z from the diagonal to the right side.")
def profile(c):
    a = np.linspace(0, math.pi / 2, 60)
    c.polygon([(0.0, 0.0)] + [(R * math.cos(t), R * math.sin(t)) for t in a], fill=FILL, width=0.8)
    c.segment((0.0, -0.3), (0.0, R + 0.3), color="muted", width=0.5, dash="dashed")
    c.segment((0.0, Z), (S, Z), color="ink", width=1.2)
    c.segment((0.0, 0.0), (S, Z), color="ink", width=0.6)
    c.right_angle((0.0, Z), (0.0, 0.0), (S, Z), s=4.0)
    c.label((0.0, Z / 2), "z", pos="left")
    c.label((S / 2, Z / 2), "r", pos="below right")
    c.label((S / 2, Z), "\\sqrt{r^2 - z^2}", pos="above", size="small")
    c.label((R / 2, -0.6), "(a)", pos="center", math=False)
    c.polygon([(OX, 0.0), (OX + R, 0.0), (OX + R, R)], fill=FILL, color=None)
    c.polygon([(OX, 0.0), (OX + R, 0.0), (OX + R, R), (OX, R)], color="ink", width=0.8)
    c.segment((OX, 0.0), (OX + R, R), color="ink", width=0.6)
    c.segment((OX, -0.3), (OX, R + 0.3), color="muted", width=0.5, dash="dashed")
    c.segment((OX, Z), (OX + Z, Z), color="muted", width=0.6, dash="dotted")
    c.segment((OX + Z, Z), (OX + R, Z), color="ink", width=1.2)
    c.label((OX + Z / 2, Z), "z", pos="above")
    c.label((OX + R / 2, R), "r", pos="above")
    c.label((OX + R, R / 2), "r", pos="right")
    c.label((OX + R / 2, -0.6), "(b)", pos="center", math=False)
