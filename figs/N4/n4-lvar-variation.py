"""N4, Chapter 5, fig:lvar-variation. A forced solution as a sum of responses to impulses.

The equation y'' + y = 1 on [0, 3] with y(0) = y'(0) = 0 has the solution 1 - cos t, and the kernel of
eq:lvar-green is G(t, s) = sin(t - s). The forcing is cut into six impulses of size 0.5 at s = 0.25, ..., 2.75. Each
thin curve is 0.5 sin(t - s) for t >= s. The program checks that the sum at t = 3 is 2.011 and the solution 1.990,
and that the largest gap between the sum and the solution on [0, 3] is below 0.15.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

S = [0.25 + 0.5 * k for k in range(6)]
TS = np.linspace(0.0, 3.0, 601)


def resp(s, t):
    return 0.5 * math.sin(t - s) if t >= s else 0.0


SUM = np.array([sum(resp(s, t) for s in S) for t in TS])
EX = 1 - np.cos(TS)
assert round(float(SUM[-1]), 3) == 2.011 and round(float(EX[-1]), 3) == 1.990
assert float(np.max(np.abs(SUM - EX))) < 0.15

ALT = ("Over t from 0 to 3: six thin arcs of sine curves, each starting at height 0 at one of the times 0.25, "
       "0.75 and so on, and rising to at most 0.5. A dashed curve, their sum, follows the solid curve "
       "1 minus cos t, which rises from 0 to about 2.")
H_IN = 2.2


@figure("n4-lvar-variation", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def variation(c):
    c.view(-0.25, 3.35, -0.3, 2.25)
    c.axes(0, 3, 0, 2.0, xlabel="t", ylabel="y", xticks=[1, 2, 3], yticks=[0.5, 1, 1.5, 2])
    for s in S:
        c.path([(float(t), resp(s, t)) for t in TS if t >= s], color="muted", width=style.CTRL)
        c.point((s, 0.0), r=1.2, color="muted")
    c.path([(float(t), float(y)) for t, y in zip(TS, SUM)], color="ink", width=style.VECTOR, dash="dashed")
    c.path([(float(t), float(y)) for t, y in zip(TS, EX)], color="accent", width=style.CURVE)
    c.label((2.3, float(1 - math.cos(2.3))), r"1 - \cos t", pos="above left", color="accent", size="footnotesize")
