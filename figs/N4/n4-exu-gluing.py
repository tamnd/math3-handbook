"""N4, Chapter 3, fig:exu-gluing. Two solutions of y' = y^2 - t with y(0) = 0.5 glue into one.

The program solves the equation by the classical Runge-Kutta method from y(0) = 0.5 back to t = -2 and forward to
t = 4. The first solution is the part on [-2, 0.5] (series 1, solid), the second the part on [-0.5, 4] (series 2,
dashed). It checks that two runs started at t = -0.5 and t = 0.5 from the values of the first run agree with it on
the overlap, and the values y(-2) = -3.54 and y(4) = -1.9 to two digits.
"""

import numpy as np
from n4kit import rk4

from mhb.figlib import WIDE, figure, style


def field(t, x):
    return [x[0] ** 2 - t]


TB, XB = rk4(field, [0.5], 0.0, -2.0, 2000)
TF, XF = rk4(field, [0.5], 0.0, 4.0, 4000)
TS = np.concatenate([TB[::-1], TF[1:]])
YS = np.concatenate([XB[::-1, 0], XF[1:, 0]])
assert abs(YS[0] + 3.54) < 0.01 and abs(YS[-1] + 1.9) < 0.1
Y0M = float(np.interp(-0.5, TS, YS))
T2, X2 = rk4(field, [Y0M], -0.5, 0.5, 1000)
assert np.max(np.abs(X2[:, 0] - np.interp(T2, TS, YS))) < 1e-6
FIRST = [(t, y) for t, y in zip(TS, YS, strict=True) if t <= 0.5 + 1e-9]
SECOND = [(t, y) for t, y in zip(TS, YS, strict=True) if t >= -0.5 - 1e-9]
Y0, Y1 = -4.0, 1.2

ALT = ("A curve against t from -2 to 4 that rises from about -3.5, reaches a top near 0.6 and falls to about -1.9. "
       "The left part to t = 0.5 is solid blue, the right part from t = -0.5 is dashed orange, and they overlap on a "
       "shaded band from -0.5 to 0.5. Two bars below the axis show the intervals [-2, 0.5] and [-0.5, 4].")
H_IN = 2.6


@figure("n4-exu-gluing", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def gluing(c):
    c.view(-2.3, 4.5, Y0 - 1.3, Y1 + 0.5)
    c.region([(-0.5, Y0), (0.5, Y0), (0.5, Y1), (-0.5, Y1)], color="series3")
    c.axes(-2, 4.2, Y0, Y1, xlabel="t", ylabel="y", xticks=[-2, -1, 1, 2, 3, 4], yticks=[-3, -2, -1, 1])
    c.curve(FIRST, color="series1", width=style.CURVE)
    c.curve(SECOND, color="series2", width=style.CURVE, dash="dashed")
    c.point((0, 0.5))
    for y, (a, b), col, dash in ((Y0 - 0.55, (-2, 0.5), "series1", "solid"),
                                 (Y0 - 1.0, (-0.5, 4), "series2", "dashed")):
        c.segment((a, y), (b, y), color=col, width=2.0, dash=dash)
