"""A4, Chapter 11, fig:noeth-varieties. Three affine varieties in R^2: a circle, a parabola, and their intersection.

On V(x^2 + y^2 - 1, y - x^2) the second equation gives x^2 = y, so the first becomes y^2 + y - 1 = 0, with the roots
(-1 +- sqrt 5)/2. The negative root gives no real x, so y = (sqrt 5 - 1)/2 and x = +- sqrt(y). The program checks
that both points satisfy both equations.
"""

import math

from mhb.figlib import FULL, figure

Y = (math.sqrt(5) - 1) / 2
PTS = [(-math.sqrt(Y), Y), (math.sqrt(Y), Y)]
assert all(abs(x * x + y * y - 1) < 1e-12 and abs(y - x * x) < 1e-12 for x, y in PTS)
assert (-1 - math.sqrt(5)) / 2 < 0                     # the other root of y^2 + y - 1 has no real x
R = 1.45

ALT = ("Three panels with x and y axes. Left: the unit circle x^2 + y^2 = 1. Middle: the parabola y = x^2. Right: "
       "both curves together, with their two points of intersection marked, at about (-0.79, 0.62) and (0.79, 0.62).")


def frame(c):
    c.axes(-R, R, -R, R + 0.3, xlabel="x", ylabel="y", xticks=[], yticks=[], zero="")


def circle(c, color):
    c.circle((0, 0), 1.0, color=color, width=1.1)


def parabola(c, color):
    c.function(lambda x: x * x, -1.32, 1.32, ymax=R + 0.3, color=color, width=1.1)


@figure("a4-noeth-varieties", size=(FULL, 1.9), panels=3, alt=ALT)
def varieties(a, b, d):
    for c in (a, b, d):
        frame(c)
    circle(a, "accent")
    parabola(b, "accent")
    circle(d, "muted")
    parabola(d, "muted")
    for p in PTS:
        d.point(p, color="accent", r=2.6)
