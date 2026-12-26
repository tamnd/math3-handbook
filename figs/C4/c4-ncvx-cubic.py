"""C4, Chapter 12, fig:ncvx-cubic. Critical points that are not minima.

The left panel is x^3, whose derivative 3x^2 vanishes at 0, where x^3 changes sign: 0 is a critical point and no
local extremum. The right panel is x^4 - x^2, whose derivative 4x^3 - 2x = 2x(2x^2 - 1) vanishes at 0, a local
maximum, and at +-1/sqrt(2), the two global minima with the value -1/4. The program checks the derivatives and the
values."""

import math

from mhb.figlib import FULL, figure

R2 = 1 / math.sqrt(2)


def d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def cube(x):
    return x ** 3


def quart(x):
    return x ** 4 - x ** 2


assert abs(d(cube, 0)) < 1e-9 and cube(-1e-3) < 0 < cube(1e-3)
for x in (0, R2, -R2):
    assert abs(d(quart, x)) < 1e-8
assert abs(quart(R2) + 0.25) < 1e-12 and quart(0.1) < 0 and quart(-0.1) < 0

ALT = ("Two graphs. Left: y = x^3 for x from about -1 to 1, flat at the origin, where a hollow dot marks a critical "
       "point that is not a minimum. Right: y = x^4 - x^2, a W shape with a local maximum at the origin (hollow dot) "
       "and two minima at x = -1/sqrt 2 and 1/sqrt 2 with the value -1/4 (filled dots).")


@figure("c4-ncvx-cubic", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def cubic(a, b):
    a.view(-1.5, 1.6, -1.25, 1.35)
    a.axes(-1.3, 1.3, -1.1, 1.1, xticks=[-1, 1], yticks=[-1, 1], over=0.15)
    a.function(cube, -1.03, 1.03, color="accent")
    a.point((0, 0), color="ink", hollow=True, r=1.8)
    a.label((0.8, 0.6), "x^3", pos="left", size="footnotesize")
    a.caption = r"$x^3$: critical at $0$, no extremum"
    b.view(-1.5, 1.6, -0.38, 0.55)
    b.axes(-1.3, 1.3, -0.3, 0.4, xticks=[-1, 1], yticks=[-0.25, 0.25], yticklabels=["-1/4", "1/4"], over=0.1,
           halo=("x-1", "x1"))
    b.function(quart, -1.22, 1.22, color="accent")
    b.point((0, 0), color="ink", hollow=True, r=1.8)
    b.point((R2, -0.25), color="ink", r=1.8)
    b.point((-R2, -0.25), color="ink", r=1.8)
    b.caption = r"$x^4 - x^2$: a local maximum and two minima"
