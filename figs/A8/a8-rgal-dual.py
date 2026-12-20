"""A8, Chapter 1, fig:rgal-dual. A representation of C_3 of degree 1 and its dual.

The generator g acts on the complex line by omega = exp(2 pi i / 3), so it moves 1 to omega to omega^2 and back to 1,
counterclockwise. The dual representation acts by rho(g^{-1})^T, which in degree 1 is omega^{-1} = omega^2, so the
same points are run through clockwise. The program checks omega^3 = 1, omega^{-1} = omega^2 and that the arrows on
the right join the points in the reverse order.
"""

import cmath
import math

from mhb.figlib import FULL, figure

W = cmath.exp(2j * math.pi / 3)
assert abs(W ** 3 - 1) < 1e-12
assert abs(1 / W - W ** 2) < 1e-12
LEFT = [W ** j for j in range(4)]
RIGHT = [(W ** 2) ** j for j in range(4)]
assert all(abs(RIGHT[j] - LEFT[3 - j]) < 1e-12 for j in range(4))

ALT = ("Two circles. Left: the points 1, omega and omega squared at the angles 0, 120 and 240 degrees, with arrows "
       "along the circle from 1 to omega, omega to omega squared and omega squared to 1, counterclockwise; below, "
       "rho of g equals omega. Right: the same points with the arrows clockwise; below, the dual sends g to omega "
       "squared, which is omega inverse.")

TEX = ["1", r"\omega", r"\omega^2"]


@figure("a8-rgal-dual", size=(FULL, 1.6), alt=ALT)
def dual(c):
    rad = 1.0
    for x0, step, tag in ((0.0, 1, r"\rho(g) = \omega"), (5.0, -1, r"\rho^{*}(g) = \omega^{2} = \omega^{-1}")):
        c.circle((x0, 0), rad, color="light", width=0.5)
        for j in range(3):
            a0 = 120 * j
            a = [math.radians(a0 + step * t) for t in range(12, 109, 4)]
            c.path([(x0 + rad * math.cos(t), rad * math.sin(t)) for t in a], color="accent", width=0.9, arrow="->")
        for j in range(3):
            t = math.radians(120 * j)
            c.point((x0 + rad * math.cos(t), rad * math.sin(t)), TEX[j], pos=120 * j, size="footnotesize")
        c.label((x0, -rad - 0.45), tag, pos="center", size="footnotesize")
