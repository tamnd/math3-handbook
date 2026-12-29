"""P6, Chapter 12, fig:fkac-backward. A step smoothed by the Ornstein-Uhlenbeck process.

The solution u(t, x) = Phi(g_t x), g_t^2 = 2/(e^{2t} - 1), of ex:fkac-ou-backward on [-3, 3], from the step
1_{(0, infinity)} (thin line), at t = 0.05, 0.25, 1 and 3. Each curve passes through 1/2 at x = 0. The program checks
that at t = 3 the curve rises only from 0.42 to 0.58 over [-3, 3].
"""

import math
from statistics import NormalDist

from mhb.figlib import WIDE, figure

from _fkac import Phi, curve

TIMES = (0.05, 0.25, 1.0, 3.0)
DASH = ("solid", "dashed", "dotted", "dash dot")


def g(t):
    return math.sqrt(2 / (math.exp(2 * t) - 1))


assert abs(Phi(-3 * g(3)) - 0.42) < 5e-3 and abs(Phi(3 * g(3)) - 0.58) < 5e-3
assert abs(Phi(0.0) - 0.5) < 1e-12

# where the label of each curve sits: on the curve at the height given
AT = {0.05: 0.95, 0.25: 0.85, 1.0: 0.75}

ALT = ("Four increasing S-shaped curves over x from -3 to 3, all through the height 1/2 at x = 0, and a thin step "
       "line that is 0 for negative x and 1 for positive x. The curve for t = 0.05 is almost the step; the curves "
       "for t = 0.25 and t = 1 are wider; the curve for t = 3 is almost flat, rising only from 0.42 to 0.58.")


@figure("p6-fkac-backward", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def backward(c):
    c.axes(-3, 3, 0, 1, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], over=0.15,
           zero="", origin=(-3, 0))
    c.path([(-3, 0), (0, 0)], color="ink", width=0.5)
    c.path([(0, 1), (3, 1)], color="ink", width=0.5)
    for i, t in enumerate(TIMES):
        c.curve(curve(lambda x, t=t: Phi(g(t) * x), -3, 3, 300), color=f"series{i + 1}", width=1.0,
                dash=DASH[i])
        if t in AT:
            x = NormalDist().inv_cdf(AT[t]) / g(t)
            c.label((round(x, 4), AT[t]), f"t = {t:g}", pos="right", size="footnotesize", color=f"series{i + 1}",
                    halo=True)
    c.label((2.4, round(Phi(2.4 * g(3)), 4)), "t = 3", pos="below", size="footnotesize", color="series4", gap=3,
            halo=True)
