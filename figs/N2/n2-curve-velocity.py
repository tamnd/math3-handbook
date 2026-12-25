"""N2, Chapter 3, fig:cur-curve-velocity.

The curve gamma(t) = (t^2, t^3 - t) for -1.4 <= t <= 1.4, with the velocity gamma'(t) = (2t, 3t^2 - 1) drawn at
t = -1, -0.5, 0, 0.5, 1 as arrows scaled by 0.3. The curve passes through (1, 0) at t = -1 and at t = 1.

The method: the program samples the curve, checks that gamma(-1) = gamma(1) = (1, 0) with different velocities, and
checks the velocity against a difference quotient.
"""

import numpy as np

from mhb.figlib import figure


def gamma(t):
    return np.array([t * t, t ** 3 - t])


def vel(t):
    return np.array([2 * t, 3 * t * t - 1])


TS = np.linspace(-1.4, 1.4, 281)
CURVE = [gamma(t) for t in TS]
TIMES = (-1.0, -0.5, 0.0, 0.5, 1.0)
SCALE = 0.3
assert np.allclose(gamma(-1), (1, 0)) and np.allclose(gamma(1), (1, 0))
assert not np.allclose(vel(-1), vel(1))
for t in TIMES:
    h = 1e-6
    assert np.allclose((gamma(t + h) - gamma(t - h)) / (2 * h), vel(t), atol=1e-6)
ALT = ("A curve in the plane shaped like a fish: it starts at the lower right, goes up through the point (1, 0), "
       "runs back above the x-axis to the origin, goes to the right below the x-axis, crosses itself at (1, 0), and "
       "ends at the upper right. Five arrows along the curve show the velocity at five times; at the crossing point "
       "two arrows point in different directions.")


@figure("n2-curve-velocity", size=(3.6, 2.9), alt=ALT)
def curve_velocity(c):
    c.axes(-0.2, 2.1, -1.45, 1.45, xticks=(1, 2), yticks=(-1, 1))
    c.curve(CURVE)
    for t in TIMES:
        p = gamma(t)
        c.arrow(p, p + SCALE * vel(t), color="ink", width=0.9)
        c.point(p, r=1.4)
    c.label(gamma(-0.5) + np.array([0.09, -0.17]), "t = -0.5", pos="center", size="small", math=True)
    c.label(gamma(0.5) + np.array([0.05, 0.17]), "t = 0.5", pos="center", size="small", math=True)
    c.label(gamma(0.0), "t = 0", pos="below left", size="small", math=True)
    c.label(gamma(1.0) + SCALE * vel(1.0), r"\boldsymbol{\gamma}'(1)", pos="above right", size="small")
    c.label(gamma(-1.0) + SCALE * vel(-1.0), r"\boldsymbol{\gamma}'(-1)", pos="above", size="small")
    c.label(gamma(1.4), r"\boldsymbol{\gamma}", pos="right", color="accent")
