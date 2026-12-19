"""N10, Chapter 11, fig:erg-histogram. Where an orbit of the logistic map at mu = 4 spends its time.

The program follows the orbit of x = 0.3 under L(x) = 4x(1 - x) for 10^6 steps in floating point and draws the
histogram of the points in 40 bins of width 1/40, scaled so that the bars have area 1. The curve is the density
1/(pi sqrt(x(1 - x))) of prop:erg-logistic-density. The exact mass of a bin [a, b] under the density is
(2/pi)(arcsin sqrt b - arcsin sqrt a). The program checks that every bar is within 3 percent of the mass of its
bin divided by the width, that the exact height of the two end bins is 4.043, and that the average of x along the orbit is
within 0.001 of 1/2.
"""

import math

from mhb.figlib import WIDE, figure, style

from ergkit import density_histogram, logistic_orbit
from n10tick import halo_ticks

N, BINS = 1000000, 40
ORBIT = logistic_orbit(0.3, N)
BARS = density_histogram(ORBIT, BINS)


def mass(a, b):
    return 2 / math.pi * (math.asin(math.sqrt(b)) - math.asin(math.sqrt(a)))


for a, b, h in BARS:
    assert abs(h / (mass(a, b) * BINS) - 1) < 0.03, (a, h)
assert abs(mass(0, 1 / BINS) * BINS - 4.043) < 0.0005
assert abs(math.fsum(ORBIT) / N - 0.5) < 0.001
YMAX = 4.5
SY = 0.25    # the canvas shrinks heights by SY


def rho(x):
    return 1 / (math.pi * math.sqrt(x * (1 - x)))


ALT = ("A histogram of forty bars over the interval from 0 to 1, low and flat in the middle at about 0.64 and rising "
       "steeply at both ends, where the two end bars reach about 4. The curve of the density in "
       "the accent follows the tops of the bars.")


@figure("n10-erg-histogram", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def histogram(c):
    c.view(-0.08, 1.12, -0.12, SY * YMAX + 0.15)
    for a, b, h in BARS:
        t = SY * min(h, YMAX)
        c.path([(a, 0), (b, 0), (b, t), (a, t)], color="muted", closed=True, width=style.CTRL, fill="light")
    x0 = (1 - math.sqrt(1 - 4 / (math.pi * YMAX) ** 2)) / 2    # rho(x0) = YMAX
    c.curve([(x, SY * rho(x)) for x in (x0 + (1 - 2 * x0) * k / 400 for k in range(401))], color="accent",
            width=style.CURVE)
    c.axes(0, 1, 0, SY * YMAX, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[SY, 2 * SY, 3 * SY, 4 * SY],
           yticklabels=["1", "2", "3", "4"], over=0.06)
    halo_ticks(c)
