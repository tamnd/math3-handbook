"""A5, Chapter 3, fig:rcc-pentagon. The regular pentagon from 2 cos 72 = (sqrt 5 - 1)/2.

M = -1/2; the circle with centre M through i has radius sqrt(5)/2 and meets the positive real axis at
eta = (sqrt 5 - 1)/2; the perpendicular at eta/2 = cos 72 meets the unit circle at zeta and zeta^4. The program
checks these and that the five corners are the fifth roots of unity.
"""

import cmath
import math

from mhb.figlib import figure, tint

M = -0.5
RAD = abs(complex(0, 1) - M)
assert abs(RAD - math.sqrt(5) / 2) < 1e-12
ETA = M + RAD
assert abs(ETA - (math.sqrt(5) - 1) / 2) < 1e-12
assert abs(ETA / 2 - math.cos(2 * math.pi / 5)) < 1e-12
Z = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
assert all(abs(z ** 5 - 1) < 1e-12 for z in Z)
assert abs(Z[1].real - ETA / 2) < 1e-12 and abs(Z[1].imag - math.sqrt(1 - ETA ** 2 / 4)) < 1e-12

ALT = ("The unit circle with axes. A dashed circle with centre M at minus one half passes through i and meets the "
       "positive real axis at eta. A vertical dashed line at eta over 2 meets the unit circle at zeta above and zeta "
       "to the fourth below. The regular pentagon with corners 1, zeta, zeta squared, zeta cubed and zeta to the "
       "fourth is shaded.")


@figure("a5-rcc-pentagon", size=(3.3, 3.0), alt=ALT)
def pentagon(c):
    c.axes(-1.25, 1.3, -1.2, 1.25, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c.circle((0, 0), 1, color="ink", width=0.6)
    pts = [(z.real, z.imag) for z in Z]
    c.region(pts, k=0.88, edge="accent", width=1.0)
    c.circle((M, 0), RAD, color="muted", width=0.5, dash="dashed")
    c.helper((ETA / 2, -1.1), (ETA / 2, 1.1))
    c.point((M, 0), "M", pos="below left", r=1.8)
    c.point((0, 1), "i", pos="above left", r=1.8)
    c.point((ETA, 0), r"\eta", pos="below right", r=2.0)
    c.point((ETA / 2, 0), r"\tfrac{\eta}{2}", pos="below left", r=1.6, size="footnotesize")
    names = ["1", r"\zeta", r"\zeta^2", r"\zeta^3", r"\zeta^4"]
    # the label 1 sits above right, off the real axis
    poss = ["above right", "above right", "above left", "below left", "below right"]
    for q, nm, pos in zip(pts, names, poss):
        c.point(q, nm, pos=pos, color="accent", r=2.2, lcolor="ink")
