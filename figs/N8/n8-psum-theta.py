"""N8, Chapter 7, fig:psum-theta. The theta function and theta(1/t) for 0 < t <= 4.

The program computes theta(t) = sum e^{-pi n^2 t} from the terms |n| <= 60, and checks theta(1/t) = sqrt(t) theta(t),
theta(1) = 1.0864, that theta is within 2 percent of t^{-1/2} for t < 1/2, and within 0.004 of 1 for t > 2.
"""

import math

from mhb.figlib import figure

PI = math.pi


def theta(t):
    return 1 + 2 * sum(math.exp(-PI * n * n * t) for n in range(1, 61))


for j in range(1, 81):
    t = j / 20
    assert abs(theta(1 / t) - math.sqrt(t) * theta(t)) < 1e-12
    assert t > 0.5 or abs(theta(t) * math.sqrt(t) - 1) < 0.02
    assert t < 2 or abs(theta(t) - 1) < 0.004
assert round(theta(1), 4) == 1.0864

ALT = ("Two curves over the interval from 0 to 4. The solid one, theta(t), comes down from large values near 0 and is "
       "close to 1 from t = 2 on. The dashed one, theta(1/t), is close to 1 near 0 and rises slowly to 2 at t = 4. "
       "They cross at the point with t = 1 and height 1.0864, which is marked.")


@figure("n8-psum-theta", size=(4.4, 2.2), aspect="auto", alt=ALT)
def curves(c):
    c.axes(0, 4, 0, 3.3, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.15, zero="0")
    c.segment((1, 0), (1, theta(1)), color="muted", width=0.4)
    c.function(theta, 0.0935, 4, n=400, color="series1", width=1.0)
    c.function(lambda t: theta(1 / t), 0.02, 4, n=400, color="series2", width=1.0, dash="dashed")
    c.point((1, theta(1)), r=1.8)
    c.label((0.3, theta(0.3)), r"\vartheta(t)", pos="right", size="scriptsize", color="series1", gap=4)
    c.label((3, theta(1 / 3)), r"\vartheta(\frac1t)", pos="above left", size="scriptsize", color="series2", gap=3)
    c.label((1, theta(1)), "1.0864", pos="below right", size="scriptsize", gap=5)
