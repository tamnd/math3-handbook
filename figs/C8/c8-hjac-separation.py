"""C8, Chapter 9, fig:hjac-separation. The separated momenta of the running orbit.

m = 1, U = -1/r, E = -0.28, M = 1.2. (a) p_r^2 = 2(E + 1/r) - M^2/r^2 between r = 1 and r = 18/7. The program asserts
that p_r is 0 there, and that a Runge-Kutta solution stays on the curve to 1e-8. (b) p_theta = 1.2.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, period, rk4

from mhb.figlib import figure, style

R0, R1 = 1.0, 18 / 7


def pr2(r):
    return 2 * (-0.28 + 1 / r) - 1.44 / r ** 2


assert abs(pr2(R0)) < 1e-12 and abs(pr2(R1)) < 1e-12
RUN = rk4(central(), [*X0, *V0], period(25 / 14), 6000)
R = np.hypot(RUN[:, 0], RUN[:, 1])
PR = (RUN[:, 0] * RUN[:, 2] + RUN[:, 1] * RUN[:, 3]) / R
assert np.max(np.abs(PR ** 2 - pr2(R))) < 1e-8
assert np.max(np.abs(RUN[:, 0] * RUN[:, 3] - RUN[:, 1] * RUN[:, 2] - 1.2)) < 1e-8
UP = [((R0 + R1) / 2 - (R1 - R0) / 2 * math.cos(s)) for s in np.linspace(0, math.pi, 90)]
LOOP = [(r, math.sqrt(max(pr2(r), 0))) for r in UP] + [(r, -math.sqrt(max(pr2(r), 0))) for r in UP[::-1]]

ALT = ("Two panels. On the left a closed egg-shaped curve in the plane of r and its momentum, between r = 1 and "
       "r = 18/7, with arrows that run clockwise. On the right a horizontal line over the angle from minus pi to pi at "
       "the height 1.2.")


@figure("c8-hjac-separation", size=(5.2, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def separation(a, b):
    a.axes(0, 3.0, -0.5, 0.55, xlabel="r", ylabel="p_r", xticks=(),
           yticks=(-0.4, 0.4), zero="0")
    a.curve(LOOP, closed=True)
    a.path(LOOP[38:52], color="accent", width=style.CURVE, arrow="->")
    a.path(LOOP[128:142], color="accent", width=style.CURVE, arrow="->")
    a.label((R0, 0), "1", pos="below left", size="footnotesize")
    a.label((R1, 0), r"\tfrac{18}7", pos="above right", size="footnotesize")
    b.axes(-3.7, 4.0, 0, 1.7, xlabel=r"\theta", ylabel=r"p_\theta", xticks=(-math.pi, math.pi),
           xticklabels=(r"-\pi", r"\pi"), yticks=(), zero="0")
    b.curve([(-math.pi, 1.2), (math.pi, 1.2)])
    b.path([(1.2, 1.2), (1.8, 1.2)], color="accent", width=style.CURVE, arrow="->")
    b.label((0, 1.2), "1.2", pos="above right", size="footnotesize")
