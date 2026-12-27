"""N23, Chapter 7, fig:hygf-pendulum. The period T of a pendulum over T_0 = 2 pi sqrt(l/g), against the amplitude.

T/T_0 = (2/pi) K(sin(theta_0/2)) = 1/M(1, cos(theta_0/2)) with the arithmetic-geometric mean M. The two lower curves are
partial sums of the series in k. The unit on the horizontal axis is 45 degrees.
"""

import math

from mhb.figlib import FULL, figure


def ratio(deg):
    a, b = 1.0, math.cos(math.radians(deg) / 2)
    while abs(a - b) > 1e-15:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 1 / a


def two(deg):
    return 1 + math.sin(math.radians(deg) / 2) ** 2 / 4


def three(deg):
    return two(deg) + 9 * math.sin(math.radians(deg) / 2) ** 4 / 64


# the period from the integral of the energy equation, by the midpoint rule
_k, _n = math.sin(math.radians(45)), 200
_int = sum(1 / math.sqrt(1 - (_k * math.sin((j + 0.5) * math.pi / (2 * _n))) ** 2) for j in range(_n)) / _n
assert abs(ratio(90) - _int) < 1e-12 and abs(ratio(90) - 1.1803405990) < 1e-10
assert abs(ratio(175) - 2.8777) < 1e-4
assert all(two(d) < three(d) < ratio(d) for d in range(1, 176))

ALT = ("Three curves over the amplitudes from 0 to 175 degrees. All start at 1. The thick curve passes a dot at 90 degrees "
       "with the height 1.18, and near 180 degrees it goes up steeply to almost 2.9. The two partial sums stay below it "
       "and end near 1.25 and 1.39.")


@figure("n23-hygf-pendulum", size=(FULL * 0.8, 2.5), aspect="auto", alt=ALT)
def pendulum(c):
    c.axes(0, 4, 1, 3, xlabel=r"\theta_0", ylabel="T/T_0", xticks=[0, 1, 2, 3, 4],
           xticklabels=["0", r"45^\circ", r"90^\circ", r"135^\circ", r"180^\circ"], yticks=[1, 1.5, 2, 2.5, 3], over=0.12,
           zero="", origin=(0, 1))
    c.segment((4, 1), (4, 2.95), color="muted", width=0.5, dash="dashed")
    c.function(lambda x: two(45 * x), 0, 175 / 45, color="series2", width=1.0)
    c.function(lambda x: three(45 * x), 0, 175 / 45, color="series3", width=1.0)
    c.function(lambda x: ratio(45 * x), 0, 175 / 45, n=400, color="series1", width=1.9)
    c.point((2, ratio(90)), color="series1")
    c.label((4.02, 1.2), r"1 + \frac{k^2}{4}", pos="right", size="scriptsize", color="series2", gap=3)
    c.label((4.02, 1.45), r"1 + \frac{k^2}{4} + \frac{9k^4}{64}", pos="right", size="scriptsize", color="series3", gap=3)
