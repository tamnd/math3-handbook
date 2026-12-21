"""N4, Chapter 2, fig:lsys-beats. Beats: y'' + y = cos(0.9 t) from rest.

The solution is y = (cos 0.9t - cos t) / 0.19 = (2/0.19) sin(0.05 t) sin(0.95 t), a fast oscillation inside the
envelope +-(2/0.19) sin(0.05 t). The program solves the equation by the classical Runge-Kutta method with the step
0.01 on [0, 20 pi], checks it against the formula, and checks that the envelope reaches 10.5 at t = 10 pi.
"""

import math

import numpy as np
from n4kit import rk4

from mhb.figlib import FULL, figure, style

T1 = 20 * math.pi


def field(t, x):
    return [x[1], -x[0] + math.cos(0.9 * t)]


TS, XS = rk4(field, [0.0, 0.0], 0.0, T1, 6284)
EXACT = (np.cos(0.9 * TS) - np.cos(TS)) / 0.19
assert np.max(np.abs(XS[:, 0] - EXACT)) < 1e-6
assert np.allclose(EXACT, 2 / 0.19 * np.sin(0.05 * TS) * np.sin(0.95 * TS))
assert abs(2 / 0.19 - 10.53) < 0.01 and abs(math.sin(0.05 * 10 * math.pi) - 1) < 1e-15

ALT = ("A fast oscillation against t from 0 to 20 pi whose amplitude grows from 0 to about 10.5 at the middle and "
       "falls back to 0 at the end, inside a dashed envelope shaped like one arch of a sine curve and its mirror "
       "image.")
H_IN = 2.0


@figure("n4-lsys-beats", size=(FULL, H_IN), aspect="auto", alt=ALT)
def beats(c):
    c.view(-3, T1 + 4, -12.5, 12.8)
    c.axes(0, T1, -11.5, 11.5, xlabel="t", ylabel="y", xticks=[5 * math.pi, 10 * math.pi, 15 * math.pi],
           xticklabels=[r"5\pi", r"10\pi", r"15\pi"], yticks=[-10, 10], halo=True)
    env = [(t, 2 / 0.19 * math.sin(0.05 * t)) for t in TS[::20]]
    c.curve(env, color="muted", width=style.CTRL, dash="dashed")
    c.curve([(t, -y) for t, y in env], color="muted", width=style.CTRL, dash="dashed")
    c.curve(list(zip(TS, XS[:, 0], strict=True)), color="accent", width=style.VECTOR)
