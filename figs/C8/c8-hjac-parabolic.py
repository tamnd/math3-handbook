"""C8, Chapter 9, fig:hjac-parabolic. The Kepler problem in a uniform field, in parabolic coordinates.

A unit mass in U = -1/r + 0.03 x from (1, 0) with the velocity (0.2, 1.05), up to t = 25. sigma^2 = r + x and
tau^2 = r - x. The program asserts that E and p_y M - x/r - 0.015 y^2 are constant to 1e-8, and that the largest sigma
and |tau| are the zeros 1.444627 and 1.770447 of the separated right sides, to 1e-6.
"""

import math

import numpy as np
from hjackit import motion, spread

from mhb.figlib import figure, style

B = 0.03
SM, TM = 1.444627, 1.770447
Z = motion(lambda x, y: (-x / math.hypot(x, y) ** 3 - B, -y / math.hypot(x, y) ** 3), (1, 0), (0.2, 1.05), 25, 12500)
X, Y, P, Q = Z.T
R = np.hypot(X, Y)
E = (P * P + Q * Q) / 2 - 1 / R + B * X
C = Q * (X * Q - Y * P) - X / R - B * Y * Y / 2
assert spread(E) < 1e-8 and spread(C) < 1e-8
assert abs(math.sqrt((R + X).max()) - SM) < 1e-6 and abs(math.sqrt((R - X).max()) - TM) < 1e-6
E0, BETA = E[0], -C[0]
assert abs(E0 * SM ** 2 + 1 - B / 2 * SM ** 4 + BETA) < 2e-6 and abs(E0 * TM ** 2 + 1 + B / 2 * TM ** 4 - BETA) < 2e-6


def curve(fixed, value, end):
    out = []
    for w in np.linspace(-end, end, 121):
        s, t = (value, w) if fixed == "sigma" else (w, value)
        out.append(((s * s - t * t) / 2, s * t))
    return out


ALT = ("Thin parabolas with a common focus, some open to the left and some to the right. Two dashed ones, one of each "
       "kind, enclose a lens-shaped region about the focus. A curve winds several times about the focus inside this "
       "region and touches both dashed parabolas.")


@figure("c8-hjac-parabolic", size=(3.4, 3.4), alt=ALT)
def parabolic(c):
    c.view(-2.3, 2.0, -2.9, 2.9)
    for v in (0.5, 1.0):
        c.path(curve("sigma", v, 2.1), color="light", width=style.VECTOR)
        c.path(curve("tau", v, 1.9), color="light", width=style.VECTOR)
    c.path(curve("sigma", SM, TM + 0.12), color="muted", width=style.VECTOR, dash="dashed")
    c.path(curve("tau", TM, SM + 0.12), color="muted", width=style.VECTOR, dash="dashed")
    c.path([(float(x), float(y)) for x, y in Z[::8, :2]], color="accent", width=style.VECTOR)
    c.point((0, 0), color="ink", r=2.0)
    c.label((SM ** 2 / 2, 0), r"\sigma = 1.44", pos="right", size="footnotesize")
    c.label((-TM ** 2 / 2, 0), r"\tau = 1.77", pos="left", size="footnotesize")
