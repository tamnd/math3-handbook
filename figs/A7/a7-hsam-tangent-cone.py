"""A7, Chapter 9, fig:hsam-tangent-cone. The node y^2 = x^2 + x^3 and the cusp y^2 = x^3 with their tangent cones.

The node has the parameter form (t^2 - 1, t^3 - t) and the cusp (t^2, t^3). The program checks both, and checks that
the lowest forms are y^2 - x^2 and y^2: on the curve scaled by e the rest of the equation is of size e.
"""

from mhb.figlib import WIDE, figure

T = [-1.45 + 2.9 * k / 160 for k in range(161)]
NODE = [(t * t - 1, t ** 3 - t) for t in T]
CUSP = [(t * t, t ** 3) for t in (-1.05 + 2.1 * k / 120 for k in range(121))]
assert all(abs(y * y - x * x - x ** 3) < 1e-9 for x, y in NODE)
assert all(abs(y * y - x ** 3) < 1e-9 for x, y in CUSP)
E = 1e-3
for x, y in ((0.3, 0.8), (-0.5, 0.2)):
    assert abs(((E * y) ** 2 - (E * x) ** 2 - (E * x) ** 3) / E ** 2 - (y * y - x * x)) < 2 * E
    assert abs(((E * y) ** 2 - (E * x) ** 3) / E ** 2 - y * y) < 2 * E

ALT = ("Two panels. Left, a curve with a loop to the left of the origin that crosses itself there, with the two red "
       "lines y = x and y = -x through the crossing. Right, a curve with a cusp at the origin that opens to the right, "
       "with the red line y = 0 drawn double.")
RED = "red"


@figure("a7-hsam-tangent-cone", size=(WIDE * 0.85, 2.2), panels=2, alt=ALT)
def tangent_cone(c, d):
    for s in (-1, 1):
        c.segment((-1.05, -1.05 * s), (1.05, 1.05 * s), color=RED, width=0.9)
    c.path(NODE, color="accent", width=1.2)
    c.point((0, 0), color="ink")
    c.label((0, -1.5), "y^2 = x^2 + x^3", pos="below", size="footnotesize")
    for off in (-0.02, 0.02):
        d.segment((-0.7, off), (1.3, off), color=RED, width=0.7)
    d.path(CUSP, color="accent", width=1.2)
    d.point((0, 0), color="ink")
    d.label((0.3, -1.5), "y^2 = x^3", pos="below", size="footnotesize")
