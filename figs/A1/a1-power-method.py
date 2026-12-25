"""A1, Chapter 8, fig:power-method. The unit iterates of the power method for A = [[4, 1], [2, 3]] from x0 = (1, 0).

x_k = A^k x0 = (1, 0), (4, 2), (18, 14), (86, 78), (422, 406), drawn as unit vectors on an arc of the unit circle,
with the eigenline of 5 through (1, 1) in the accent and the eigenline of 2 through (1, -2) dashed. The method: the
program computes the iterates by repeated multiplication, asserts them, and asserts that the tangent of the angle to
the eigenline of 5 shrinks by about 2/5 at each step (it is 2/5 times a factor that tends to 1).
"""

import math

import numpy as np
from c8kit import A, V1, V2, unit

from mhb.figlib import figure, style

XS = [np.array([1.0, 0.0])]
for _ in range(5):
    XS.append(A @ XS[-1])
assert [tuple(x) for x in XS[:5]] == [(1, 0), (4, 2), (18, 14), (86, 78), (422, 406)]
ANG = [abs(math.atan2(x[1], x[0]) - math.pi / 4) for x in XS]
assert all(0.33 < ANG[k + 1] / ANG[k] < 0.41 for k in range(1, 5))
ALT = ("An arc of the unit circle with six arrows from the centre, the last two almost on top of each other. They "
       "start along the horizontal axis and close in on a diagonal line, each step taking a smaller turn. A second, "
       "dashed line goes down to the right.")


@figure("a1-power-method", size=(3.2, 2.9), alt=ALT)
def power_method(c):
    c.view(-0.4, 1.5, -1.15, 1.25)
    c.segment((-0.4, 0), (1.5, 0), color="muted", width=style.AXIS)
    c.segment((0, -1.15), (0, 1.25), color="muted", width=style.AXIS)
    c.arc((0, 0), 1.0, -70, 80, color="light", width=style.GRID)
    c.line((0, 0), V1, color="accent", width=style.CTRL)
    c.line((0, 0), V2, color="muted", width=style.CTRL, dash="dashed")
    c.label(1.25 * unit(V1), r"\lambda = 5", pos="right", color="accent", size="footnotesize")
    c.label(0.5 * V2, r"\lambda = 2", pos="right", color="muted", size="footnotesize")
    for k, x in enumerate(XS):
        q = unit(x)
        c.arrow((0, 0), q, color="ink" if k < 4 else "muted", width=style.VECTOR)
        if k < 3:
            c.label(q, rf"\mathbf{{x}}_{k}", pos="above right" if k == 0 else "right",  # x_0 lies on the axis
                    size="footnotesize")
