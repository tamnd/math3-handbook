"""C13, Chapter 2, fig:rvgn-squeeze. On [0, 4]: the half-normal density f(x) = 2 phi(x), the envelope M e^{-x}
with M = 2 phi(0) e^{1/2}, and the squeeze s(x) = M e^{-x} max(0, 1 - (x - 1)^2/2) of Example
ex:rvgn-half-normal-squeeze. The area under s is dark, the area between s and f is light, and the area between f
and the envelope is grey. Checked by the trapezoid rule on [0, 12] with 240000 steps: the integral of s is 0.9418,
of f - s is 0.0582, and of M e^{-x} - f is 0.3155; s <= f <= M e^{-x} on the grid."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

PHI0 = 1 / math.sqrt(2 * math.pi)
M = 2 * PHI0 * math.exp(0.5)


def f(x):
    return 2 * PHI0 * math.exp(-x * x / 2)


def env(x):
    return M * math.exp(-x)


def s(x):
    return env(x) * max(0.0, 1 - (x - 1) ** 2 / 2)


def trap(g, a, b, n):
    h = (b - a) / n
    return h * (sum(g(a + i * h) for i in range(1, n)) + (g(a) + g(b)) / 2)


IS = trap(s, 0, 12, 240000)
IF = trap(f, 0, 12, 240000)
IE = trap(env, 0, 12, 240000)
assert abs(M - 1.3154892470) < 1e-9
assert abs(IS - 0.9418) < 5e-5 and abs(IF - IS - 0.0582) < 5e-5 and abs(IE - IF - 0.3155) < 5e-5
GRID = [4 * i / 400 for i in range(401)]
assert all(s(x) <= f(x) + 1e-15 and f(x) <= env(x) + 1e-15 for x in GRID)

ALT = ("A plot on the interval from 0 to 4. The falling envelope curve M e to the minus x starts at 1.32. Below "
       "it, the bell shaped half-normal density starts at 0.80 and touches the envelope at x = 1. Below the density, "
       "the squeeze rises from 0.66 at 0, touches the density near x = 1 and falls to 0 at x = 2.41. The area under "
       "the squeeze is dark, the thin band up to the density is light, and the band up to the envelope is grey.")


@figure("c13-rvgn-squeeze", size=(4.25, 2.6), aspect="auto", alt=ALT)
def draw(c):
    xs = GRID
    top = [(x, env(x)) for x in xs]
    mid = [(x, f(x)) for x in xs]
    low = [(x, s(x)) for x in xs]
    c.region(top + mid[::-1], color="muted", k=0.8)
    c.region(mid + low[::-1], color="series1", k=0.75)
    c.region(low + [(4, 0), (0, 0)], color="series1", k=0.35)
    c.axes(0, 4, 0, 1.4, xlabel="x", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[0.5, 1], over=0.15)
    c.curve(top, color="ink", width=style.VECTOR)
    c.curve(mid, color="series1", width=style.CURVE)
    c.curve(low, color="series2", width=style.VECTOR)
    c.label((0.35, env(0.35)), r"M e^{-x}", pos="above right", size="footnotesize")
    c.label((2.0, f(2.0)), r"f", pos="above right", size="footnotesize", color="series1")
    c.label((0.55, 0.45), r"s", pos="center", size="footnotesize", color="white")
