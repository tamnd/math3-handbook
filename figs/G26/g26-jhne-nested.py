"""G26, Chapter 9, fig:jhne-nested. The square between its John ellipse B and the disc sqrt(2) B.

The program checks that the unit circle touches the four sides of [-1, 1]^2 at +-e_1 and +-e_2 and that the circle of
radius sqrt(2) passes through the four corners.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

SQ = np.array([[-1.0, -1.0], [1.0, -1.0], [1.0, 1.0], [-1.0, 1.0]])
E = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, 0.0], [0.0, -1.0]])
assert np.allclose(np.linalg.norm(SQ, axis=1), math.sqrt(2))
assert np.allclose(np.max(np.abs(E), axis=1), 1)

ALT = ("A square with an inscribed circle and a circumscribed circle. The inner circle touches the middle points of "
       "the four sides, and the outer circle, of radius square root of 2, passes through the four corners.")


@figure("g26-jhne-nested", size=(WIDE, 2.4), alt=ALT)
def nested(c):
    c.circle((0, 0), math.sqrt(2), color="muted", width=0.7)
    c.region(SQ, color="light", edge="ink")
    c.circle((0, 0), 1.0, color="accent")
    c.points(E)
    c.points(SQ)
    c.label((0, 0), "B", pos="center")
    c.label((0.83, 0.83), "K", pos="center")
    c.label((-1.25, 0.72), r"\sqrt{2}\,B", pos="left")
