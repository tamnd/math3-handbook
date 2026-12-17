"""A5, Chapter 1, fig:fext-cube-roots. The three complex roots of x^3 - 2.

They are theta, omega theta and omega^2 theta, with theta the real cube root of 2 and omega = e^(2 pi i/3), at the
corners of an equilateral triangle on the circle of radius theta. The program checks that each point is a root.
"""

import cmath
import math

from mhb.figlib import figure

T = 2 ** (1 / 3)
W = cmath.exp(2j * math.pi / 3)
ROOTS = [T, W * T, W * W * T]
assert all(abs(z ** 3 - 2) < 1e-12 for z in ROOTS)
NAMES = [r"\theta", r"\omega\theta", r"\omega^2\theta"]

ALT = ("The complex plane with a dashed circle of radius the cube root of 2 about 0. Three dots on it form an "
       "equilateral triangle: theta on the positive real axis, omega theta in the upper left, and omega squared theta "
       "in the lower left.")


@figure("a5-fext-cube-roots", size=(3.0, 2.6), alt=ALT)
def roots(c):
    c.axes(-1.6, 1.6, -1.45, 1.45, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="")
    c.circle((0, 0), T, color="muted", width=0.5, dash="dashed")
    pts = [(z.real, z.imag) for z in ROOTS]
    c.polygon(pts, color="accent", width=0.6, fill=None)
    for p, nm, pos in zip(pts, NAMES, ("below right", "above left", "below left")):
        c.point(p, nm, pos=pos, color="accent", r=2.4, lcolor="ink")
