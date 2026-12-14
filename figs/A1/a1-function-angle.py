"""A1, Chapter 10, fig:function-angle. The inner product of two functions on [0, 1] is the area under their product.

The method: with <f, g> the integral of f g over [0, 1], the left panel takes f = 1 and g = x; the product x has area
1/2 under it, and the program checks <f, g> = 1/2, |g| = 1/sqrt(3) and the angle of 30 degrees. The right panel takes
f = 1 and g = x - 1/2; the area of the product above the axis equals the area below it, so <f, g> = 0. The integrals
are computed by Simpson's rule on 2001 points, which is exact for polynomials of degree at most 3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 1, 2001)


def inner(f, g):
    y = f(T) * g(T)
    h = T[1] - T[0]
    return float(h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()))


ONE = lambda x: np.ones_like(x)                    # noqa: E731
G1 = lambda x: x                                   # noqa: E731
G2 = lambda x: x - 0.5                             # noqa: E731
assert abs(inner(ONE, G1) - 0.5) < 1e-12
assert abs(math.sqrt(inner(G1, G1)) - 1 / math.sqrt(3)) < 1e-9
COS = inner(ONE, G1) / math.sqrt(inner(ONE, ONE) * inner(G1, G1))
assert abs(math.degrees(math.acos(COS)) - 30) < 1e-6
assert abs(inner(ONE, G2)) < 1e-12
ALT = ("Two graphs over the interval from 0 to 1. On the left the constant 1 and the line x, with the triangle under "
       "the line shaded: its area 1/2 is the inner product. On the right the constant 1 and the line x minus 1/2; the "
       "shaded triangle below the axis cancels the one above it, so the inner product is 0.")


def panel(c, g, gname, words):
    c.axes(0, 1.15, -0.6, 1.15, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-0.5, 0.5, 1],
           xticklabels=["", "1"], yticklabels=[r"$-\frac12$", r"$\frac12$", "1"], zero="")
    xs = np.linspace(0, 1, 101)
    up = [x for x in xs if g(x) >= 0]
    down = [x for x in xs if g(x) <= 0]
    if len(down) > 1:                              # the part below the axis counts with a minus sign
        c.region([(down[0], 0)] + [(x, g(x)) for x in down] + [(down[-1], 0)], color="muted", k=0.8)
    c.region([(up[0], 0)] + [(x, g(x)) for x in up] + [(up[-1], 0)], color="accent", k=0.8)
    c.segment((0, 1), (1, 1), color="muted", width=1.0)
    c.label((0.2, 1), r"f = 1", pos="above", color="muted", size="footnotesize")
    c.function(g, 0, 1, n=50)
    c.label((1, g(1)), gname, pos="right", color="accent", size="footnotesize")
    c.text((0.5, -0.85), words, size="footnotesize")


@figure("a1-function-angle", size=(FULL, 2.2), panels=2, alt=ALT)
def function_angle(a, b):
    panel(a, G1, "g = x", r"$\langle f, g\rangle = \frac12$")
    panel(b, G2, r"g = x - \tfrac12", r"$\langle f, g\rangle = 0$")
