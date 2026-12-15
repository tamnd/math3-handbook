"""P1, Chapter 6, fig:cl-laws. Six classic continuous laws and the situations they describe.

Six panels, each the density of one law: Unif(-0.5, 0.5), Exp(1), N(0, 1), Gamma(3, 1), Beta(2, 5) and the standard
Cauchy law. The program checks by Simpson's rule on a fine grid that each density integrates to 1 over its support
(the Cauchy law over [-200, 200], where the mass is 1 - 2 arctan(1/200) / pi).
"""

import math

from mhb.figlib import FULL, figure, style


def uniform(x):
    return 1.0 if -0.5 <= x <= 0.5 else 0.0


def expo(x):
    return math.exp(-x) if x >= 0 else 0.0


def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def gamma3(x):
    return x * x * math.exp(-x) / 2 if x > 0 else 0.0


def beta25(x):
    return 30 * x * (1 - x) ** 4 if 0 < x < 1 else 0.0


def cauchy(x):
    return 1 / (math.pi * (1 + x * x))


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n))
    return h * s / 3


assert abs(simpson(expo, 0, 60) - 1) < 1e-9
assert abs(simpson(normal, -12, 12) - 1) < 1e-9
assert abs(simpson(gamma3, 0, 80) - 1) < 1e-7
assert abs(simpson(beta25, 0, 1) - 1) < 1e-9
assert abs(simpson(cauchy, -200, 200) - (1 - 2 * math.atan(1 / 200) / math.pi)) < 1e-9

ALT = ("Six small graphs of densities. A flat box over minus one half to one half. A curve that starts at 1 and "
       "decays. A symmetric bell. A curve that rises from 0 to a peak at 2 and decays. A hump on 0 to 1 that leans "
       "left. A bell with much heavier tails than the normal bell.")


def frame(c, x0, x1, y1, xticks, caption):
    c.axes(x0, x1, 0, y1, xlabel="", ylabel="", xticks=xticks, yticks=(), origin=(x0, 0), zero="")
    c.caption = caption


@figure("p1-continuous-laws", size=(FULL, 2.9), panels=6, cols=3, share=False, aspect="auto", alt=ALT)
def laws(a, b, c, d, e, f):
    a.region([(-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0)], k=0.8)
    a.polyline([(-1, 0), (-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0), (1, 0)], color="accent", width=style.CURVE)
    frame(a, -1, 1, 1.25, [-0.5, 0, 0.5], "uniform: a rounding error")
    b.function(expo, 0, 5, color="accent", width=style.CURVE)
    frame(b, 0, 5, 1.1, [0, 1, 2, 3, 4], "exponential: a wait")
    c.function(normal, -3.5, 3.5, color="accent", width=style.CURVE)
    frame(c, -3.5, 3.5, 0.45, [-2, 0, 2], "normal: an error of measurement")
    d.function(gamma3, 0, 10, color="accent", width=style.CURVE)
    frame(d, 0, 10, 0.3, [0, 2, 4, 6, 8], "gamma: the wait for the third event")
    e.function(beta25, 0, 1, color="accent", width=style.CURVE)
    frame(e, 0, 1, 2.7, [0, 0.5, 1], "beta: a proportion")
    f.function(normal, -6, 6, color="muted", width=style.VECTOR, dash="dashed")
    f.function(cauchy, -6, 6, color="accent", width=style.CURVE)
    frame(f, -6, 6, 0.45, [-4, 0, 4], "Cauchy: heavy tails")
