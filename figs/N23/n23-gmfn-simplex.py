"""N23, Chapter 1, fig:gmfn-simplex. The simplex S_3 and its cut at the height x_3 = 0.4.

S_3 is the set of all points with positive coordinates and with the sum below 1. Its cut at x_3 = y has the corners
(0, 0, y), (1 - y, 0, y) and (0, 1 - y, y). The program checks that these points are on the edges of S_3, that two sides of
the cut have the length 1 - y = 0.6, and that the integral of the areas (1 - y)^2/2 is the volume 1/6.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

Y = 0.4
O, E1, E2, E3 = (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)
CUT = [(0, 0, Y), (1 - Y, 0, Y), (0, 1 - Y, Y)]

assert all(abs(sum(p) - 1) < 1e-12 for p in CUT[1:])
assert all(abs(math.dist(CUT[0], p) - 0.6) < 1e-12 for p in CUT[1:])
_N = 1000
assert abs(sum((1 - (_i + 0.5) / _N) ** 2 / 2 for _i in range(_N)) / _N - 1 / 6) < 1e-6

ALT = ("A tetrahedron with one corner at the origin and one corner on each of the three coordinate axes, at the distance 1. "
       "A filled triangle parallel to the ground plane cuts it at the height y = 0.4. The two sides of the triangle on "
       "the vertical coordinate planes have the length 1 - y.")


@figure("n23-gmfn-simplex", size=(FULL * 0.6, 2.7), alt=ALT)
def simplex(c):
    c.camera = Camera(azimuth=32, elevation=20)
    c.axes3(length=1.3, labels=("x_1", "x_2", "x_3"))
    c.polygon3([O, E1, E2], fill="series1", k=0.94, opacity=0.6, edge=None)
    c.polygon3(CUT, fill="series2", k=0.55, opacity=0.8, edge="series2", width=0.9)
    for p, q in ((E1, E2), (E2, E3), (E1, E3)):
        c.segment3(p, q, color="series1", width=1.0)
    for p in (E1, E2, E3):
        c.segment3(O, p, color="series1", width=0.7, dash="dashed")
    c.label(E1, "1", pos="above left", size="footnotesize", gap=3)
    c.label(E2, "1", pos="above right", size="footnotesize", gap=3)
    c.label(E3, "1", pos="above right", size="footnotesize", gap=3)
    c.label(O, "0", pos="below", size="footnotesize", gap=3)
    c.label((0, 0, Y), "y", pos="above left", size="footnotesize", gap=3)
    c.label(((1 - Y) / 2, 0, Y), "1 - y", pos="below left", size="scriptsize", color="series2", gap=2)
