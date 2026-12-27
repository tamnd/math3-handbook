"""N23, Chapter 11, fig:melh-periodic. The periodic part of the sum of 1 - exp(-x/2^k) over k >= 0.

The points are B(x) - log_2 x - g/ln 2 - 1/2 from the sum, times 10^6. The curve is the term with j = 1 and j = -1 of the
series for P. |Gamma(it)|^2 = pi/(t sinh(pi t)) gives its amplitude, and a fit at two points its phase. The program checks
the other points, the period and the amplitude 1.573158e-6.
"""

import math

from mhb.figlib import FULL, figure

EG = 0.5772156649015329
L2 = math.log(2)


def point(v):
    x = 2.0 ** v
    parts = []
    for k in range(80):
        parts.append(-math.expm1(-x / 2 ** k))
    parts += [-v, -EG / L2, -0.5]
    return 1e6 * math.fsum(parts)


W = 2 * math.pi
AMP = 1e6 * 2 / L2 * math.sqrt(math.pi / (W / L2 * math.sinh(math.pi * W / L2)))
CO, SI = point(5.0), point(5.25)


def curve(v):
    return CO * math.cos(W * v) + SI * math.sin(W * v)


assert abs(AMP - 1.573158) < 2e-6 and abs(math.hypot(CO, SI) - AMP) < 1e-5
VS = [4 + _j / 12 for _j in range(37)]
assert all(abs(point(_v) - curve(_v)) < 1e-5 for _v in VS)
assert all(abs(point(_v) - point(_v + 1)) < 1e-6 for _v in VS[:12])

ALT = ("A smooth wave with three periods over the axis from 4 to 7. It goes up to about 1.57 and down to about minus 1.57 in "
       "units of ten to the minus 6. It starts at 1.2, has its first top near 4.1 and its first bottom near 4.6. Dots at 37 "
       "places lie on it.")


@figure("n23-melh-periodic", size=(FULL * 0.85, 2.1), aspect="auto", alt=ALT)
def periodic(c):
    c.axes(4, 7.25, -2, 2, xlabel="", ylabel=r"10^6 P", xticks=[4, 5, 6, 7], yticks=[-1, 0, 1], over=0.12,
           zero="", origin=(4, 0))
    c.label((7.42, 0), r"\log_2 x", pos="above left", size="small", gap=3)
    c.function(curve, 4, 7, n=300, color="series1", width=1.1)
    for v in VS:
        c.point((v, point(v)), color="series2", r=1.5)
