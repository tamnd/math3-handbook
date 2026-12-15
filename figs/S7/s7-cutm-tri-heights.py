"""S7, Chapter 7, fig:cutm-tri-heights. Where the height of a triangle falls, for the base at the bottom. (a) An
acute triangle: the height from the top corner is inside. (b) A right triangle: the height is the upright side. (c)
An obtuse triangle: the height falls outside, onto the base drawn longer (dotted).

Method: (a) (0,0), (6,0), (2,4); (b) (0,0), (5,0), (0,4); (c) (0,0), (4,0), (6,3). The asserts check which kind of
triangle each one is and where the foot of the height lies.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_cutm import LIGHT, foot, height, kid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

T1 = [(0, 0), (6, 0), (2, 4)]
T2 = [(0, 0), (5, 0), (0, 4)]
T3 = [(0, 0), (4, 0), (6, 3)]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def angles_sign(t):
    out = []
    for i in range(3):
        p, q, r = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        out.append(dot((q[0] - p[0], q[1] - p[1]), (r[0] - p[0], r[1] - p[1])))
    return out


assert all(s > 0 for s in angles_sign(T1))
assert 0 in angles_sign(T2)
assert any(s < 0 for s in angles_sign(T3))
assert 0 < foot(T1[2], T1[0], T1[1])[0] < 6
assert foot(T2[2], T2[0], T2[1]) == (0, 0)
assert foot(T3[2], T3[0], T3[1])[0] == 6 > 4


@figure("s7-cutm-tri-heights", size=(FULL, 1.5), panels=3, share=True, alt="Three triangles with the base at the bottom and a dashed height from the top corner. (a) An acute triangle: the height is inside it. (b) A right triangle: the height is its upright side. (c) An obtuse triangle: the base is drawn longer with dots, and the height falls outside the triangle onto this longer line.")
def cutm_tri_heights(a, b, c):
    for k, t in ((a, T1), (b, T2), (c, T3)):
        kid(k)
        k.polygon(t, fill=LIGHT, width=0.9)
    height(a, (2, 4), (2, 0), (6, 0))
    a.caption = "an acute triangle"
    b.segment((0, 0), (0, 4), width=0.7, dash="dashed")
    b.right_angle((0, 0), (5, 0), (0, 4), s=5)
    b.caption = "a right triangle"
    c.segment((4, 0), (6.6, 0), width=0.6, dash="dotted")
    height(c, (6, 3), (6, 0), (4, 0))
    c.caption = "an obtuse triangle"
