"""G7, Chapter 5, fig:tspc-generic. Fibres in characteristic 0 and in characteristic 2.

Left: x^2 + y^2 = t. Right: in characteristic 2 the fibre y^2 - x^3 = t is (y - c)^2 = x^3 with c^2 = t. The figure draws the
real curves (y - c)^2 = x^3, in a scale that keeps them apart. The program checks the identity (y - c)^2 = y^2 + c^2 for integers modulo 2.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

assert all(((y - c)**2 - y * y - c * c) % 2 == 0 for y in range(4) for c in range(4))
TS = (0.3, 0.9, 1.7)
s = np.linspace(-1.05, 1.05, 81)
ALT = ("Left: three circles around a thick point. Right: four equal curves with cusps, one above the other. The cusps lie on a "
       "dashed upright line W.")


@figure("g7-tspc-generic", size=(WIDE * 0.95, 2.2), panels=2, alt=ALT)
def generic(left, right):
    left.view(-1.9, 1.9, -1.5, 1.5)
    for t in TS:
        left.circle((0, 0), math.sqrt(t), color="accent", width=style.CURVE)
    left.point((0, 0), color="ink", r=2.4)
    right.view(-0.9, 2.1, -1.35, 1.6)
    for c in (-0.96, -0.32, 0.32, 0.96):
        right.path(np.column_stack([1.6 * s * s, c + 0.26 * s**3]), color="accent", width=style.VECTOR)
        right.point((0, c), color="ink", r=1.8)
    right.segment((0, -1.25), (0, 1.3), color="ink", width=0.8, dash="dashed")
    right.label((0, 1.3), "W", pos="right", gap=4)
    left.caption, right.caption = "$x^2 + y^2 = t$", "$y^2 - x^3 = t$"
