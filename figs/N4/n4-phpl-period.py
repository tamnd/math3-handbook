"""N4, Chapter 11, fig:phpl-period. The period of the pendulum against the amplitude.

T(a) = 4 K(sin(a/2)), where K(k) = pi / (2 AGM(1, sqrt(1 - k^2))) is the complete elliptic integral of the first
kind, which is eq:phpl-pendulum-period. The program checks T(pi/2) = 7.416 and T(3) = 16.16, and checks T(1) against
the time that an rk4 solution from (1, 0) needs to come back to the half-line y = 0, x > 0.
"""

import math

import numpy as np
from phplkit import solve

from mhb.figlib import WIDE, figure, style


def K(k):
    a, b = 1.0, math.sqrt(1 - k * k)
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return math.pi / (2 * a)


def T(a):
    return 4 * K(math.sin(a / 2))


assert abs(T(math.pi / 2) - 7.416) < 5e-4 and abs(T(3) - 16.16) < 5e-3
_path = solve(lambda p: np.array([p[1], -math.sin(p[0])]), (1.0, 0.0), 8.0, 80000)
_k = next(k for k in range(10, len(_path)) if _path[k - 1, 1] > 0 >= _path[k, 1] and _path[k, 0] > 0)
assert abs(_k * 1e-4 - T(1.0)) < 2e-4

AS = np.linspace(0.0, 3.08, 200)

ALT = ("A graph of the period against the amplitude from 0 to pi. The accent curve starts at 2 pi and rises slowly, "
       "then steeply near pi. A dashed parabola follows it for small amplitudes and falls below it later. A "
       "horizontal line marks 2 pi.")


@figure("n4-phpl-period", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def period(c):
    c.view(-0.15, 3.45, -0.8, 18.5)
    c.axes(0, 3.35, 0, 18, xlabel="a", ylabel="T", xticks=[1, 2, 3], yticks=[5, 10, 15], zero="0")
    c.segment((0, 2 * math.pi), (3.3, 2 * math.pi), color="muted", width=style.CONSTR)
    c.label((3.3, 2 * math.pi), r"2\pi", pos="right", size="footnotesize")
    c.segment((math.pi, 0), (math.pi, 18), color="light", width=style.GRID)
    c.label((math.pi, 0), r"\pi", pos="below", size="footnotesize")
    c.path([(float(a), 2 * math.pi * (1 + a * a / 16)) for a in AS], color="ink", width=style.CTRL, dash="dashed")
    c.path([(float(a), T(a)) for a in AS], color="accent", width=style.CURVE)
    c.point((math.pi / 2, T(math.pi / 2)), color="accent", r=1.7)
    c.point((3.0, T(3.0)), color="accent", r=1.7)
