"""N5, Chapter 1, fig:hol-level-curves.

The level curves of u = Re z^2 = x^2 - y^2 and v = Im z^2 = 2xy for the levels 0, +-1/2, +-1, +-2, in the square
[-2, 2] x [-2, 2]. Away from 0 each curve u = c meets each curve v = d at a right angle: the gradients (2x, -2y) and
(2y, 2x) are orthogonal. At 0, where the derivative 2z is 0, the level curves u = 0 (the two diagonals) and v = 0 (the
two axes) meet at the angle pi/4.

The method: the program samples the hyperbolas and checks that the gradients are orthogonal at the crossing points of
pairs of curves, found by solving x^2 - y^2 = c, 2xy = d in closed form.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (0.5, 1, 2)
for c in (-2, -1, -0.5, 0.5, 1, 2):
    for d in (-2, -1, -0.5, 0.5, 1, 2):
        w = complex(c, d) ** 0.5
        x, y = w.real, w.imag
        assert abs(x * x - y * y - c) < 1e-12 and abs(2 * x * y - d) < 1e-12
        assert abs(2 * x * 2 * y + (-2 * y) * 2 * x) < 1e-12
T = [i / 100 for i in range(-200, 201)]
ALT = ("A square plot with two families of hyperbolas. The curves of the first family open left and right and up and "
       "down, with the diagonals as the level 0. The curves of the second family lie in the quadrants, with the axes "
       "as the level 0. Away from 0, every curve of one family crosses the curves of the other at right angles.")


def clip(pts):
    return [p for p in pts if abs(p[0]) <= 2.0 and abs(p[1]) <= 2.0]


@figure("n5-hol-level-curves", size=(FULL * 0.42, 2.3), alt=ALT)
def levels(c):
    c.view(-2.2, 2.3, -2.2, 2.3)
    c.polygon([(-2, -2), (2, -2), (2, 2), (-2, 2)], color="muted", width=0.4)
    for s in (1, -1):
        c.segment((-2, -2 * s), (2, 2 * s), color="series1", width=0.6)
    c.segment((-2, 0), (2, 0), color="series2", width=0.6)
    c.segment((0, -2), (0, 2), color="series2", width=0.6)
    for k in LEVELS:
        r = math.sqrt(k)
        for sx in (1, -1):
            c.curve(clip([(sx * r * math.cosh(t), r * math.sinh(t)) for t in T]), color="series1", width=0.6)
            c.curve(clip([(r * math.sinh(t), sx * r * math.cosh(t)) for t in T]), color="series1", width=0.6)
        q = math.sqrt(k / 2)
        for sx in (1, -1):
            for sy in (1, -1):
                c.curve(clip([(sx * q * math.exp(t), sy * q * math.exp(-t)) for t in T]), color="series2",
                        width=0.6)
    c.label((2, 0.15), "x", pos="right", size="scriptsize")
    c.label((0.1, 2), "y", pos="above", size="scriptsize")
