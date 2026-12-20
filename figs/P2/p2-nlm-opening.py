"""P2, Chapter 12, fig:nlm-opening (index.md). Two nested fits of the same data, as projections.

The data are y = (1, 3, 2), the plane L is spanned by 1 = (1, 1, 1) and x = (1, 2, 3), and L_0 is the line of 1. The
projection onto L is y-hat = (1.5, 2, 2.5) and the projection onto L_0 is y-hat_0 = (2, 2, 2). The program checks
RSS = 1.5, RSS_0 = 2, the leg |y-hat - y-hat_0|^2 = 0.5, and the two right angles. The plane L is laid flat by an
orthogonal map, so the picture keeps lengths and right angles.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

ONE, XC = np.array([1.0, 1, 1]), np.array([1.0, 2, 3])
Y = np.array([1.0, 3, 2])
YH = np.column_stack([ONE, XC]) @ np.linalg.lstsq(np.column_stack([ONE, XC]), Y, rcond=None)[0]
Y0 = ONE * Y.mean()
assert np.allclose(YH, [1.5, 2, 2.5]) and np.allclose(Y0, [2, 2, 2])
RSS, RSS0, LEG = (Y - YH) @ (Y - YH), (Y - Y0) @ (Y - Y0), (YH - Y0) @ (YH - Y0)
assert abs(RSS - 1.5) < 1e-12 and abs(RSS0 - 2) < 1e-12 and abs(LEG - 0.5) < 1e-12
assert abs((Y - YH) @ ONE) < 1e-12 and abs((Y - YH) @ XC) < 1e-12 and abs((YH - Y0) @ ONE) < 1e-12


def unit(v):
    return v / np.linalg.norm(v)


F1 = unit(ONE)
F2 = unit(XC - (XC @ F1) * F1)
F3 = -np.cross(F1, F2)
M = np.array([F1, F2, F3])


def F(v):
    return M @ np.asarray(v, float)


C = YH * 0.55
H1, H2 = 2.7, 1.5
PATCH = [C - H1 * F1 - H2 * F2, C + H1 * F1 - H2 * F2, C + H1 * F1 + H2 * F2, C - H1 * F1 + H2 * F2]
assert F(Y - YH)[2] > 0
ALT = ("A tilted plane L through the origin with a line L_0 in it. An arrow y leaves the plane. Its foot in the plane "
       "is y-hat, and its foot on the line is y-hat_0. The segment from y-hat_0 to y-hat lies in the plane and meets "
       "the line at a right angle, and the segment from y-hat to y meets the plane at a right angle.")


@figure("p2-nlm-opening", size=(FULL, 2.5), view=(-62, 30), alt=ALT)
def opening(c):
    c.polygon3([F(q) for q in PATCH], fill="series1", k=0.9, edge="muted")
    c.label(F(PATCH[2]), "L", pos="left", color="muted", size="footnotesize", gap=10)
    c.segment3(F(-0.7 * F1), F(4.6 * F1), color="muted", width=style.CTRL)
    c.label(F(4.6 * F1), "L_0", pos="below", color="muted", size="footnotesize")
    O = np.zeros(3)
    c.arrow3(F(O), F(Y0), color="series2", label=r"\hat{\mathbf{y}}_0", pos="below")
    c.arrow3(F(O), F(YH), color="series1", label=r"\hat{\mathbf{y}}", pos="below right")
    c.arrow3(F(O), F(Y), color="ink", label=r"\mathbf{y}", pos="above left")
    c.segment3(F(YH), F(Y), color="ink", width=style.VECTOR, dash="dashed")
    c.segment3(F(Y0), F(Y), color="muted", width=style.CTRL, dash="dashed")
    c.segment3(F(Y0), F(YH), color="series2", width=style.VECTOR)
    c.label(F(YH + 0.75 * (Y - YH)), r"\operatorname{RSS} = 1.5", pos="right", size="footnotesize")
    c.label(F((Y0 + Y) / 2), r"\operatorname{RSS}_0 = 2", pos="left", size="footnotesize", color="muted")
    s = 0.2
    for v, a, b in ((YH, unit(Y - YH), unit(-YH)), (Y0, unit(YH - Y0), unit(-Y0))):
        c.segment3(F(v + s * a), F(v + s * (a + b)), color="ink", width=style.CTRL)
        c.segment3(F(v + s * (a + b)), F(v + s * b), color="ink", width=style.CTRL)
