"""G12, Chapter 5, fig:lhaa-opening.

The density of the angle of a random rotation on [0, pi]: 1/pi for a uniform angle (dashed) and (1 - cos t)/pi for
Haar measure (solid), with the two means.

The program checks the total 1 of both densities and the means 90 degrees and 126.48 degrees by Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def simpson(f, a, b, n=400):
    x = np.linspace(a, b, n + 1)
    y = np.array([f(t) for t in x])
    return (b - a) / (3 * n) * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


def haar(t):
    return (1 - math.cos(t)) / math.pi


def flat(t):
    return 1 / math.pi


MEAN = simpson(lambda t: t * haar(t), 0, math.pi)
assert math.isclose(simpson(haar, 0, math.pi), 1, abs_tol=1e-9)
assert math.isclose(MEAN, math.pi / 2 + 2 / math.pi, abs_tol=1e-8)
assert abs(math.degrees(MEAN) - 126.48) < 0.005
assert math.isclose(simpson(lambda t: t * flat(t), 0, math.pi), math.pi / 2, abs_tol=1e-9)
ALT = ("Two curves over the angles from 0 to 180 degrees. A dashed horizontal line has its mean at 90 degrees. A solid curve "
       "rises from 0 to twice the height of the line, and its mean is at 126.48 degrees.")
X, Y = 5.6 / math.pi, 3.0


@figure("g12-lhaa-opening", size=(FULL, 2.2), alt=ALT)
def picture(c):
    top = 2 / math.pi
    c.region([(X * t, Y * haar(t)) for t in np.linspace(0, math.pi, 120)] + [(X * math.pi, 0)], k=0.88)
    c.axes(0, X * math.pi, 0, Y * top, xlabel=r"\theta", ylabel="", xticks=[X * math.pi / 2, X * math.pi],
           xticklabels=[r"90^\circ", r"180^\circ"], yticks=[Y / math.pi, Y * top],
           yticklabels=[r"\frac1\pi", r"\frac2\pi"], over=0.35)
    c.path([(0, Y / math.pi), (X * math.pi, Y / math.pi)], color="ink", dash="dashed", width=1.0)
    c.curve([(X * t, Y * haar(t)) for t in np.linspace(0, math.pi, 160)])
    c.path([(X * MEAN, 0), (X * MEAN, Y * haar(MEAN))], color="accent", width=0.7, dash="dotted")
    c.label((X * MEAN, 0), r"126.48^\circ", pos="below", size="footnotesize", gap=2.6, color="accent")
    c.label((X * 0.75, Y / math.pi), r"\frac{1}{\pi}", pos="above", gap=3, box=(0.3, 0.6))
    c.label((X * 2.3, Y * haar(2.3)), r"\frac{1 - \cos\theta}{\pi}", pos="above left", gap=3, box=(1.2, 0.6),
            color="accent")
