"""C17, Chapter 3, fig:cvsd-epsilon. Approximate subgradients of a parabola and of the indicator of a parabola.

(a) f(t) = t^2/2, x = 1 and eps = 1/2. The epsilon-subdifferential is [x - sqrt(2 eps), x + sqrt(2 eps)] = [0, 2]. The
extreme lines pass through (1, f(1) - eps) = (1, 0) with the slopes 0 and 2, and they touch the parabola at t = 0 and
t = 2. (b) For A = {t >= s^2} the set of (a, b) with a s + b t <= eps on A is {b <= -a^2/(4 eps)}, and for
B = {t <= 0} it is the ray {0} x [0, infinity). The program checks both sets on grids.
"""

import numpy as np

from mhb.figlib import FULL, figure

X, EPS = 1.0, 0.5
LO, HI = X - np.sqrt(2 * EPS), X + np.sqrt(2 * EPS)
assert (LO, HI) == (0.0, 2.0)
T = np.linspace(-3, 5, 8001)
for y in (LO, HI):
    gap = T * T / 2 - (X * X / 2 - EPS + y * (T - X))
    assert gap.min() > -1e-12 and abs(T[gap.argmin()] - y) < 1e-3   # the line lies below and touches at t = y
for y in (LO - 0.01, HI + 0.01):
    assert (T * T / 2 - (X * X / 2 - EPS + y * (T - X))).min() < 0  # a steeper or flatter line crosses


def boundary(a):
    return -a * a / (4 * EPS)


SS = np.linspace(-40, 40, 80001)
for a in (-1.5, -0.4, 0.0, 0.7, 1.3):
    b = boundary(a)
    if a != 0:
        assert abs(np.max(a * SS + b * SS * SS) - EPS) < 1e-6        # the sup over the edge t = s^2 equals eps
    assert np.max(a * SS + (b - 0.05) * SS * SS) <= EPS + 1e-9        # points below the boundary are inside
assert np.max(0.2 * SS + 0.0 * SS * SS) > EPS                          # b = 0 needs a = 0

ALT = ("Two panels. (a) An upward parabola, a dot below it at t = 1, and two lines through the dot: a horizontal "
       "line that touches the parabola at t = 0 and a steeper line that touches it at t = 2. (b) In the (a, b) "
       "plane a shaded region on and below a downward parabola through the origin, and an arrow up the vertical axis.")


@figure("c17-cvsd-epsilon", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def epsilon(p, q):
    p.view(-1.6, 3.45, -0.95, 3.0)
    p.axes(-1.3, 3.0, -0.6, 2.6, xlabel="t", ylabel="", xticks=[2], yticks=[1, 2], over=0.3)
    p.function(lambda t: t * t / 2, -1.3, 2.35, ymax=2.75, color="accent")
    p.segment((-1.3, 0.0), (3.0, 0.0), color="ink", width=1.0)
    p.function(lambda t: X * X / 2 - EPS + HI * (t - X), 0.6, 2.5, color="ink", width=1.0)
    p.point((X, X * X / 2 - EPS), r=1.6)
    p.point((X, X * X / 2), r=1.4, color="accent")
    p.point((LO, LO * LO / 2), r=1.4)
    p.point((HI, HI * HI / 2), r=1.4)
    p.label((-0.75, 0.62), r"f", pos="center", color="accent")
    p.label((1.2, -0.22), r"1", pos="center")
    p.label((2.4, 2.9), r"\text{slope } 2", pos="left")
    p.caption = r"$\partial_\varepsilon f(1) = [0, 2]$ for $\varepsilon = \frac12$"
    q.view(-1.95, 2.1, -2.3, 1.75)
    q.axes(-1.7, 1.7, -2.0, 1.3, xlabel="a", ylabel="b", xticks=[-1, 1], yticks=[-1], over=0.3, zero="")
    A0 = 1.9
    edge = [(a, boundary(a)) for a in np.linspace(-A0, A0, 121) if boundary(a) >= -2.0]
    q.region(edge + [(edge[-1][0], -2.0), (edge[0][0], -2.0)], color="accent")
    q.curve(edge, color="accent")
    q.arrow((0, 0), (0, 1.25), width=1.1)
    q.point((0, 0), r=1.5)
    q.label((1.68, -0.5), r"b = -\frac{a^2}{4 \varepsilon}", pos="center", color="accent")
    q.label((0.0, 0.85), r"\partial_\varepsilon \iota_B(0)", pos="left")
    q.label((-0.5, -1.45), r"\partial_\varepsilon \iota_A(0)", pos="center", color="accent")
    q.caption = r"the two sets for $\varepsilon = \frac12$"
