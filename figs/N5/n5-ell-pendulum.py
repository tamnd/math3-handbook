"""N5, Chapter 13, fig:ell-pendulum.

The period T of a pendulum that swings to the angle theta0, divided by the period 2 pi sqrt(L/g) of small swings:
T / (2 pi sqrt(L/g)) = (2/pi) K(sin(theta0/2)), where K(k) is the complete elliptic integral of the first kind. The
ratio is 1 for small swings, 1.0174 at 30 degrees, 1.1803 at 90 degrees, and it grows without bound as theta0 tends to
180 degrees.

The method: K(k) = pi / (2 M(1, sqrt(1 - k^2))) with the arithmetic-geometric mean M, as in the chapter. The program
checks K against the midpoint rule with 20000 steps at three angles, and checks the values at 30 and 90 degrees.
"""

import math

from mhb.figlib import FULL, figure


def agm(a, b):
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def K(k):
    return math.pi / (2 * agm(1, math.sqrt(1 - k * k)))


def K_mid(k, n=20000):
    h = math.pi / 2 / n
    return h * sum(1 / math.sqrt(1 - (k * math.sin((j + 0.5) * h)) ** 2) for j in range(n))


for deg in (30, 90, 150):
    k = math.sin(math.radians(deg) / 2)
    assert abs(K(k) - K_mid(k)) < 1e-8


def ratio(deg):
    return 2 / math.pi * K(math.sin(math.radians(deg) / 2))


assert abs(ratio(30) - 1.0174) < 1e-4 and abs(ratio(90) - 1.1803) < 1e-4
DEGS = [180 * j / 600 for j in range(0, 598)]
PTS = [(d, ratio(d)) for d in DEGS if ratio(d) <= 3.05]
SX, SY = 1 / 40, 1.0

ALT = ("A graph with the amplitude in degrees from 0 to 180 on the horizontal axis and the ratio of periods from 1 to "
       "3 on the vertical axis. The curve starts flat at 1, passes 1.18 at 90 degrees, and rises steeply near 180 "
       "degrees. A dashed horizontal line marks the value 1 of small swings.")


@figure("n5-ell-pendulum", size=(FULL * 0.65, 2.2), alt=ALT)
def pendulum(c):
    c.view(-0.6, 5.0, 0.55, 3.35)
    c.axes(0, 180 * SX, 0.8, 3.0, xlabel=r"\theta_0", ylabel=r"T / T_0", xticks=[45 * SX, 90 * SX, 135 * SX, 180 * SX],
           xticklabels=["45", "90", "135", "180"], yticks=[1, 2, 3], origin=(0, 0.8), zero="", over=0.25)
    c.helper((0, 1), (180 * SX, 1))
    c.helper((180 * SX, 0.8), (180 * SX, 3.0))
    c.curve([(d * SX, r) for d, r in PTS])
    c.point((90 * SX, ratio(90)), "1.180", pos="above left")
