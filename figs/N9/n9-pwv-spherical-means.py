"""N9, Chapter 6, fig:pwv-spherical-means. Spheres around a point, and the mean of cos y_1 in R^3 against r.

The mean over the sphere of the radius r around 0 is half the integral of cos(r z) over [-1, 1], which is sin(r)/r. The
program compares this with the midpoint rule at three radii and checks the values for r and -r.
"""

import math

from mhb.figlib import FULL, figure

RADII = (0.5, 1.0, 1.5)


def mean(r):
    return math.sin(r) / r if r else 1.0


for r in RADII + (4.0,):
    rule = sum(math.cos(r * (-1 + (2 * i + 1) / 4000)) for i in range(4000)) / 4000
    assert abs(rule - mean(r)) < 1e-6 and mean(r) == mean(-r)

ALT = ("Two panels. (a) A point x and three circles around it with the radii 0.5, 1 and 1.5; an arrow of the "
       "length r goes from x to the outer one. (b) A curve against r from -6.5 to 6.5, symmetric about the "
       "vertical axis, with the top 1 at r = 0, the value 0 at r = -pi and pi, and small negative values beyond.")


@figure("n9-pwv-spherical-means", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def draw(left, right):
    s = 1.45                                      # this panel is drawn with one scale for both axes
    left.view(-1.75 * s, 1.75 * s, -1.7, 1.7)
    for r in RADII:
        left.circle((0, 0), r, color="series1", width=0.9)
    left.point((0, 0), color="ink")
    left.label((0, 0), "x", pos="below left", size="footnotesize", gap=3)
    a = math.radians(35)
    left.arrow((0, 0), (1.5 * math.cos(a), 1.5 * math.sin(a)), color="ink", width=0.7)
    left.label((1.24 * math.cos(a), 1.24 * math.sin(a)), "r", pos="above left", size="footnotesize", gap=2)
    right.axes(-6.8, 6.8, -0.35, 1.15, xlabel="r", ylabel="", xticks=[], yticks=[], over=0.1, zero="")
    for a, name, pos in ((-math.pi, r"-\pi", "above left"), (math.pi, r"\pi", "above right")):
        right.segment((a, -0.02), (a, 0.02), color="ink", width=0.6)
        right.label((a, 0), name, pos=pos, size="footnotesize", gap=3)
    right.label((0, 1), "1", pos="above right", size="footnotesize", gap=3)
    right.function(mean, -6.5, 6.5, n=261, color="series2", width=1.2)
