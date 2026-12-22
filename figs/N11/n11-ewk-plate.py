"""N11, Chapter 3, fig:ewk-plate. A beam under the load 1, clamped and supported.

The deflections are x^2(1 - x)^2/24 and (x - 2x^3 + x^4)/24. They are drawn downward, 36 times larger, in both
panels with the same factor. The program checks the values 1/384 and 5/384 at the middle and the zeros of the second
derivative.
"""

import math

from mhb.figlib import FULL, figure

SCALE = 36


def clamped(x):
    return x * x * (1 - x) ** 2 / 24


def supported(x):
    return (x - 2 * x ** 3 + x ** 4) / 24


def second(f, x, h=1e-3):
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


INF = [0.5 - math.sqrt(3) / 6, 0.5 + math.sqrt(3) / 6]
assert abs(clamped(0.5) - 1 / 384) < 1e-15 and abs(supported(0.5) - 5 / 384) < 1e-15
assert all(abs(second(clamped, x)) < 1e-6 for x in INF) and all(abs(second(supported, x)) < 1e-6 for x in (0, 1))

ALT = ("Two beams with a row of small arrows pointing down on them. (a) The ends of the beam are held in two blocks."
       " The beam sinks a little, is horizontal at both ends, and has two dots at about 0.21 and 0.79. (b) The ends "
       "of the beam rest on two triangles. The beam sinks five times as much and is tilted at the ends.")
XS = [i / 100 for i in range(101)]


@figure("n11-ewk-plate", size=(FULL * 0.95, 1.5), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, f in ((one, clamped), (two, supported)):
        c.view(-0.14, 1.14, -0.56, 0.24)
        c.segment((0, 0), (1, 0), color="muted", width=0.5, dash="dashed")
        c.path([(x, -SCALE * f(x)) for x in XS], color="accent", width=2.2)
        for i in range(1, 10):
            x = i / 10
            c.arrow((x, 0.19), (x, 0.04), color="muted", width=0.6)
    for x0, x1 in ((-0.12, 0), (1, 1.12)):
        one.polygon([(x0, -0.13), (x1, -0.13), (x1, 0.13), (x0, 0.13)], fill="light", color="muted", width=0.6)
    for x in INF:
        one.point((x, -SCALE * clamped(x)), color="ink", r=1.7)
    for x in (0, 1):
        two.polygon([(x, -0.02), (x - 0.06, -0.13), (x + 0.06, -0.13)], fill="light", color="muted", width=0.6)
    one.label((0.5, -SCALE * clamped(0.5)), r"\tfrac{1}{384}", pos="below", size="footnotesize", gap=4)
    two.label((0.5, -SCALE * supported(0.5)), r"\tfrac{5}{384}", pos="above", size="footnotesize", gap=5)
