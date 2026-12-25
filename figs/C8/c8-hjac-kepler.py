"""C8, Chapter 9, fig:hjac-kepler. The running orbit from the separated equations and from Newton's equation.

The curve is a Runge-Kutta solution over one period. The dots are (r, theta) with r = (r0 + r1)/2 - (r1 - r0)/2 cos s
for s in steps of pi/8, and theta from the quadrature of M dr/(r^2 p_r) with three Gauss points per part. The program
asserts that both have the eccentricity 0.44, and that the dots lie on the ellipse r = 1.44/(1 + 0.44 cos theta).
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, elements, period, rk4

from mhb.figlib import figure

R0, R1 = 1.0, 18 / 7
NODES = ((-math.sqrt(0.6), 5 / 9), (0.0, 8 / 9), (math.sqrt(0.6), 5 / 9))


def radius(s):
    return (R0 + R1) / 2 - (R1 - R0) / 2 * math.cos(s)


def theta(s1, n=40):
    out, h = 0.0, s1 / n
    for k in range(n):
        for x, w in NODES:
            s = h * (k + (1 + x) / 2)
            r = radius(s)
            pr = math.sqrt(2 * (-0.28 + 1 / r) - 1.44 / r ** 2)
            out += h / 2 * w * 1.2 / (r * r * pr) * (R1 - R0) / 2 * math.sin(s)
    return out


DOTS = []
for j in range(9):
    s = j * math.pi / 8
    r, th = radius(s), theta(s) if j else 0.0
    assert abs(r - 1.44 / (1 + 0.44 * math.cos(th))) < 1e-9
    DOTS.append((r * math.cos(th), r * math.sin(th)))
    if 0 < j < 8:
        DOTS.append((r * math.cos(th), -r * math.sin(th)))
assert abs((R1 - R0) / (R1 + R0) - 0.44) < 1e-12
RUN = rk4(central(), [*X0, *V0], period(25 / 14), 6000)
R = np.hypot(RUN[:, 0], RUN[:, 1])
assert abs((R.max() - R.min()) / (R.max() + R.min()) - 0.44) < 1e-6
assert abs(elements(RUN[3000, :2], RUN[3000, 2:])[4] - 0.44) < 1e-9

ALT = ("An ellipse with its focus marked right of the middle. Sixteen dots lie exactly on the curve, spread "
       "symmetrically above and below the long axis.")


@figure("c8-hjac-kepler", size=(3.6, 2.5), alt=ALT)
def kepler(c):
    c.axes(-2.9, 1.5, -1.9, 1.9, xlabel="x_1", ylabel="x_2", xticks=(), yticks=(), zero="")
    c.curve([(float(x), float(y)) for x, y in RUN[::50, :2]])
    for p in DOTS:
        c.point(p, color="ink", r=1.7)
    c.point((0, 0), color="ink", hollow=True, r=2.2)
