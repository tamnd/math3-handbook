"""N5, Chapter 5, fig:laur-pole.

log10 |f(t e^{i pi/4})| against log10 t for 1e-3 <= t <= 1. For 1/sin z (a simple pole) the graph is close to a
line of slope -1; for 1/(1 - cos z) (a double pole) it is close to a line of slope -2, shifted up by log10 2 = 0.301.

The method: the program fits the slopes on [1e-3, 1e-2] and checks the shift.
"""

import cmath
import math

from mhb.figlib import HALF, figure

D = cmath.exp(1j * math.pi / 4)


def g1(t):
    return math.log10(abs(1 / cmath.sin(t * D)))


def g2(t):
    return math.log10(abs(1 / (1 - cmath.cos(t * D))))


s1 = (g1(1e-2) - g1(1e-3)) / 1.0
s2 = (g2(1e-2) - g2(1e-3)) / 1.0
assert abs(s1 + 1) < 1e-3 and abs(s2 + 2) < 1e-3
assert abs(g2(1e-3) - (6 + math.log10(2))) < 1e-4 and round(math.log10(2), 3) == 0.301
US = [-3 + 3 * k / 200 for k in range(201)]
ALT = ("A graph with log t from -3 to 0 across and log |f| up. Two nearly straight falling lines: one from 3 down "
       "to about 0 with slope -1, and a steeper one from about 6.3 down to about 0.3 with slope -2.")


@figure("n5-laur-pole", size=(HALF, 2.1), aspect="auto", alt=ALT)
def pole(a):
    a.view(-3.7, 0.7, -0.8, 7.0)
    a.axes(-3.3, 0.2, -0.4, 6.6, xlabel=r"\log_{10} t", ylabel="", xticks=[-3, -2, -1], yticks=[2, 4, 6],
           origin=(-3.3, 0.0), zero="", over=0.25)
    a.curve([(u, g1(10 ** u)) for u in US], color="series1", width=0.9)
    a.curve([(u, g2(10 ** u)) for u in US], color="series2", width=0.9, dash="dashed")
    a.label((-2.2, g1(10 ** -2.2)), r"\frac{1}{\sin z}", pos="below left", size="scriptsize", color="series1")
    a.label((-1.6, g2(10 ** -1.6)), r"\frac{1}{1 - \cos z}", pos="above right", size="scriptsize",
            color="series2")
