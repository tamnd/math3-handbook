"""N10, Chapter 13, fig:jul-mandelbrot. The Mandelbrot set with its main cardioid and the disc of period 2.

M is drawn as the inside of |f_c^60(0)| = 2 on a grid of 560 by 500 points over [-2.1, 0.6] x [-1.2, 1.2] (julkit),
simplified to 0.6 of a cell. The accent curves are the boundary of the main cardioid, c = lambda/2 - lambda^2/4 with
|lambda| = 1 (prop:jul-cardioid), and the circle |c + 1| = 1/4 that bounds the parameters with an attracting cycle of
period 2. Marked: the cusp 1/4, the point -3/4 where they touch, the tip -2, and the centres of the rabbit c = -0.1226
+ 0.7449i and of the airplane c = -1.7549, where 0 has period 3. The program checks that the cardioid and the disc
lie inside the drawn set at the grid points.
"""

import cmath
import math

import numpy as np
from julkit import RABBIT, modulus_field, outlines, plane

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

X0, X1, Y0, Y1 = -2.1, 0.6, -1.2, 1.2
C = plane(X0, X1, Y0, Y1, 560, 500)
F = modulus_field(C, C, 59)
SHAPES = outlines(F, 2.0, X0, X1, Y0, Y1)
AIRPLANE = -1.7548776662466927
assert abs(AIRPLANE ** 3 + 2 * AIRPLANE ** 2 + AIRPLANE + 1) < 1e-12

inside = (np.abs(C + 1) < 0.25) | (np.abs(1 - np.sqrt(1 - 4 * C)) < 1)
assert np.all(F[inside] <= 2)

CARDIOID = [lam / 2 - lam * lam / 4 for lam in (cmath.exp(2j * math.pi * k / 240) for k in range(240))]

ALT = ("The Mandelbrot set in grey: a heart-shaped body with its cusp at the right on the real axis, a round bulb on "
       "its left, and many smaller bulbs, with a spike to the left ending at -2. The heart outline and the circle of "
       "the left bulb are traced in accent; five points are marked.")


@figure("n10-jul-mandelbrot", size=(FULL, 2.9), aspect="equal", alt=ALT)
def mandelbrot(c):
    c.view(X0, X1, Y0, Y1)
    c.line((X0, 0), (X1, 0), color="muted", width=style.AXIS)
    for s in SHAPES:
        c.path(s, color=None, closed=True, fill=tint("ink", 0.7))
    c.path([(z.real, z.imag) for z in CARDIOID], color="accent", width=style.CURVE, closed=True)
    c.circle((-1, 0), 0.25, color="accent", width=style.CURVE)
    c.point((0.25, 0))
    c.label((0.25, 0), "1/4", pos="right", gap=5, halo=True)
    c.point((-0.75, 0), "-3/4", pos="below right")
    c.point((-2, 0), "-2", pos="below")
    c.point((AIRPLANE, 0), "-1.7549", pos="above")
    c.point((RABBIT.real, RABBIT.imag), r"-0.1226 + 0.7449i", pos="above right")
