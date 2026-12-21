"""N7, Chapter 8, fig:sptr-circles. The means of g(z) = 1/(z - 1) + 1/(z - 2) on circles about 0.

The diagonal matrix with the entries 1 and 2 has the spectrum {1, 2}. With x = (1, 1) and f(y) = y_1 + y_2, the
function g(z) = f(R(z) x) has the mean m(r) = -3/2 on the circle of radius r for r < 1, -1/2 for 1 < r < 2, and 0 for
r > 2. The program checks these values by the trapezoid rule in the angle, which is exact up to rounding here.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ROOTS = [1, 2]
RADII = [0.5, 1.5, 2.5]
STEPS = 2000


def g(z):
    return sum(1 / (z - a) for a in ROOTS)


def mean(r):
    return sum(g(r * cmath.exp(2j * math.pi * k / STEPS)) for k in range(STEPS)) / STEPS


def m(r):
    return -sum(1 / a for a in ROOTS if r < a)


for r in [0.3, 0.5, 0.9, 1.2, 1.5, 1.8, 2.2, 2.5, 3.0]:
    assert abs(mean(r) - m(r)) < 1e-9

ALT = ("Two panels. Left: the complex plane with dots at 1 and 2 on the real axis, three circles about 0 of the "
       "radii 1/2, 3/2 and 5/2, and a shaded ring between the radii 5/4 and 7/4, which contains neither dot. Right: "
       "the graph of the mean m(r) against r, a step function with the value -3/2 for r below 1, -1/2 between 1 "
       "and 2, and 0 above 2, with open circles at the jumps.")


@figure("n7-sptr-circles", size=(FULL * 0.95, 2.1), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def circles(plane, graph):
    plane.view(-2.8, 2.8, -2.8, 2.8)
    plane.segment((-2.75, 0), (2.75, 0), color="muted", width=0.4)
    plane.segment((0, -2.75), (0, 2.75), color="muted", width=0.4)
    out = [(1.75 * math.cos(t), 1.75 * math.sin(t)) for t in (2 * math.pi * k / 144 for k in range(145))]
    inn = [(1.25 * math.cos(-t), 1.25 * math.sin(-t)) for t in (2 * math.pi * k / 144 for k in range(145))]
    plane.region(out + inn, color="accent")
    for r in RADII:
        plane.circle((0, 0), r, color="accent", width=0.8)
    for a in ROOTS:
        plane.point((a, 0), label=str(a), pos="below", size="scriptsize", halo=True)
    graph.aspect = "auto"
    graph.axes(0, 3.2, -1.8, 0.4, xlabel="r", ylabel="m", xticks=[1, 2, 3], yticks=[-1.5, -0.5], over=0.06)
    for a, b in ((0, 1), (1, 2), (2, 3)):
        graph.segment((a, m((a + b) / 2)), (b, m((a + b) / 2)), color="accent", width=1.2)
    for a in ROOTS:
        graph.point((a, m(a - 0.5)), hollow=True, color="accent")
        graph.point((a, m(a + 0.5)), hollow=True, color="accent")
