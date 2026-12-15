"""A2, Chapter 12, fig:wedge-gram. The area of the parallelogram on u and v is |u| times the height h.

u = (2.2, 0) and v = (0.9, 1.3) in the plane of the two vectors. The height is h = |v - (u.v / u.u) u| = 1.3, the
area is |u| h = 2.86, and the Gram determinant |u|^2 |v|^2 - (u.v)^2 is 2.86^2 = 8.1796. The program checks these
numbers.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style, tint

U = np.array([2.2, 0.0])
V = np.array([0.9, 1.3])
FOOT = (U @ V) / (U @ U) * U
H = np.linalg.norm(V - FOOT)
assert abs(H - 1.3) < 1e-12
GRAM = (U @ U) * (V @ V) - (U @ V) ** 2
assert abs(GRAM - 2.86 ** 2) < 1e-12 and abs(math.sqrt(GRAM) - np.linalg.norm(U) * H) < 1e-12

ALT = ("A parallelogram on u along the bottom and v leaning to the right. A dashed vertical segment from the tip of v "
       "down to the line of u is marked h, with a right-angle mark at its foot. The angle between u and v at the "
       "origin is marked theta.")


@figure("a2-wedge-gram", size=(HALF, 1.6), alt=ALT)
def gram(c):
    c.polygon([(0, 0), U, U + V, V], fill=tint("accent", 0.82), color="muted", width=style.CONSTR)
    c.arrow((0, 0), U, label="u", pos="below")
    c.arrow((0, 0), V, label="v", pos="left")
    c.segment(V, FOOT, color="ink", width=style.CTRL, dash="dashed")
    c.label((V + FOOT) / 2, "h", pos="right")
    c.right_angle(FOOT, U, V)
    c.angle((0, 0), U, V, label=r"\theta", r=14)
