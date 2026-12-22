"""C8, Chapter 7, fig:hmec-legendre-map. The Legendre map of a free bead on an ellipse.

The bead of mass 1 is at (a cos q, b sin q) with a = 1.3 and b = 0.7, so L = m(q) v^2/2 with
m(q) = a^2 sin^2 q + b^2 cos^2 q, and p = m(q) v. Both bundles are cylinders with the angle q. The program asserts
m(q) against the length of the velocity, and that the curves of p stay between b^2 v and a^2 v.
"""

import math

import numpy as np
from hmeckit import Scene, cylinder_curve, grid

from mhb.figlib import FULL, figure, style

A, B = 1.3, 0.7


def m(q):
    return A * A * math.sin(q) ** 2 + B * B * math.cos(q) ** 2


for q in np.linspace(0, 6, 50):
    h = 1e-5
    dx = A * (math.cos(q + h) - math.cos(q - h)) / (2 * h)
    dy = B * (math.sin(q + h) - math.sin(q - h)) / (2 * h)
    assert abs(dx * dx + dy * dy - m(q)) < 1e-8
    assert B * B - 1e-12 <= m(q) <= A * A + 1e-12
assert abs(A * A - 1.69) < 1e-12 and abs(B * B - 0.49) < 1e-12

TOP = 1.75
CYL = grid(lambda u, v: np.array([math.sin(u), -math.cos(u), v]), -math.pi, math.pi, -TOP, TOP, 48, 8)
VS = (1.0, 0.5, 0.0, -0.5, -1.0)
ALT = ("Two vertical cylinders. On the left one, five horizontal circles at equal distances. On the right one, the "
       "middle circle is the same, and the other four curves bend: they are far from the middle circle at some angles "
       "and near it at others. A vertical line is marked on each cylinder at the same angle.")


@figure("c8-hmec-legendre-map", size=(FULL, 2.7), panels=2, view=(-90, 18), alt=ALT)
def both(a, b):
    us = np.linspace(-math.pi, math.pi, 361)
    for c, fac in ((a, lambda q: 1.0), (b, m)):
        s = Scene(c)
        s.surface(CYL, color="muted", edge=None, width=0.0, k=(0.80, 0.93))
        s.draw()
        for h in (-TOP, TOP):
            cylinder_curve(c, s.cam, [(u, h) for u in us], color="muted", width=style.CONSTR)
        q0 = 0.55
        cylinder_curve(c, s.cam, [(q0, h) for h in np.linspace(-TOP, TOP, 9)], color="ink", width=style.CONSTR)
        for v in VS:
            cylinder_curve(c, s.cam, [(u, fac(u) * v) for u in us], color="accent" if v else "ink",
                           width=style.CURVE if v else style.VECTOR)
        x = np.array([math.sin(q0), -math.cos(q0), 0.0])
        c.label(x + [0, 0, -TOP], "q", pos="below", size="footnotesize", gap=3)
    a.label((1.0, 0, 1.0), "v = 1", pos="right", size="footnotesize", gap=4)
    a.label((1.0, 0, 0.0), "v = 0", pos="right", size="footnotesize", gap=4)
    b.label((1.0, 0, m(math.pi / 2)), "v = 1", pos="right", size="footnotesize", gap=4)
    b.label((1.0, 0, 0.0), "v = 0", pos="right", size="footnotesize", gap=4)
    a.label((-1.0, 0, 1.35), "TQ", pos="left", gap=5)
    b.label((-1.0, 0, 1.35), "T^*Q", pos="left", gap=5)
