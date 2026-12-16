"""N4, Chapter 4, fig:dep-tube. A tube of solutions around one solution.

The equation y' = sin y + cos t has the Lipschitz constant L = 1 in y. The figure draws the solutions with
y(0) = 0.5 + 0.05 k, k = -2, ..., 2, on [0, 2] (rk4, 400 steps), the middle one in the accent colour, and the
bounds y_0(t) +- 0.1 e^t of the continuous dependence theorem as the edges of a shaded tube. The program checks
that all five solutions lie in the tube. The spread of the solutions grows from 0.2 to about 0.27 near t = 0.6,
where cos y > 0, and then shrinks to about 0.10 at t = 2, while the width of the tube grows to 0.2 e^2 = 1.48.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, style
from n4kit import rk4

Y0 = [0.5 + 0.05 * k for k in range(-2, 3)]
TS, YS = rk4(lambda t, y: np.sin(y) + np.cos(t), np.array(Y0), 0.0, 2.0, 400)
MID = YS[:, 2]
W = 0.1 * np.exp(TS)
assert np.all(np.abs(YS - MID[:, None]) <= W[:, None] + 1e-12)
SPREAD = YS[:, -1] - YS[:, 0]
assert 0.26 < float(np.max(SPREAD)) < 0.28 and 0.5 < float(TS[np.argmax(SPREAD)]) < 0.7
assert 0.10 < float(SPREAD[-1]) < 0.11

ALT = ("A shaded tube that starts with width 0.2 around the point (0, 0.5) and widens like an exponential up to "
       "the time 2. Inside it five solution curves rise from near 0.5 to about 2.8. They first spread a little and "
       "then come closer together, while the tube keeps widening. The middle solution is drawn in colour.")
H_IN = 2.4


@figure("n4-dep-tube", size=(HALF, H_IN), aspect="auto", alt=ALT)
def tube(c):
    c.view(-0.25, 2.3, -0.35, 3.9)
    c.axes(0, 2.05, 0, 3.5, xlabel="t", ylabel="y", xticks=[1, 2], yticks=[1, 2, 3])
    up = [(float(t), float(m + w)) for t, m, w in zip(TS, MID, W)]
    lo = [(float(t), float(m - w)) for t, m, w in zip(TS, MID, W)]
    c.region(up + lo[::-1], color="muted", edge="muted", width=style.CTRL)
    for k in range(5):
        if k != 2:
            c.path([(float(t), float(y)) for t, y in zip(TS, YS[:, k])], color="ink", width=style.CTRL)
    c.curve([(float(t), float(y)) for t, y in zip(TS, MID)], color="accent")
