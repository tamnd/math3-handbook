"""G8, Chapter 12, fig:boch-signs.

The function f = cos t + cos(2t)/4 on the unit circle, its second derivative f'' = -cos t - cos 2t, which is Delta f, and -f''. The
program checks f'' by differences and the values f(0) = 1.25, f''(0) = -2.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import WIDE, figure


def f(t):
    return math.cos(t) + math.cos(2 * t) / 4


def d2(t):
    return -math.cos(t) - math.cos(2 * t)


for t in np.linspace(-3, 3, 25):
    assert abs((f(t + 1e-4) - 2 * f(t) + f(t - 1e-4)) / 1e-8 - d2(t)) < 1e-6
assert abs(f(0) - 1.25) < 1e-12 and abs(d2(0) + 2) < 1e-12
ALT = ("Three curves over the interval from minus pi to pi. The first has a maximum at 0. The second has its minimum -2 there, and "
       "the third is its mirror image with the maximum 2.")


@figure("g8-boch-signs", size=(WIDE, 2.3), alt=ALT)
def picture(ax):
    p = Plot(ax, (-math.pi, math.pi), (-2.2, 2.2), W=4.4, H=2.4, origin=(-math.pi, 0),
             xticks=[(-math.pi / 2, ""), (math.pi / 2, ""), (math.pi, "")], yticks=[(-2, "-2"), (2, "2")])
    for t, text in ((-math.pi / 2, r"-\pi/2"), (math.pi / 2, r"\pi/2")):
        p.label((t, 0), text, pos="above", gap=4)
    p.label((math.pi, 0), r"\pi", pos="below", gap=4)
    p.label((math.pi + 0.2, 0), r"\theta", pos="above", gap=4)
    p.path([(0, -2.2), (0, 2.2)], color="light", width=0.5)
    p.f(f, -math.pi, math.pi, n=120, color="ink", width=1.2)
    p.f(d2, -math.pi, math.pi, n=120, color="series1", width=1.4)
    p.f(lambda t: -d2(t), -math.pi, math.pi, n=120, color="series2", width=1.4, dash="dashed")
    p.dot((0, -2), color="series1")
    p.dot((0, 2), color="series2")
    p.dot((0, 1.25), color="ink")
    p.label((-2.9, f(-2.9)), "f", pos="below")
    p.label((0.45, d2(0.45)), r"\Delta f", pos="below right", color="series1")
    p.label((0.45, -d2(0.45)), r"\Delta_H f", pos="above right", color="series2")
