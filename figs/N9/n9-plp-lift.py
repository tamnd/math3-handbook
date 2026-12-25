"""N9, Chapter 3, fig:plp-lift. The function |x_1| and its harmonic lift on the unit disc, on the line x_2 = 0.

In the disc the lift is 2/pi + (4/pi) sum (-1)^(k+1) r^(2k) cos(2k theta)/(4k^2 - 1), eq:plp-lift-example. The program
checks the series on the circle against |cos theta|, compares its values inside with the Poisson integral, and checks
that the lift is above |x_1| and that its slope at r = 1 is less than 1.
"""

import math

from mhb.figlib import WIDE, figure

PI = math.pi


def lift(r, theta=0.0, terms=3000):
    s, q = 0.0, 1.0
    for k in range(1, terms + 1):
        q *= r * r
        if q < 1e-18:
            break
        s += (-1) ** (k + 1) * q * math.cos(2 * k * theta) / (4 * k * k - 1)
    return 2 / PI + 4 / PI * s


def poisson(r, n=4000):
    return sum((1 - r * r) / (1 - 2 * r * math.cos(t) + r * r) * abs(math.cos(t))
               for t in (2 * PI * (j + 0.5) / n for j in range(n))) / n


for th in (0, 0.7, 1.5):
    assert abs(lift(1, th) - abs(math.cos(th))) < 1e-4
for r in (0, 0.3, 0.8):
    assert abs(lift(r) - poisson(r)) < 1e-5
assert round(lift(0), 3) == 0.637 and all(lift(i / 50) > i / 50 for i in range(50))
SLOPE = (lift(0.995) - lift(0.985)) / 0.01
assert abs(SLOPE - 2 / PI) < 0.02
GRAPH = [(x, lift(abs(x))) for x in (-1 + i / 100 for i in range(201))]

ALT = ("Graphs over the line from -1.7 to 1.7. The dashed graph of |x_1| has a corner at 0. The solid graph of the lift "
       "is a smooth bowl between -1 and 1 with the lowest value 0.637 at 0, and it follows |x_1| outside. The solid "
       "graph has small corners at -1 and 1.")


@figure("n9-plp-lift", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-1.7, 1.7, 0, 1.75, xlabel="x_1", ylabel="", xticks=[-1, 1], yticks=[1], over=0.12)
    c.path([(-1, 1), (0, 0), (1, 1)], color="series1", width=0.9, dash="dashed")
    c.path([(-1.65, 1.65)] + GRAPH + [(1.65, 1.65)], color="series2", width=1.2)
    c.point((0, lift(0)), color="series2")
    c.label((0, lift(0)), r"\frac2\pi", pos="above right", size="footnotesize", color="series2", gap=4)
    c.label((-0.55, lift(0.55)), "V", pos="above", size="footnotesize", color="series2", gap=4)
    c.label((-0.45, 0.45), "v", pos="below left", size="footnotesize", color="series1", gap=3)
