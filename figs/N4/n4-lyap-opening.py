"""N4, Chapter 10, fig:lyap-opening. The damped pendulum and its energy.

x1' = x2, x2' = -sin x1 - x2/4, with the energy E = x2^2/2 + 1 - cos x1 and dE/dt = -x2^2/4. Left: the level curves
E = 0.25, 0.75, 1.25, 1.75 inside the strip |x1| < pi (closed, since E < 2 there) and the solution from (0, 1.9),
which crosses them inward. Right: E along this solution against t; it decreases, with flat steps at the times when
x2 = 0. The program checks that E does not increase along the computed solution (up to the error of the steps), that
E(t) equals E(0) minus the integral of x2^2/4, and that the solution ends near the origin.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame, rk4

from mhb.figlib import FULL, figure, style

B = 0.25
BOX = (-3.4, 3.4, -2.1, 2.1)
LEVELS = (0.25, 0.75, 1.25, 1.75)
T1, N = 40.0, 8000


def field(t, x):
    return [x[1], -math.sin(x[0]) - B * x[1]]


def energy(x):
    return x[..., 1] ** 2 / 2 + 1 - np.cos(x[..., 0])


TS, XS = rk4(field, [0.0, 1.9], 0.0, T1, N)
ES = energy(XS)
assert np.all(np.diff(ES) < 1e-9)
# E(t) = E(0) - int_0^t B x2^2 by the trapezoid rule
LOSS = np.concatenate([[0.0], np.cumsum((XS[1:, 1] ** 2 + XS[:-1, 1] ** 2) / 2 * (T1 / N))]) * B
assert np.max(np.abs(ES - (ES[0] - LOSS))) < 1e-3
assert ES[0] < 2 and np.hypot(*XS[-1]) < 0.02


def level(c, n=241):
    """The closed curve E = c < 2: x2 = +-sqrt(2 (c - 1 + cos x1)) for |x1| <= arccos(1 - c)."""
    a = math.acos(1 - c)
    xs = a * np.sin(np.linspace(-math.pi / 2, math.pi / 2, n))
    ys = np.sqrt(np.maximum(0.0, 2 * (c - 1 + np.cos(xs))))
    pts = list(zip(xs, ys)) + list(zip(xs[::-1], -ys[::-1]))
    q = np.array(pts)
    assert np.max(np.abs(energy(q) - c)) < 1e-9
    return pts


ALT = ("Two panels. Left: four nested closed curves around the origin of the plane, wider than tall, and a curve that "
       "starts at the top of the outer curve and spirals inward across them to the origin. Right: a graph that "
       "falls from about 1.8 to 0 as t goes from 0 to 40, in steps that get smaller, with short flat parts.")
H_IN = 2.0


@figure("n4-lyap-opening", size=(FULL, H_IN), panels=2, ratios=(1.5, 1.0), share=False, aspect="auto", alt=ALT)
def opening(a, b):
    frame(a, *BOX)
    for c in LEVELS:
        a.path(level(c), color="muted", width=style.GRID, closed=True)
    draw_orbit(a, XS, BOX, at=0.04, color="accent", width=style.CTRL)
    a.point((0, 0), r=2.0)
    for x0 in (-math.pi, math.pi):
        a.point((x0, 0.0), hollow=True, r=2.0)
    a.label((math.pi, 0.0), r"\pi", pos="below", color="muted", size="footnotesize")
    a.label((-math.pi, 0.0), r"-\pi", pos="below", color="muted", size="footnotesize")
    a.caption = "orbit and level curves of $E$"
    b.axes(0, T1, 0, 2.0, xlabel="t", ylabel="E")
    b.path(list(zip(TS[::10], ES[::10])), color="accent", width=style.CTRL)
    b.caption = "$E$ along the solution"
