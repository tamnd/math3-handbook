"""G2, Chapter 6, fig:cnq-reflective. The reflective property of the ellipse and of the parabola.

Left: the ellipse x^2/4 + y^2 = 1 with foci (+-sqrt(3), 0). At P the tangent makes equal angles with PF1 and PF2.
Right: the parabola y = x^2/4 with focus (0, 1). At P a vertical ray and the segment PF make equal angles with the
tangent. The program checks both equalities of angles.
"""

import numpy as np
from cnqkit import trace

from mhb.figlib import FULL, figure, style


def ang(u, v):
    return np.degrees(np.arccos(np.dot(u, v) / np.linalg.norm(u) / np.linalg.norm(v)))


# the ellipse
EBOX = (-2.6, 2.6, -1.3, 1.6)
F1, F2 = np.array([-np.sqrt(3), 0]), np.array([np.sqrt(3), 0])
t = np.radians(65)
PE = np.array([2 * np.cos(t), np.sin(t)])
TE = np.array([-2 * np.sin(t), np.cos(t)])
TE /= np.linalg.norm(TE)
assert abs(ang(F1 - PE, -TE) - ang(F2 - PE, TE)) < 1e-9
# the parabola
PBOX = (-2.6, 2.6, -0.4, 2.5)
F = np.array([0.0, 1.0])
x = 1.7
PP = np.array([x, x * x / 4])
TP = np.array([1, x / 2]) / np.hypot(1, x / 2)
assert abs(ang(np.array([0, 1.0]), TP) - ang(F - PP, -TP)) < 1e-9

ALT = ("Left: an ellipse with foci F1 and F2 on its long axis, a point P on the upper arc, the tangent line at P "
       "and the segments PF1 and PF2, which make equal angles with the tangent. Right: a parabola opening up with "
       "focus F, a vertical ray coming down to a point P, the segment PF and the tangent at P, with equal angles "
       "marked.")


@figure("g2-cnq-reflective", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def reflective(a, b):
    a.view(*EBOX)
    for piece in trace((0.25, 0, 1, 0, 0, -1), EBOX):
        a.curve(piece)
    a.line(PE - 2 * TE, PE + 2 * TE)
    a.segment(PE, F1)
    a.segment(PE, F2)
    a.angle(PE, F2, PE - TE, r=12)
    a.angle(PE, PE + TE, F1, r=12)
    a.point(F1, "F_1", pos="below")
    a.point(F2, "F_2", pos="below", halo=True)
    a.point(PE, "P", pos="above")
    a.caption = "ellipse"
    b.view(*PBOX)
    for piece in trace((0.25, 0, 0, 0, -0.5, 0), PBOX):
        b.curve(piece)
    b.line(PP - 2 * TP, PP + 1.2 * TP)
    top = PP + np.array([0, 1.6])
    b.path([top, PP], arrow="->", color="ink", width=style.VECTOR)
    b.segment(PP, F)
    b.angle(PP, PP + TP, top, r=12)
    b.angle(PP, F, PP - TP, r=12)
    b.point(F, "F", pos="left")
    b.point(PP, "P", pos="right")
    b.caption = "parabola"
