"""S12, Chapter 9, fig:pyth-spiral. The root spiral. Start with a right triangle with the legs 1 and 1; on its
hypotenuse put a right triangle with the other leg 1, and go on. The hypotenuses have the lengths sqrt(2), sqrt(3),
..., sqrt(10).

Method: each new outer point is the last one plus a step of length 1 at a right angle to the last spoke,
counterclockwise. The code checks that the n-th spoke has the square length n + 1 and that each new leg is
perpendicular to its spoke.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_pyth import LIGHT, LINE, MID, dist2  # noqa: E402

from mhb.figlib import figure  # noqa: E402

O = np.array([0.0, 0.0])
pts = [np.array([1.0, 0.0])]
for n in range(1, 10):
    p = pts[-1]
    step = np.array([-p[1], p[0]]) / np.hypot(*p)
    assert abs(step @ p) < 1e-9
    pts.append(p + step)
for n, p in enumerate(pts, start=1):
    assert abs(dist2(O, p) - n) < 1e-9


@figure("s12-pyth-spiral", size=(2.6, 2.4), alt="A spiral of right triangles round a centre point. The first triangle has the legs 1 and 1. Each next triangle has the hypotenuse of the last one as a leg and 1 as the other leg. The spokes from the centre have the lengths square root of 2 up to square root of 10.")
def spiral(c):
    for n in range(9):
        p, q = pts[n], pts[n + 1]
        c.polygon([tuple(O), tuple(p), tuple(q)], fill=LIGHT if n % 2 else MID, color="ink", width=LINE)
        c.right_angle(tuple(p), tuple(O), tuple(q), s=3.5)
    c.label((0.5, 0.0), "1", pos="below")
    for n in range(1, 10):
        q = pts[n]
        c.label(tuple(q), rf"\sqrt{{{n + 1}}}", pos=float(np.degrees(np.arctan2(q[1], q[0]))), size="footnotesize")
