"""G8, Chapter 8, fig:chad-axis.

The isometry f of the hyperbolic plane that moves along the horizontal diameter by 0.9. The images of the points y on the
axis and x at distance 1 from the axis under f^k for k = -3 to 3, the segments between neighbours, and the curve of the
points at distance 1 from the axis. That curve is an arc of a circle through the ends of the axis.

The program checks sinh(d(x, fx)/2) = cosh(1) sinh(0.45) and that the images of x lie on the arc.
"""

import cmath
import math

from g8chadkit import Disc, dist, move
from mhb.figlib import FULL, figure

L, H = 0.9, 1.0


def f(k, z):
    return move(complex(math.tanh(k * L / 2)), z)


X = 1j * math.tanh(H / 2)
XS, YS = [f(k, X) for k in range(-3, 4)], [f(k, 0j) for k in range(-3, 4)]
D = dist(XS[3], XS[4])
assert abs(math.sinh(D / 2) - math.cosh(H) * math.sinh(L / 2)) < 1e-12
m = (X.imag ** 2 - 1) / (2 * X.imag)  # the centre of the circle through 1, -1 and X, on the vertical axis
R = X.imag - m
assert all(abs(abs(z - 1j * m) - R) < 1e-12 for z in XS)
a0 = cmath.phase(1 - 1j * m)
ARC = [1j * m + cmath.rect(R, a0 + (math.pi - 2 * a0) * k / 80) for k in range(81)]
print("displacement on the axis", L, "at distance", H, "is", round(D, 5))
ALT = ("A disc with a horizontal diameter and an arc above it with the same ends. Seven dots lie on each. The segments "
       "between the dots of the arc hang below the arc.")


@figure("g8-chad-axis", size=(0.55 * FULL, 2.6), alt=ALT)
def picture(a):
    d = Disc(a)
    d.path(ARC, color="muted", width=0.9, dash="densely dashed")
    d.seg(-1 + 0j, 1 + 0j, color="series1", width=1.3)
    for z, w in zip(XS, XS[1:]):
        d.seg(z, w, color="series2", width=1.1)
    for z in XS + YS:
        d.dot(z, r=1.3)
    d.label(XS[3], "x", pos="above")
    d.label(XS[4], r"\varphi(x)", pos="above right")
    d.label(YS[3], "y", pos="below")
    d.label(YS[4], r"\varphi(y)", pos="below")
    d.label(1 + 0j, "c", pos="right", color="series1")
