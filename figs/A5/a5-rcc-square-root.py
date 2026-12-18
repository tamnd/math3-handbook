"""A5, Chapter 3, fig:rcc-square-root. Square roots with ruler and compass.

Left: the circle on the diameter from -a to 1 meets the imaginary axis at i sqrt(a), here a = 2.5, since the angle in
a semicircle is right. Right: a square root of z = r e^(i phi) is sqrt(r) e^(i phi/2). The program checks both.
"""

import cmath
import math

from mhb.figlib import figure

A = 2.5
CX, RAD = (1 - A) / 2, (1 + A) / 2
H = math.sqrt(A)
assert abs(CX ** 2 + H ** 2 - RAD ** 2) < 1e-12
# the angle at i sqrt(a) is right: (-a - ih) . (1 - ih) = -a + h^2 = 0
assert abs(-A + H * H) < 1e-12

R, PHI = 2.25, math.radians(110)
Z = cmath.rect(R, PHI)
W = cmath.rect(math.sqrt(R), PHI / 2)
assert abs(W * W - Z) < 1e-12

ALT = ("Two panels. Left: the real axis with the points minus a and 1, a semicircle on the segment between them, and "
       "the point i root a where it crosses the imaginary axis, joined to both ends by a right triangle. Right: a "
       "point z at angle phi and distance r from 0, and the point root z at half the angle and distance root r.")


@figure("a5-rcc-square-root", size=(5.3, 2.1), panels=2, share=True, ratios=(1.15, 1), alt=ALT)
def roots(a, b):
    a.axes(-2.8, 1.3, -0.3, 1.9, xlabel="", ylabel="", xticks=(), yticks=(), zero="0")
    a.arc((CX, 0), RAD, 0, 180, color="ink", width=0.7)
    tri = [(-A, 0), (0, H), (1, 0)]
    a.polygon(tri, color="accent", width=0.9)
    a.right_angle((0, H), (-A, 0), (1, 0), color="accent")
    a.point((-A, 0), "-a", pos="below", r=1.8)
    a.point((1, 0), "1", pos="below", r=1.8)
    a.point((0, H), r"i\sqrt{a}", pos="above right", color="accent", r=2.4, lcolor="ink")

    b.axes(-1.1, 0.9, -0.3, 2.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="0")
    b.segment((0, 0), (Z.real, Z.imag), color="ink", width=0.7)
    b.segment((0, 0), (W.real, W.imag), color="accent", width=1.0)
    # The arc of phi has radius 0.8, outside the label of phi/2, and phi sits on it between sqrt z and the axis.
    b.arc((0, 0), 0.8, 0, math.degrees(PHI), color="ink", width=0.5)
    b.label((0.8 * math.cos(math.radians(72)), 0.8 * math.sin(math.radians(72))), r"\varphi", pos=72)
    b.angle((0, 0), (1, 0), (W.real, W.imag), r=14, color="accent", label=r"\varphi/2")
    b.point((Z.real, Z.imag), "z", pos="left", r=2.0)
    b.point((W.real, W.imag), r"\sqrt{z}", pos="right", color="accent", r=2.4, lcolor="ink")
